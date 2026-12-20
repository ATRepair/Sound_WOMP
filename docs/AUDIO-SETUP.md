# Audio I/O Setup (Windows)

This is the same guide that is built into the app under **⚙ Settings → 🎧 Audio I/O Setup**. The in-app version also shows a live ✅ / ⚠️ status for each step.

## How the sound travels

```
Your mic ──► Sound WOMP ──► VB-Cable ──► Teams / Zoom / Meet / Discord / OBS
(real one)   (voice + clips)  (a pretend mic)   (uses the cable as its mic)
                 │
                 └──► your headset or speakers (so you hear the clips)
```

The meeting app plays the other people in the meeting to your headset as usual.

**The two cable names.** VB-Cable is a pipe with two ends:

- **CABLE Input** is where sound goes **in**. Windows lists it as a *speaker*, and Sound WOMP plays into it.
- **CABLE Output** is where sound comes **out**. Windows lists it as a *microphone*, and the meeting app listens to it.

**Headset or speakers?** A headset (or earbuds) works best, because your mic can't hear the clips or the meeting. Speakers work too; see [Using computer speakers](#using-computer-speakers) below. The in-app guide has a switch that rewrites every step for either one.

---

## Step 1 of 6: Install VB-Cable (one time)

1. Press the Windows key, type `sound settings` and press Enter.
2. Under **Output**, open the dropdown **Choose where to play sound** and look for **CABLE Input (VB-Audio Virtual Cable)**.
3. Under **Input**, open **Choose a device for speaking or recording** and look for **CABLE Output (VB-Audio Virtual Cable)**.
4. If both are there, skip to the checkpoint. If not, install it:
   1. Go to <https://vb-audio.com/Cable/> and click **Download for Windows**. You get a `.zip` file whose name starts with `VBCABLE_Driver_Pack`.
   2. Right-click the `.zip` in your Downloads folder → **Extract All…** → **Extract**.
   3. In the new folder, right-click `VBCABLE_Setup_x64.exe` → **Run as administrator** → **Install Driver**.
   4. Restart the PC.
5. Back in Sound settings, set the **Output** dropdown to your headset (or speakers). Installing VB-Cable sometimes makes the cable your default speaker, which makes the whole PC go silent.

> **Checkpoint:** `CABLE Input` is listed under Output, `CABLE Output` is listed under Input, and Windows is playing sound through your headset again.

## Step 2 of 6: Let Sound WOMP see your audio devices

1. In Sound WOMP, open **⚙ Settings** and press **Allow device access** (on the Audio I/O Setup tab or the General tab).
2. When the browser asks to use your microphone, choose **Allow**.

> **Checkpoint:** the device lists on the General tab show real names, such as `CABLE Input (VB-Audio Virtual Cable)`, instead of "Device 1, Device 2".

## Step 3 of 6: Choose the devices in Sound WOMP

On **⚙ Settings → General**, set:

| Setting | Choose |
|---|---|
| **Output 1: send to Teams** | `CABLE Input (VB-Audio Virtual Cable)` |
| **Output 2: what you hear** | your headset (or speakers) |
| **Microphone** | your real microphone. **Never** choose CABLE Output here. |

> **Checkpoint:** the status bar at the top of Sound WOMP shows a green dot next to **Broadcast to: CABLE Input…**, and **You hear:** shows your headset.

## Step 4 of 6: Send your voice through Sound WOMP

1. Press **Done** to close Settings, then press **🎚 Mixer** at the top.
2. On the **MIC** strip (far left), press **OFF** so it turns green and says **ON**.
3. Talk normally. The MIC meter and the BROADCAST meter (far right) should move.
4. If you ever turned on Windows **Listen to this device** for your mic, turn it off, or the meeting will hear your voice twice.

> **Checkpoint:** the status bar shows **Mic channel: Live** with a green dot, and the BROADCAST meter moves when you talk.

## Step 5 of 6: Point the meeting app at the cable

In the app's audio settings, set **Microphone → CABLE Output (VB-Audio Virtual Cable)** and **Speaker → your headset**. Then turn its noise filter down, so it doesn't strip out the clips:

| App | Setting |
|---|---|
| Microsoft Teams | Settings → Devices → **Noise suppression = Off** |
| Zoom | Settings → Audio → **Background noise suppression = Low**, or turn on **Original sound for musicians** |
| Google Meet and other browser apps | Pick the mic in the app's audio settings and turn noise cancellation off |
| Discord | Settings → Voice & Video → **Noise Suppression = None**; lower the input sensitivity or use Push to Talk |
| OBS, social media live, other apps | Add **CABLE Output** as the audio input or mic source |

> **Checkpoint:** the app's mic meter moves when you talk. In Teams: Settings → Devices → **Make a test call**.

## Step 6 of 6: Test a clip

1. Press **LIVE** at the top of Sound WOMP (the app turns red).
2. Play any clip. The BROADCAST meter in the Mixer and the meeting app's mic meter should both move.
3. Press **DEAD** to go back to preview mode.

From now on, keep Sound WOMP open during calls: it carries your voice to the meeting.

> **Checkpoint:** someone on the call (or a Teams test call) hears both your voice and the clip.

---

## Using computer speakers

Your real microphone hears whatever the speakers play, which causes two side effects:

- **DEAD (preview) mode isn't private.** A preview plays out of the speakers, the mic picks it up, and the meeting hears it quietly and with an echo.
- **LIVE clips can sound doubled:** the meeting gets the clip through the cable, plus a delayed copy through your mic.

To keep it under control:

- Keep the speaker volume moderate, and point the mic away from the speakers.
- Press **M** on the MIC strip in the Mixer while you preview, then unmute.
- Turn the **MONITOR** fader down to about 30%, so clips play quietly on your end.
- Leave the meeting app's echo cancellation on.

## Bluetooth headphones: switch automatically

In **⚙ Settings → 🎧 Audio I/O Setup**, find the **🔄 Switch automatically** box:

1. Turn your headphones on first, so they show up in the list.
2. Tick **Switch automatically**.
3. Pick your **Headphones** and your **Speakers (when the headphones are off)**. Sound WOMP guesses both from the device names.

Windows often lists Bluetooth headphones twice. Pick **Headphones (… Stereo)**, not **Headset (… Hands-Free)**, which sounds like a phone call.

What happens then:

- **Headphones connect:** Output 2 (clip previews) moves to them, the setup switches to headset mode, and a message names the device.
- **Headphones disconnect:** Output 2 moves to the speakers and the setup switches to speaker mode.
- **Sound WOMP opens:** it picks whichever one is connected.
- Output 1 (the cable to the meeting) is never touched, so a switch can't accidentally broadcast your previews.

Your meeting app's own speaker setting is separate, and Sound WOMP can't change it. Most apps follow the Windows default, and Windows usually switches to Bluetooth headphones by itself when they connect.

Devices are matched by name rather than by ID, because Windows can give Bluetooth devices a new ID each time they reconnect.

Problems? See [TROUBLESHOOTING.md](TROUBLESHOOTING.md).
