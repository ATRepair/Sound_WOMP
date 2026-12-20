# Where Sound WOMP keeps your clips

The app shows this information, with live counts, under **⚙ Settings → 💾 Storage**.

![Storage tab](images/storage.png)

## 1. Inside the browser (always)

Every clip's audio, the tile icons, your Recorder takes and all settings are saved in the browser's built-in database (IndexedDB, database name `meeting-soundboard`). That is why everything is still there when you reopen Sound WOMP.

| Browser | Location |
|---|---|
| Microsoft Edge | `%LOCALAPPDATA%\Microsoft\Edge\User Data\Default\IndexedDB\` |
| Google Chrome | `%LOCALAPPDATA%\Google\Chrome\User Data\Default\IndexedDB\` |

- Pages opened from a file on disk usually share the folder named `file__0.indexeddb.leveldb` there. These are the browser's own database files, not audio or image files you can open.
- The data belongs to one browser and one Windows user. Edge and Chrome each keep their own copy.
- **Careful:** clearing browsing data with "Cookies and other site data" selected deletes this copy. Don't rely on it as your only backup.

## 2. The resources folder (recommended)

Connect it in **⚙ Settings → General → Resources folder**: choose the folder that holds the Sound WOMP file. Sound WOMP then keeps real files there and updates them automatically after every change:

```
your folder\
  Sound-WOMP.html
  resources\
    sound-womp.json   settings, categories, presets, mixes and the clip list
    audio\            one audio file per clip
    icons\            picture icons, saved as .png
    recordings\       your Recorder takes
    import\           drop audio files here to add them (a subfolder = a category)
    README.txt
```

- Audio files are named like `Sad trombone__k3j2x9__r0.wav`: the clip name, an internal ID, and a number that goes up each time you replace that clip's audio.
- Emoji icons are not files. They are stored as text inside `sound-womp.json`.
- If a website did not allow saving a copy of an icon image, that icon is kept as a web address and needs the internet to show.
- When Sound WOMP opens, it compares the folder with the browser copy and loads whichever was saved more recently.
- The browser asks for permission to use the folder. Edge and Chrome may ask again after a restart; click **Allow** when the prompt appears.

## 3. Backups you export

**⚙ Settings → General → Export soundboard** saves one `.json` file to your Downloads folder, with every clip, icon, category, preset and setting inside it. Recordings are not included. **Import soundboard** loads it back, on this PC or another one.

## Privacy

Nothing is uploaded anywhere. The only network requests are the ones you start: Openverse searches in the Find tab, Google Images searches for icons, and downloading a link you paste.
