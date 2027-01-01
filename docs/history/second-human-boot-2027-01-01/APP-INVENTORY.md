# Application inventory after the second boot

The `Name=` of every `.desktop` entry on the installed system, as the founder listed it (`grep -h '^Name='
/usr/share/applications/*.desktop ~/.local/share/applications/*.desktop | sort -fu`), grouped here for the defaults
review (backlog 61). Settings modules and actions that belong to an application are folded into it.

- **UshaOS:** .LEXE, Lexe Builder, UshaOS AI, UshaOS Setup, Welcome Center, Virtual Machine Manager, QEMU, Remote Viewer
- **Other applications present (not yet reviewed):** Brave Origin, VLC media player, qBittorrent, OBS Studio, Kate, KWrite, Konsole, Dolphin,
  Ark, Okular, Gwenview, Spectacle, Elisa, Dragon Player, Filelight, KCalc, KDE Connect, KDE Partition Manager,
  Skanpage, Kamoso, KolourPaint, Kleopatra, KRDC, Krfb, KRdp, Discover, System Monitor, Journald Browser
- **Alternatives the founder named for removal:** Firefox; LibreOffice (Base, Calc, Draw, Impress, Math, Writer)
- **Fedora-branded:** Fedora Account Settings, Fedora Media Writer
- **KDE PIM suite:** Akregator, KAddressBook, KMail, Kontact, KOrganizer, Sieve Editor, PIM Data Exporter, KTnef and
  their groupware connectors (DAV, Google, EWS, Open-Xchange)
- **Games:** KPatience (Aces Up, Baker's Dozen, Castle, Forty & Eight, Freecell, Golf, Grandfather, Grandfather's Clock,
  Klondike, Mod3, Simple Simon, Spider, Yukon), KMahjongg, KMines
- **Other:** NeoChat, Qrca, KMouth, KCharSelect, Orca, On-Screen Keyboard, IBus input-method setup tools, Geoclue Demo
  agent, Help Center, Install to Hard Drive (live only), Zenity, KDialog
- **Not in the list:** ONLYOFFICE, VSCodium and HandBrake. The search covered system and per-user entries only; Flatpak
  entries live under `/var/lib/flatpak/exports`, so these may still have been installed (HandBrake was, per the
  founder's screenshot).
- **Wanted and absent:** Vim (no desktop entry expected), 7-Zip, Docker, a display brightness manager
