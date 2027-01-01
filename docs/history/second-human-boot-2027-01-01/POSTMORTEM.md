# Second boot postmortem (founder)

The founder's findings, 1 January 2027, in their words (spelling kept; the test account's name and long terminal output
removed). The engineering response is in `docs/backlog.md` (rows 60 onwards).

## On the post-install boot

1. Artifacts and wrong prompts are substantially reduced.
   1. There is an error displaying the region of the machine when making that selection on setup. Much better than first.
2. First access of the account's typography leaves a lot to be desired. "I'm not sure why we are still asking to have
   usha os things installed when its called usha os that's kind of the point." It is established that the founder does
   not want the floating window enabled on the first UshaOS boot: "there is a difference between offering the user a
   choice and just including willy nilly." Brave Origin is chosen over Firefox, hence Firefox should not be installed on
   the machine at all; similarly ONLYOFFICE is chosen, so LibreOffice is out. VSCodium installed, but it could not be
   confirmed whether it was available on first boot.
3. The UshaOS AI shortcut only works from Start by clicking it manually. Wanted: Usha key + A, I as default behaviour.
   The rest of the shortcuts are liked.
4. The UshaOS installer is nice, but it is for software that is not installed and for returning to Fedora. "We should
   not waste the user's time if they know usha os comes with brave origin and the others. Get those installed and get
   rid of the fedora pre installed."
   1. The thumbnails for the Flatpaks are broken (HandBrake shows a blank icon).
5. "I never ever want a floating taskbar out the box."
6. The Start menu is actually better looking, but the founder liked the separator given in the first boot build (photo
   to follow). "Hot dog man needs to be nuked from the start menu, why is it still there at all."
7. Install time on a 10-core, 10 GB RAM VM was about 6 min 30 s for the full install: "actually not half bad". A
   definite improvement over the first, but not including software and treating the UshaOS installer as the de facto
   installer for everything is a weak idea. Next feature idea: a profile that can upload your preferences to a machine.
8. The Chameleon architecture has only been partially, and not well, implemented. Chameleon is the UshaOS feature that
   lets the user switch desktop environments on the fly: KDE to GNOME, GNOME to i3, i3 back to KDE, once the files are
   downloaded. Rebasing to other UshaOS variants is nice, but that should be a UshaOS variant switch, not an invocation
   of Chameleon. (The founder's search showed Chameleon used only for manifest profile layering, and `ushaos profiles`
   listing the editions.)
9. "I've been kind of lax on the dev environment here. This is Usha DevOps 3 level required and I'm seeing none of that.
   I've made the deliverables clear; next time ask or hold your piece on the architecture." With access to Fedora's
   source: "rip out fedora default package mine in ship it with lexe and usha vm built in. You can return to fedora but
   we should not ship fedora then install usha os on top of fedora, its only usha os, we use it as a base. Rip out all
   fedora naming and make it UshaOS; we use fedora for simple update life, not to predecide what comes on the machine."
10. Defaults. The installed application list is in [APP-INVENTORY.md](APP-INVENTORY.md); non-UshaOS alternatives are to
    be ripped out. For starters, wanted: Brave, VLC, qBittorrent, VSCodium, Vim, 7-Zip, a confirmed working maximize
    shortcut (Usha+Up, or Usha+Shift+Up, which works where Usha+Up often does not), Docker, Git, and a display
    brightness manager (the Twinkle Tray role; KDE supports it). "And start implementing features from competitors,
    that's the point of FOSS." **No more Hot Dog Man.**

## Usha VM

Still not working out of the box at all. To try to make it work, the founder cloned the repository (main at `ff7a6e4`)
and ran `sudo python3 -m ushaos apply --enable vm --yes`. That transaction installed `ollama` and, as its dependencies,
`ollama-rocm` and the ROCm stack: 30 packages, about 2 GiB downloaded, 6 GiB installed, on a Hyper-V guest with no AMD
GPU. `ushaos features` then showed `vm on`, `ushaos plan --enable vm` reported no changes, and `qemu-kvm`, `libvirt` and
`virt-manager` were installed. The founder then ran `dnf install @virtualization virt-install virt-viewer ...`,
`systemctl enable --now libvirtd`, added the user to the `libvirt` and `kvm` groups, and autostarted the default
network. Before that, `libvirtd` was not enabled.
