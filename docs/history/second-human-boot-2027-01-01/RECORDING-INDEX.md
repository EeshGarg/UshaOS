# Recording index

One screen recording by the founder. **Private: do not distribute without the founder's explicit permission.** It shows
the host's desktop and file-transfer sites. It is kept with the demo milestones, not in this repository.

| File | Started (EST) | Length | Size in bytes | SHA-256 |
|---|---|---|---|---|
| `2027-01-01 00-42-45-under-500MB.mp4` | 00:42:45 (05:42:45Z) | 58 min 24 s | 255,993,336 | `baadca46f2cf4421e61a7230b2019d4c7f0821ab0d1292fc56fdf71e682baf44` |

1280x720, 30 frames per second, H.264 video at about 0.55 Mbps, AAC stereo audio at 48 kHz, MP4. The original has not
been changed.

## Timeline

Read from one frame per minute, so an event can be up to a minute from the time shown.

| Time | Event |
|---|---|
| 00:00 | Hyper-V window: the installer's destination page. Title: "UshaOS on Fedora Linux 45 (KDE Plasma Desktop Edition) Installation" |
| 01-05 | Installing, beside a stopwatch on the host |
| about 06 | "Successfully installed" (the stopwatch reads about 5 min 10 s) |
| about 07 | Restart |
| about 08 | The installed desktop: Start button, fixed-looking taskbar, System Settings open |
| 09-20 | The founder writes the postmortem in a browser and asks an AI assistant about Usha VM |
| 13-15 | A terminal: `ushaos apply --enable vm`, downloading the ROCm stack (about 2 GiB) |
| 20-40 | More postmortem writing; the terminal checks `ushaos plan`, the virtualization packages, and the application list |
| 40-58 | File transfers on the host, then the host desktop |

The founder's own figure for the whole install is about 6 min 30 s on a 10-core, 10 GB VM.
