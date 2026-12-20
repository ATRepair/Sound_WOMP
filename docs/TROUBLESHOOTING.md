# Troubleshooting

| Problem | Fix |
|---|---|
| The device lists say "Device 1, Device 2" | Press **Allow device access** in Settings and allow the microphone ([Step 2](AUDIO-SETUP.md#step-2-of-6-let-sound-womp-see-your-audio-devices)). |
| My whole PC went silent | Windows' Output is set to **CABLE Input**. Set it back to your headset or speakers in Windows Sound settings ([Step 1](AUDIO-SETUP.md#step-1-of-6-install-vb-cable-one-time)). |
| People can't hear me at all | Check that the MIC channel says **ON** in the Mixer ([Step 4](AUDIO-SETUP.md#step-4-of-6-send-your-voice-through-sound-womp)), that the meeting app's mic is **CABLE Output** ([Step 5](AUDIO-SETUP.md#step-5-of-6-point-the-meeting-app-at-the-cable)), and that Sound WOMP is still open. If the status bar says "Tap anywhere to start audio", click anywhere in Sound WOMP. |
| People hear me but not the clips | Press **LIVE**, check that the BROADCAST fader is up and not muted (**M**), and turn the meeting app's noise suppression off ([Step 5](AUDIO-SETUP.md#step-5-of-6-point-the-meeting-app-at-the-cable)). |
| People hear my voice twice | Turn off Windows **Listen to this device** for your microphone (Sound settings → your mic → Properties → Listen). |
| People hear an echo | Usually caused by speakers. Use a headset, or follow [Using computer speakers](AUDIO-SETUP.md#using-computer-speakers). |
| I can't hear previews in DEAD mode | Output 2 must be your headset or speakers, not CABLE Input and not Off ([Step 3](AUDIO-SETUP.md#step-3-of-6-choose-the-devices-in-sound-womp)). |
| Previews don't follow my Bluetooth headphones | Turn on **Switch automatically** and pick the **Headphones (… Stereo)** entry while the headphones are on ([auto-switch](AUDIO-SETUP.md#bluetooth-headphones-switch-automatically)). |
| Bluetooth audio sounds like a phone call | The **Hands-Free** entry is selected somewhere. Pick **Headphones (… Stereo)** in Sound WOMP, and in Windows Sound settings for playback. |
| A web link won't import | Some sites block other pages from downloading their files. Sound WOMP offers to open the file so you can download it and drop it in, or to record it from the page instead. |
| A YouTube or social media link | These are pages, not audio files. Sound WOMP switches to the Recorder and walks you through recording the sound from that tab. |
| My clips disappeared | Clearing the browser's "Cookies and other site data" deletes the browser copy. Reconnect the resources folder or import a backup ([STORAGE.md](STORAGE.md)). |
| Clips are in Edge but not in Chrome (or the other way) | Each browser keeps its own copy. Export a backup from one and import it in the other, or connect the same resources folder in both. |
