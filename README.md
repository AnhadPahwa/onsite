# Onsite

Student nights, without the scams. A concept app for buying and reselling student event tickets at face value, with a flat 50p booking fee and no subscriptions. Demo only: no real payments, and all events and people are made up.

**Live demo:** https://claude.ai/artifact/U6pTGrgXZg2A2o7CZD8Wo7 (QR code: `onsite-qr.png`)

## What's here

| File | What it is |
|---|---|
| `index.html` | The whole app: HTML, CSS and JavaScript in one file. Responsive. |
| `sw.js`, `manifest.webmanifest`, `icon-*.png` | Installable app and offline support. Bump `CACHE` in `sw.js` when you ship a new `index.html`. |
| `img/` | Event photos from [Unsplash](https://unsplash.com/license), free to use. |
| `build-artifact.py` | Builds `dist/`, the copy published as the Claude artifact, locked to the phone layout on every screen. |
| `onsite-qr.png`, `onsite-qr.svg` | QR code for the live demo link. |

## Run it locally

```bash
python3 -m http.server 4410
```

Then open http://localhost:4410.

## Update the shared demo

```bash
python3 -I build-artifact.py
```

Then republish `dist/index.html` (and `dist/sw.js` if it changed) to the artifact.

## Feedback

"Give feedback" in the app opens a Google Form. Responses are only visible to the form's owner.
