# Sound WOMP

**Web Overlay Mixer & Player**: a touch-friendly soundboard that plays audio clips into Microsoft Teams, Zoom, Google Meet, Discord, OBS or any other app that uses a microphone, mixed live with your own voice.

It is a single HTML file. There is nothing to build and no server: open it in Microsoft Edge or Google Chrome on Windows.

![The Sound WOMP board](docs/images/board.png)

## Features

- **Soundboard:** big touch-friendly tiles with play, pause and stop, plus per-clip volume and speed (with or without keeping pitch). Tiles come in small, medium or large.
- **Categories as pages:** swipe or use ◀ ▶ to move between pages. A clip can appear in several categories. Drag a clip onto a category tab to move it (hold Ctrl to copy it there instead).
- **Pins and presets:** pin favorite tiles to the top of a page. Preset buttons play several clips at once (a mix) or one after another (a sequence).
- **LIVE / DEAD switch:** **LIVE** (red) broadcasts clips to the meeting. **DEAD** (gray-blue) plays them only for you, so you can preview safely. The app always opens in DEAD.
- **Mixer:** channel strips for your mic, every clip, the broadcast bus and your monitor, with meters, mute and solo, and a limiter so clips can't clip.
- **Mix console:** combine clips on a timeline (move, trim, fade, mute, solo) into a new clip. The originals are never changed, and each mix links back to them.
- **Recorder and editor:** record meeting or system audio, a browser tab, the board itself or any input. Then scrub, select, crop, delete, silence, fade, normalize and change gain, with undo, and save the result as a new clip.
- **Icons:** emoji, image files, pasted images, dragged images, image links, or a Google Images search.
- **Find:** search free, openly licensed sounds (Openverse) and add them with one click. The license and credit are kept with the clip.
- **Add clips your way:** drop audio files on the board, paste a link to an audio file, or paste a video page link to record its sound.
- **Audio I/O Setup guide:** a built-in, step-by-step Windows setup with a live status check of each piece.
- **Bluetooth headphones auto-switch:** previews move to your headphones when they connect, and back to the speakers when they disconnect.
- **Your files, your PC:** everything is saved in the browser, plus (optionally) a `resources` folder of real files next to the app. You can also export and import backups.

| Mix console | Recorder and editor | Audio I/O Setup |
|---|---|---|
| ![Mix console](docs/images/mix-console.png) | ![Recorder](docs/images/recorder-editor.png) | ![Audio setup](docs/images/audio-setup.png) |

## Quick start

1. Download [`Sound-WOMP.html`](Sound-WOMP.html), or the revision-named file from the [latest release](../../releases/latest), into a folder of its own, for example `Documents\Sound WOMP\`.
2. Double-click it to open it in Edge or Chrome.
3. Open **⚙ Settings → 🎧 Audio I/O Setup** and follow the six steps. You'll install the free VB-Audio Virtual Cable once, and point your meeting app's microphone at it.
4. Optional: in **⚙ Settings → General → Resources folder**, connect the folder that holds the app, so your clips are also kept as real files.

The full walkthrough is in [docs/AUDIO-SETUP.md](docs/AUDIO-SETUP.md).

## Requirements

| | |
|---|---|
| Operating system | Windows 10 or 11 |
| Browser | Microsoft Edge or Google Chrome, version 110 or newer (needs `AudioContext.setSinkId`) |
| Virtual audio cable | [VB-Audio Virtual Cable](https://vb-audio.com/Cable/) (free; donations welcome by its author). Not included in this repository. |
| Internet | Not needed for playing, mixing or recording. Used only for the Find tab, Google Images icon search and web links. |

It does not work on iPhone or iPad for sending clips into calls: iOS has no virtual audio cable, and Safari can't choose an audio output device for web audio. macOS should work with a virtual cable such as BlackHole, but only Windows is tested and documented.

## Documentation

| Document | What it covers |
|---|---|
| [docs/AUDIO-SETUP.md](docs/AUDIO-SETUP.md) | One-time Windows setup, headset vs. speakers, meeting app settings, Bluetooth auto-switch |
| [docs/USER-GUIDE.md](docs/USER-GUIDE.md) | Everyday use: the board, categories, presets, mixer, mix console, recorder, Find, icons, shortcuts |
| [docs/STORAGE.md](docs/STORAGE.md) | Where clips, icons and settings are kept, the resources folder, backups |
| [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) | Fixes for silence, echo, doubled voice and other common problems |
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | How the app works inside, for anyone changing the code |
| [CHANGELOG.md](CHANGELOG.md) | Revision history |

## Repository layout

```
Sound-WOMP.html          the whole app (HTML, CSS and JavaScript in one file)
docs/                    documentation and screenshots
tests/                   automated browser tests (Playwright, headless Chromium)
  make_fixtures.py       generates the test sounds and icon
  run_all.py             runs every test
CHANGELOG.md
```

## Running the tests

```bash
pip install playwright numpy pillow
python -m playwright install chromium
python tests/make_fixtures.py        # needs ffmpeg on PATH for the .mp3 fixture
python tests/run_all.py
```

The tests drive the real app in headless Chromium with simulated audio devices (including simulated Bluetooth headphones connecting and disconnecting). Screenshots are written to `tests/out/`.

## Versioning

Revisions are numbered `Rev1.01.xx`, and the last number goes up with each delivered change. The current revision is shown in the app header and in `APP_REV` inside the file. Each revision is tagged in git and published as a release with the file named `Sound WOMP Rev1.01.xx.html`.

## Third-party services and software

- **VB-Audio Virtual Cable** is made by VB-Audio Software and is installed separately. Sound WOMP does not include or redistribute it.
- **Openverse** (api.openverse.org) is used by the Find tab to search openly licensed audio. Check each sound's license before using it in public; Sound WOMP stores the license and credit with each clip.
- Product names (Microsoft Teams, Zoom, Google Meet, Discord, OBS, Edge, Chrome) are used only to describe compatibility. Sound WOMP is not affiliated with or endorsed by any of them.

## License

No license has been chosen yet, so all rights are reserved by the author. Add a `LICENSE` file before inviting others to use or change the code.
