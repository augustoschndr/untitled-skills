---
name: app-demo
description: "Use for a short clip or widget that shows an app being used: a cursor clicks, drags or types through one real screen and the result appears. Covers picking the moment, the cursor, the timing, sharp and transparent exports, and fixing demos that are blurry, clipped, too fast or that miss the button. Triggers: app demo, product demo, feature clip, animated widget, cursor demo, show the app working."
---

# App demo

Show one action in one screen, and the thing it changes. Someone watching once, without sound, should be able to say what happened.

## Where this fits

This skill decides what happens and when. Others decide the rest. For Baltha's own posts, the Videos rules in `visual-identity` win over this file: 8 to 9 seconds, silent, looping, and the first frame is the finished image, which then clears and plays the story.

| Question | Who answers |
|---|---|
| How it looks | The product's own brand and components. For Baltha's posts, `visual-identity`. If neither settles it, Refero through `refero-design` |
| How an interaction feels in the live app | `emil` (`emil-design-eng`, `gestures`, `choreograph`) |
| Rendering to a video file | `hyperframes-video` and HyperFrames |
| A launch video of about 20 seconds with music | `brag-slim` |
| A film with designed type, transitions and a score | `cinetic-studio` |
| A tutorial with a voice | the `mengto` video skills |
| Any words on screen | `copywriting`, in the account's language |

## 1. Pick the moment

Fill in this line before opening a file:

> They press **[control]**. **[Thing]** changes from **[before]** to **[after]**. That matters because **[reason]**.

If the last blank is hard to fill, pick another action. "Opens a menu" is weak. "The free hour becomes a booked visit" is a demo.

Then test the idea twice:

- **Another trade.** Imagine the same clip for a dentist or a shoe shop. If only the labels would change, the action is too generic. Find the thing only this product does.
- **Paused.** Look at the first frame, the click, and the last frame as stills. Each needs one obvious thing to look at.

One clip, one action. Two actions only when the second depends on the first, such as choose then confirm.

## 2. Use the real screen

- Take the app's own markup, styles, fonts and icons. Anything that changes or gets clicked is live HTML, never a picture of a button. A real screenshot is fine as the still background around it.
- Crop to the part that matters and draw it large. If a label cannot be read on a phone, the crop is too wide.
- Sample data only, and labelled as sample data. No client names or numbers without Baltha's OK. Totals, dates and times must add up, because people pause.
- Draw an `<input>` or `<textarea>` as a styled `div`, or the typing helper has no text to work with.
- The demo acts on nothing real: no messages sent, no bookings made, no payments.
- Find every place the action shows up. A booked hour changes the calendar, the counter and the confirmation, and all of them have to agree on the same frame.

## 3. Time it

| Beat | Seconds |
|---|---|
| Still, so the viewer can read the screen | 0.8 to 1.2 |
| Cursor travels to the control | 0.35 to 0.8, longer for longer trips |
| Short stop on the control | about 0.1 |
| Press | about 0.2 |
| The screen answers | 0.25 to 0.6, starting while the button is down |
| Hold on the result | 1.2 to 2.5, more if there is text to read |

- One thing moves at a time. Two things may move together when one causes the other.
- What the eye uses as an anchor stays still: the card, the title, the button's width. When a label changes, only the letters move, inside a clipped box as wide as the longest label.
- If it feels slow, shorten the pauses first. If it feels chaotic, remove a movement before slowing one down.
- Bounce is for things a finger threw. Buttons and panels settle without it.
- For a loop, the last frame has to equal the first. Plan how the screen goes back (undo, fade, close) before animating the way in.
- Usual length: 6 to 10 seconds.

A video always moves. For the same demo running live on a page, animations also run by default on Baltha's own pages, even with Reduce Motion on. In client products, follow the product's own Reduce Motion rule.

## 4. The cursor

A demo looks fake when the cursor lands beside the button, jumps when it clicks, or arrives after the screen has already changed. These helpers prevent all three. They use GSAP and work in HyperFrames.

```html
<div id="cursor"><svg width="44" height="44" viewBox="0 0 24 24"><path d="M1 1v17l4.6-4.2 3 6.8 3.2-1.4-3-6.6H15z" fill="#0b0b0c" stroke="#fff" stroke-width="1.5" stroke-linejoin="round"/></svg></div>
<style>
  #cursor { position: absolute; left: 0; top: 0; z-index: 99; pointer-events: none }
  #cursor svg { display: block; margin: -2px; overflow: visible; transform-origin: 2px 2px } /* the tip sits on the 0,0 corner */
  /* The app's own transitions run on another clock and make the cursor miss */
  #root *, #root *::before, #root *::after { transition: none !important; animation: none !important }
</style>
```

```js
const root = document.querySelector('#root');
const tl = gsap.timeline({ paused: true });

// Where an element is at second `at`, in the scene's own pixels.
// The default point is low and to the right, so the cursor does not cover a centred label.
function spot(el, at, fx = .7, fy = .65) {
  tl.seek(at);
  const r = document.querySelector(el).getBoundingClientRect(), o = root.getBoundingClientRect();
  const k = o.width / root.offsetWidth; // the preview may be scaled
  return { x: (r.left - o.left + r.width * fx) / k, y: (r.top - o.top + r.height * fy) / k };
}

// Moves the cursor to an element. Returns the second it is ready to press.
function go(el, at, fx, fy) {
  const to = spot(el, at, fx, fy);
  const d = Math.hypot(to.x - gsap.getProperty('#cursor', 'x'), to.y - gsap.getProperty('#cursor', 'y'));
  const duration = gsap.utils.clamp(.35, .8, d / 1400);
  // Two eases bend the path a little, like a hand
  tl.to('#cursor', { x: to.x, duration, ease: 'power2.inOut' }, at);
  tl.to('#cursor', { y: to.y, duration, ease: 'power3.inOut' }, at);
  return at + duration + .1;
}

// Presses. Returns the second of contact: start the result there.
function press(el, at) {
  tl.to('#cursor svg', { scale: .86, duration: .09, yoyo: true, repeat: 1 }, at);
  tl.to(el, { scale: .97, duration: .09, yoyo: true, repeat: 1 }, at);
  return at + .09;
}

// Drags. Cursor and object share one tween, so they cannot drift apart.
function drag(el, at, dx, dy, duration = .7) {
  tl.to(['#cursor', el], { x: '+=' + dx, y: '+=' + dy, duration, ease: 'power2.inOut' }, at);
  return at + duration;
}

// Types text that is already in the element, letter by letter.
function type(el, at, perSecond = 16) {
  const box = document.querySelector(el), letters = [...box.textContent.trim()];
  box.textContent = '';
  letters.forEach((c, i) => {
    const s = document.createElement('span');
    s.textContent = c;
    s.style.whiteSpace = 'pre';
    box.append(s);
    tl.set(s, { opacity: 0 }, 0).set(s, { opacity: 1 }, at + i / perSecond);
  });
  return at + letters.length / perSecond;
}
```

Use them in story order, because each one measures the screen as the steps before it left it:

```js
document.fonts.ready.then(() => {        // before this, labels have the wrong width
  tl.set('#cursor', { x: 1500, y: 980 }, 0);
  const hit = press('#slot', go('#slot', 1));
  tl.to('#slot', { backgroundColor: '#0b0b0c', color: '#fff', duration: .25 }, hit);
  const sent = press('#confirm', go('#confirm', hit + .6));
  tl.to('#done', { opacity: 1, duration: .4 }, sent);
  tl.set({}, {}, 8);                     // total length
  tl.progress(1).seek(0);                // plays through once, so every start value is fixed
  window.__timelines = window.__timelines || {};
  window.__timelines["main"] = tl;       // same name as data-composition-id
});
```

- Give each target its own id. A shared class aims at the first match and presses all of them.
- Leave at least 0.12 seconds after contact before pressing the same control again, so it can come back up.
- Use `type` once per element.
- Add an element's changes to the timeline before sending the cursor to something those changes move.
- Start the cursor away from text, and move it off the result once it has clicked.
- With several demos in one grid, start them at different times. One cursor asks for attention at a time.

## 5. Make it repeatable

The renderer jumps to any moment and takes a picture, so the picture may depend only on the time.

- Every change lives on the one timeline. No `setTimeout`, no CSS transitions or keyframes, no video of a screen, no `Date.now()`, no `Math.random()`. Jumping back in time must give the same picture.
- Put the fonts, images and icons in the project folder. A font that comes from the internet can be late, and then every measurement is wrong.

## 6. Export

- **Size:** build at the final pixel size. X 1920 × 1080, feed 1080 × 1350, stories and reels 1080 × 1920. Making a small demo bigger afterwards is what blurs it.
- **Zooming in:** let the browser redraw text and SVG at the larger size. Pictures need as many pixels as the closest zoom shows.
- **Room to grow:** leave space for the widest moment, with menus open and shadows included. Set one scale for the whole clip. Do not shrink the scene to fit a panel when it opens.
- **Transparent:** remove the background from the page, the root and every wrapper, then use `--format webm` or `--format mov`. MP4 cannot be transparent, so say which background colour it has. Check the edges on white and on a dark colour.
- **Frame rate:** 60. HyperFrames uses 30 unless told, and a cursor looks jerky there.
- **Commands:** `export HYPERFRAMES_TELEMETRY=0`, then `npx hyperframes check` (it also warns about the cursor crossing text and labels waiting outside their clipped box, which are on purpose here), then `npx hyperframes render . -o demo.mp4 --quality delivery --fps 60`.

## 7. When it looks wrong

Find the cause before changing anything.

| What you see | Look here first |
|---|---|
| The cursor misses the button | The app's CSS transitions are still on, fonts were not loaded, or the target moves after the cursor was aimed |
| The cursor hides the label | Pass another point to `go`, for example `go('#slot', 1, .85, .7)` |
| The cursor jumps on the press | The scale is on `#cursor` instead of the `svg` inside it |
| The result shows before the click | It starts at the travel time, not at the second `press` returned |
| Blurry all the time | Something was built smaller and scaled up, or an image is too small |
| Blurry only while moving | A `filter` or `will-change` on a parent, or a scaled image |
| Video faster than the preview | Something runs on its own clock instead of the timeline, or the frame rates differ |
| A panel or shadow is cut off | A parent with `overflow: hidden`, or no room left for the open state |
| The loop blinks | First and last frame differ. Compare them side by side |
| The first frame is empty | Assets were late, or the timeline was registered before it was built |

## 8. Before handing it over

- [ ] Look at stills of the first frame, each press, each result and the last frame. The tip is on the control at every press.
- [ ] Watch it once at phone size, without sound. Say in one sentence what happened. If it takes two, cut something.
- [ ] Check size, length and frame rate with `ffprobe`.
- [ ] For a loop, compare the first and last frame.
- [ ] Read every word on screen: real copy, right language, sample data labelled, sums correct.
- [ ] Say what was checked and what was not. Baltha posts it, never Claude.
