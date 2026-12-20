# Architecture

Sound WOMP is one HTML file (`Sound-WOMP.html`) with inline CSS and plain JavaScript. It has no dependencies, no build step and no server. It runs from `file://` in Chromium-based browsers.

## Audio engine

```
                 ┌──────────────── AudioContext A (sink = Output 1, e.g. CABLE Input) ───────────────┐
 clip <audio> ─► channel gain ─► bus gate (LIVE=1, DEAD=0) ─► bus gain ─► limiter ─► destination
 mic (getUserMedia) ──────────────────────────────────────►┘ (mic bypasses the gate)
                                                            └► MediaStreamDestination (recorder tap)
                 ┌──────────────── AudioContext B (sink = Output 2, your headset/speakers) ──────────┐
 clip <audio> ─► channel gain ─► monitor gain ─► limiter ─► destination
```

- There is **one `AudioContext` per output**. The output device is chosen with `AudioContext.setSinkId()` (Chrome/Edge 110+).
- Clips play through `HTMLAudioElement` + `createMediaElementSource`, so speed uses `playbackRate` with `preservesPitch` on or off per clip.
- The **LIVE/DEAD** switch only changes the bus-A gate. The mic channel joins bus A after the gate, so your voice reaches the meeting in both modes.
- Each bus ends in a `DynamicsCompressor` used as a limiter. `AnalyserNode`s drive the meters.
- The mic is opened with `echoCancellation`, `noiseSuppression` and `autoGainControl` all off, because the meeting app does its own processing.

## Data model

State is one object saved to IndexedDB (database `meeting-soundboard`, version 2) with a 250 ms debounced `save()`.

| Store | Contents |
|---|---|
| `kv` | `state` (categories, clips, presets, settings), plus small keys |
| `audio` | one `Blob` per clip, keyed by clip id |
| `takes` | Recorder takes |

Key shapes:

```js
clip   = { id, name, icon, color, size: 's'|'m'|'l', vol, speed, keepPitch, cats: [catId], rev,
           credit?: { source, creator, license, url }, type?: 'mix', layers?: [...] }
layer  = { id, clip, offset, vol, speed, mute, solo, trimStart, trimEnd, fadeIn, fadeOut }
cat    = { id, name, items: [clipId], pinned: [clipId] }
preset = { id, name, mode: 'mix'|'seq', items: [clipId] }
settings = { outA, outB, mic, listenWith: 'headset'|'speakers',
             auto: { on, hp, spk }, ... }
```

A clip can appear in several categories (`clip.cats` and each `cat.items`). Mixes are clips with `type: 'mix'` whose `layers` reference other clips. They are rendered with an `OfflineAudioContext`; if the peak is above 0.98 the result is scaled down to 0.95. Source clips are never modified.

## Resources folder

With the File System Access API (`showDirectoryPicker`), the app mirrors its state to real files: `resources/sound-womp.json`, `audio/`, `icons/`, `recordings/`, `import/` and `README.txt`. Audio files are named `<name>__<id>__r<rev>.<ext>`. On startup the newer of the folder and IndexedDB wins. Files dropped into `import/` (or a subfolder, which becomes a category) are added by `scanImports()`. See [STORAGE.md](STORAGE.md).

## Recorder and editor

- Sources: `getDisplayMedia` (a tab, or the whole system with audio), the bus-A recorder tap (the board), or `getUserMedia` (any input).
- Recording uses `MediaRecorder` (WebM/Opus). The editor decodes to an `AudioBuffer`, keeps an undo stack of buffers, and saves new clips as WAV.

## Device handling and Bluetooth auto-switch

- `refreshDevices()` calls `enumerateDevices()`. Labels appear only after microphone permission is granted.
- With **Switch automatically** on, a `devicechange` listener calls `autoSwitch()`. It looks up the chosen headphones and speakers **by label**, because Bluetooth device ids can change between connections, and sets Output 2 and `listenWith` to match. It never sets Output 2 to the same device as Output 1, and it never changes Output 1.

## Network use

Only on request: Openverse API (`api.openverse.org`) for the Find tab, Google Images (opened in a new tab) for icon search, and `fetch()` of links the user pastes. Links that the site blocks with CORS fall back to "download it yourself" or "record it from the page".

## Tests

`tests/` holds Playwright scripts that load the real file in headless Chromium. They mock what a test machine lacks: audio devices (`enumerateDevices`, `setSinkId`, including Bluetooth headphones appearing and disappearing), the Openverse API, and remote files (routed test hosts). The resources-folder test uses the browser's Origin Private File System through an `https://womp.test` route, because OPFS needs a secure origin. Run them with `python tests/run_all.py`.

## Conventions

- Bump `APP_REV`, the `<title>` and the header badge together for every delivered change (`Rev1.01.xx`).
- Keep the app a single file: inline everything, no CDNs, so it works offline from `file://`.
