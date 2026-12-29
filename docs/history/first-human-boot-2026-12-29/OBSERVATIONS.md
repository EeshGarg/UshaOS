# Observations

Seen in the recordings unless another source is named. This is a record, not a diagnosis. Causes belong in the separate
technical postmortem. Recording times refer to the main recording.

## Worked

- The image booted under Secure Boot, installed to disk, and the installed system booted.
- First-time setup, account creation, sign-in and the Plasma desktop.
- Networking, including system package installation and web browsing. A speed test was reading about 280 Mbps (22:12).
- UshaOS Setup installed the Brave browser (12:26 shows its log).
- A 4K-labelled online video played (12:12), and a browser benchmark ran (13:12). Its result was not captured.
- VLC and Lexe Builder opened (14:48, 15:42).
- Changing the display size enlarged the desktop (between 11:48 and 12:00).
- The founder wrote, exported and shared a document from inside UshaOS.

## Failed or incomplete

- **UshaOS Setup opened during first-time setup**, before any user account existed (05:46). It asked for the root
  password, and authentication failed (06:12).
- **Devices and Drivers was empty**: "no PCI devices found (is /sys mounted?)" (22:48).
- **No sound device** in the guest: "No output or input devices found" (12:24).
- **Package manager lock.** `sudo dnf update` waited because UshaOS Setup was installing Brave at the same time (08:50).
  A later update completed (11:00).
- **The Server edition became the desktop edition.** After the founder changed the selection in Setup, its log ended with
  `switched to desktop` (16:18). In this commit Setup always switches to `desktop`. Commit `3236c72`, made before this
  boot but after this build's source, changed that.
- The same operation removed Brave and undid the other selected apps (16:14).
- Shutdown after installation waited on a Plasma service; at least 12 seconds were shown (04:40).

## Reported by the founder

The founder's own notes on what worked and what failed are private and unedited. They are kept in the archive for the
postmortem and are not summarized here.

## Unexpected

- The guest showed its own first-run windows on top of each other at first boot.
- Lexe Builder used a GTK-style folder window on a KDE desktop (16:02).
- A link shared from inside UshaOS first opened as "This Link No Longer Works" on the host (29:12) while the document
  opened in the guest (29:36).
