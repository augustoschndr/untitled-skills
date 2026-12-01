#!/usr/bin/env python3
"""Weekly Claude skill scout.

Finds new Claude skills on GitHub, drops what is already in the skills library
or was suggested before, ranks the rest with one cheap OpenRouter call, then
opens a GitHub issue with checkboxes and emails a link to it.

Standard library only. Settings come from environment variables:

  GITHUB_TOKEN        fine-grained token: read public repos, Issues write on LIBRARY_REPO
  LIBRARY_REPO        e.g. augustoschndr/untitled-skills
  OPENROUTER_API_KEY  OpenRouter key
  SCOUT_MODEL         OpenRouter model id (default below; any cheap model works)
  SCOUT_SMTP_URL      smtps://user:password@smtp.hostinger.com:465  (optional)
  SCOUT_EMAIL_TO      where the digest goes (optional, needs SCOUT_SMTP_URL)
  SCOUT_EMAIL_FROM    defaults to the SMTP user
  SCOUT_STATE         path of the "already suggested" file (default ./scout-seen.json)
  SCOUT_TOP           how many picks (default 10)
  SCOUT_DRY_RUN=1     print the result, open no issue, send no email
"""
import datetime as dt
import json
import os
import re
import smtplib
import ssl
import sys
import urllib.error
import urllib.parse
import urllib.request
from email.message import EmailMessage

GH = "https://api.github.com"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
LIBRARY = os.environ.get("LIBRARY_REPO", "")
MODEL = os.environ.get("SCOUT_MODEL", "deepseek/deepseek-chat")
STATE = os.environ.get("SCOUT_STATE", "scout-seen.json")
TOP = int(os.environ.get("SCOUT_TOP", "10"))
DRY = os.environ.get("SCOUT_DRY_RUN") == "1"

# Searches over public GitHub. Each returns repos pushed in the last 30 days.
SEARCHES = [
    "topic:claude-skills",
    "topic:agent-skills",
    "topic:claude-code-plugin",
    "topic:claude-code-skills",
    "SKILL.md claude in:readme",
    "claude code plugin marketplace in:readme",
]
# Curated lists and marketplaces: every GitHub repo linked from their README is a candidate.
# Missing repos are skipped, so the list can be edited freely.
CURATED = [
    "anthropics/skills",
    "anthropics/claude-plugins-official",
    "travisvn/awesome-claude-skills",
    "ComposioHQ/awesome-claude-skills",
    "hesreallyhim/awesome-claude-code",
]
FOCUS = (
    "Baltha runs untitledfolderr.co: a solo business-architecture consultancy and agency. "
    "Their skills library has plugins for design (UI, brand, visuals), builder (web apps, "
    "automation, deploys on a Coolify VPS), office-docs (docs, slides, sheets, PDFs) and "
    "their own work: Rakazo bots, the 'Be Yourself, Build Your Business' content pipeline, "
    "lead magnets, client intake and proposals. The library has two sections: claude-skills "
    "(Claude Code plugins) and bot-skills (skills for Rakazo bots, which also use Grok skills). They prefer open, self-hostable tools and "
    "fewer big-tech dependencies."
)


def gh(path, params=None, raw=False):
    url = path if path.startswith("http") else GH + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github.raw" if raw else "application/vnd.github+json",
        "User-Agent": "skill-scout",
        **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {}),
    })
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            body = r.read().decode()
            return body if raw else json.loads(body)
    except urllib.error.HTTPError as e:
        if e.code in (404, 422):
            return None
        raise


def repo_links(text):
    found = set()
    for owner, name in re.findall(r"github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)", text or ""):
        name = re.sub(r"\.git$", "", name).rstrip(".")
        if owner.lower() not in {"orgs", "topics", "sponsors", "apps", "features", "marketplace"}:
            found.add(f"{owner}/{name}".lower())
    return found


def library_repos():
    """Repos the library already copies or links, from its marketplace file and CREDITS."""
    if not LIBRARY:
        return set()
    have = {LIBRARY.lower()}
    for path in (".claude-plugin/marketplace.json", "CREDITS.md", "README.md",
                 "bot-skills/rakazo/.cursor-plugin/plugin.json", "bot-skills/rakazo/README.md"):
        have |= repo_links(gh(f"/repos/{LIBRARY}/contents/{path}", raw=True))
    return have


def candidates():
    since = (dt.date.today() - dt.timedelta(days=30)).isoformat()
    names = set()
    for q in SEARCHES:
        res = gh("/search/repositories", {"q": f"{q} pushed:>{since}", "sort": "stars", "per_page": 30})
        names |= {i["full_name"].lower() for i in (res or {}).get("items", [])}
    for repo in CURATED:
        names |= repo_links(gh(f"/repos/{repo}/readme", raw=True))
        names.add(repo.lower())
    return names


def details(name):
    r = gh(f"/repos/{name}")
    if not r or r.get("archived") or r.get("fork") or r.get("private"):
        return None
    pushed = dt.datetime.fromisoformat(r["pushed_at"].replace("Z", "+00:00"))
    if (dt.datetime.now(dt.timezone.utc) - pushed).days > 180:
        return None
    lic = (r.get("license") or {}).get("spdx_id")
    if not lic or lic == "NOASSERTION":
        return None  # no license means we can't copy it into the library
    return {
        "repo": r["full_name"],
        "url": r["html_url"],
        "description": (r.get("description") or "")[:200],
        "stars": r.get("stargazers_count", 0),
        "license": lic,
        "pushed": r["pushed_at"][:10],
        "topics": r.get("topics", [])[:8],
    }


def rank(items):
    prompt = (
        f"{FOCUS}\n\nBelow are GitHub repos with Claude skills or plugins. Pick the {TOP} most "
        "useful for Baltha. Skip generic demos, near-duplicates and low-quality repos. Reply "
        'with JSON only: {"picks":[{"repo":"owner/name","reason":"one short sentence on why it '
        'fits Baltha, and which plugin (design, builder, office-docs, untitled, rakazo) it would go in",'
        '"section":"claude-skills for Claude Code skills, bot-skills for Rakazo/Grok bot skills"}]}'
        "\n\n" + json.dumps(items, ensure_ascii=False)
    )
    req = urllib.request.Request(
        "https://openrouter.ai/api/v1/chat/completions",
        data=json.dumps({
            "model": MODEL,
            "messages": [{"role": "user", "content": prompt}],
            "response_format": {"type": "json_object"},
            "temperature": 0.2,
        }).encode(),
        headers={"Authorization": f"Bearer {os.environ['OPENROUTER_API_KEY']}",
                 "Content-Type": "application/json", "X-Title": "skill-scout"},
    )
    with urllib.request.urlopen(req, timeout=120) as r:
        text = json.loads(r.read())["choices"][0]["message"]["content"]
    text = text[text.find("{"): text.rfind("}") + 1]
    by_name = {i["repo"].lower(): i for i in items}
    picks = []
    for p in json.loads(text).get("picks", []):
        item = by_name.get(str(p.get("repo", "")).lower())
        if item and item not in picks:
            section = "bot-skills" if p.get("section") == "bot-skills" else "claude-skills"
            picks.append({**item, "reason": str(p.get("reason", "")).strip(), "section": section})
    return picks[:TOP]


def issue_body(picks, scanned):
    lines = [
        f"Weekly skill scout, {dt.date.today():%d %b %Y}. Scanned {scanned} new repos; "
        f"these are the top {len(picks)} not already in the library.",
        "",
        "Tick the ones you want, then ask Claude to add the ticked skills to the library.",
        "",
    ]
    for p in picks:
        lines.append(f"- [ ] **[{p['repo']}]({p['url']})** ({p['license']}, ★{p['stars']}): {p['reason']}")
    return "\n".join(lines)


def open_issue(body, picks):
    labels = ["skill-scout"] + sorted({p.get("section", "claude-skills") for p in picks})
    req = urllib.request.Request(
        f"{GH}/repos/{LIBRARY}/issues",
        data=json.dumps({"title": f"Skill scout: week of {dt.date.today():%d %b %Y}",
                         "body": body, "labels": labels}).encode(),
        headers={"Authorization": f"Bearer {TOKEN}", "Accept": "application/vnd.github+json",
                 "User-Agent": "skill-scout"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())["html_url"]


def send_email(picks, issue_url):
    smtp_url, to = os.environ.get("SCOUT_SMTP_URL"), os.environ.get("SCOUT_EMAIL_TO")
    if not (smtp_url and to):
        return False
    u = urllib.parse.urlparse(smtp_url)
    user, pw = urllib.parse.unquote(u.username or ""), urllib.parse.unquote(u.password or "")
    msg = EmailMessage()
    msg["Subject"] = f"{len(picks)} new Claude skills worth a look"
    msg["From"] = os.environ.get("SCOUT_EMAIL_FROM", user)
    msg["To"] = to
    text = [f"Tick the ones you want here: {issue_url}", ""] if issue_url else []
    for i, p in enumerate(picks, 1):
        text += [f"{i}. {p['repo']} ({p['license']}, {p['stars']} stars)", f"   {p['reason']}", f"   {p['url']}", ""]
    msg.set_content("\n".join(text))
    if u.scheme == "smtps" or u.port == 465:
        s = smtplib.SMTP_SSL(u.hostname, u.port or 465, context=ssl.create_default_context())
    else:
        s = smtplib.SMTP(u.hostname, u.port or 587)
        s.starttls(context=ssl.create_default_context())
    with s:
        s.login(user, pw)
        s.send_message(msg)
    return True


def main():
    try:
        seen = set(json.load(open(STATE)))
    except (OSError, ValueError):
        seen = set()
    skip = seen | library_repos()
    pool = [d for d in (details(n) for n in sorted(candidates() - skip)) if d]
    if not pool:
        print("No new skills this week.")
        return
    pool.sort(key=lambda d: d["stars"], reverse=True)
    pool = pool[:80]  # keeps the one ranking call small and cheap
    if not os.environ.get("OPENROUTER_API_KEY"):
        # No key: hand the pool to the bot running this script, which ranks it itself.
        json.dump(pool, open("scout-pool.json", "w"), indent=1)
        print(f"Wrote {len(pool)} candidates to scout-pool.json for the bot to rank.")
        return
    picks = rank(pool)
    body = issue_body(picks, len(pool))
    print(body)
    if DRY:
        return
    issue_url = open_issue(body, picks) if LIBRARY and TOKEN else None
    mailed = send_email(picks, issue_url)
    print(f"\nIssue: {issue_url or 'not opened'}; email: {'sent' if mailed else 'not sent'}")
    json.dump(sorted(seen | {p["repo"].lower() for p in picks}), open(STATE, "w"), indent=0)


if __name__ == "__main__":
    sys.exit(main())
