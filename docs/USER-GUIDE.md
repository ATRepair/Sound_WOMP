# User guide

New here? Do the one-time [Audio I/O Setup](AUDIO-SETUP.md) first.

## The header

| Control | What it does |
|---|---|
| **LIVE / DEAD** | LIVE (red theme) sends clips to the meeting. DEAD (gray-blue) plays them only for you. Your voice goes to the meeting in both modes. The app always opens in DEAD. |
| **🎚 Mixer** | Shows or hides the mixer. |
| **Board / Recorder / 🔍 Find** | Switches between the three main views. |
| **Stop all** | Stops every clip and preset immediately. |
| **✎ Edit** | Edit mode. With a mouse you can drag tiles anytime; on a touch screen, turn Edit on to drag tiles instead of playing them. |
| **⛶** | Fullscreen, handy on a touch screen. |
| **⚙ Settings** | General (devices, mic, resources folder, backups), 🎧 Audio I/O Setup, 💾 Storage. |

The status bar under the header shows where the broadcast goes, what you hear, and whether the mic channel is live.

## The board

![Board](images/board.png)

- **Play** by tapping a tile, or use its ▶ ❚❚ ■ buttons. Each tile has its own **volume** and **speed** sliders.
- **Pages:** each category is a page. Use the tabs, ◀ ▶, the keyboard arrows, or swipe.
- **Add a clip:** tap the **＋ Add clip** tile at the end of the page. Choose files from the PC, record a new clip, or start a new mix. You can also drop audio files anywhere on the board, or paste a link (Ctrl+V).
- **Menus:** right-click a tile (or long-press on a touch screen) for Play / Pause, Preview in headset only, Mute, Pin to top, Edit tile, Edit audio (crop, trim, fade), Tile size, Move to category, Also show in (another category), Select for mixing, Start a new mix, New preset with this clip, Made from / Used in mixes, Duplicate, Reset volume and speed, Remove from this category, and Delete. Right-click a category tab to rename, move or delete it, and right-click empty space for options such as New category.

### Dragging

With a mouse, drag tiles anytime. On a touch screen, turn on **✎ Edit** first.


| Drag a tile… | Result |
|---|---|
| between other tiles | reorders it |
| to the pin zone at the top | pins it to the top of the page |
| onto a category tab | moves it to that category (hold **Ctrl** to copy it there instead) |
| and hover over a tab or ◀ ▶ | the page flips after a moment, so you can drop it on another page |
| onto the middle of another tile | opens the mix console with both clips |
| onto the **＋ Add clip** tile | starts a new mix |
| onto a preset button | adds it to that preset |

**Multi-select:** Ctrl+click (or Shift+click) tiles to select several, then drag them together onto the ＋ tile to start a mix with all of them. Press Esc to clear the selection.

### Presets

The **Presets** bar holds buttons that play several clips at once (**mix**) or one after another (**sequence**). Create one with **＋ New preset** or from a tile's menu. Right-click a preset to edit, rename or delete it.

## Mixer

![Mixer](images/mixer.png)

- **MIC:** your microphone. Turn it **ON** so your voice reaches the meeting. Press **M** to mute it briefly.
- **Clip strips:** live volume and speed for each clip that is playing.
- **BROADCAST:** everything going to the meeting (only active in LIVE).
- **MONITOR:** everything you hear.

A limiter on each output keeps loud clips from distorting.

## Mix console

![Mix console](images/mix-console.png)

Open it by dragging clips together, from the ＋ tile, or from a mix tile's menu.

- Drag a layer's block to move it in time (overlay clips, or line them up).
- Drag a block's edges to trim it. Set fade in and fade out in seconds.
- Each layer has volume, speed, mute (**M**), solo (**S**) and ↗ (go to the original clip).
- **Preview** plays from the point you click on the time strip.
- **Save mix** renders it into a new clip. **The original clips are never changed**, and the mix keeps links back to them.

## Recorder and editor

![Recorder](images/recorder-editor.png)

1. Pick a source: **a browser tab**, **system / meeting audio**, **the board** (what Sound WOMP is playing) or **an input device**.
2. Press record, then stop. Takes are listed and kept until you delete them.
3. Open a take in the editor:
   - drag across the waveform to select, drag a selection edge to adjust, click to move the playhead;
   - drag along the top time strip to scrub with sound; the mouse wheel zooms;
   - **Crop to selection**, **Delete selection**, **Silence**, **Fade in / out**, **Normalize**, **Gain ±3 dB**, **Undo / Redo**.
4. Name the clip, choose an icon and categories, then **Save as new clip**. Sound WOMP switches to the Board and highlights the new tile.

Keyboard shortcuts in the editor: **Space** play/pause, **Ctrl+Z** undo, **Ctrl+Y** or **Ctrl+Shift+Z** redo, **Delete** delete selection.

## Find

![Find](images/find.png)

Type what you're looking for and press **🔍 Search**. Results come from Openverse, a free catalog of openly licensed audio, with no account or key needed. Preview a result, then **＋ Add to board**. The source, creator and license are saved with the clip (see the clip's Edit tile dialog). If a source doesn't allow direct downloads, use **Record it instead**.

## Icons

In the **Edit tile** dialog, and when saving a recording, you can set the icon by:

- picking an emoji;
- **Search Google Images**, then right-click an image → **Copy image**, come back and press **Ctrl+V** (or drag the image onto the icon box);
- choosing an image file, or pasting an image address.

## Keyboard shortcuts

| Key | Action |
|---|---|
| ← → | previous / next page (Board) |
| Esc | close a menu, clear the selection, or stop all |
| Ctrl+click, Shift+click | select several tiles |
| Ctrl while dropping on a tab | copy instead of move |
| Ctrl+V | paste audio files or a link (Board), or an image (icon boxes) |
| Space, Ctrl+Z, Ctrl+Y, Delete | editor controls (Recorder) |
