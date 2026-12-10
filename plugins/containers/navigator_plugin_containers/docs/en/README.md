# Containers and Android

The Containers and Android plugin opens the files inside a running Docker or Podman container, or on an Android
phone or tablet, in a panel: browse, view and edit them, and copy files in and out with `F5`. It also opens a shell
there. Every step runs a command: `docker exec`, `podman exec` or `adb shell`, so the command must be installed. An
entry whose command is missing is greyed, and its tooltip says what to install.

## Opening a container or a device

`Utilities > Link > Docker container...`, *Podman container...* or *Android device (adb)...* (also under *Link* in
the `Alt+F1`/`Alt+F2` box) opens a link manager like the other protocols'. Below your saved links it lists what is
there now: the running containers with their images, or the attached devices with their models. Choose one and
*Connect*. `Ctrl+R` reads the list again, and *New* keeps the one chosen as a saved link.

| Line | What it is |
|---|---|
| *Container* | The container's name or ID |
| *User* | Who to run as inside the container (`exec -u`). Empty is the container's own user |
| *Serial* | The device's serial, as `adb devices` lists it. A device on the network has its port too |
| *Directory* | Where the panel starts. Empty is the container's working directory, or `/sdcard` on a device |

From the command line: `nav docker://web/srv`, `nav podman://box/`, or `nav adb://R58M123ABC/sdcard/DCIM`.

A device must have USB debugging on and allowed for this computer. A device that has not allowed it yet is listed as
*unauthorized*; allow it on the device, then try again.

## What works

Viewing, editing, copying in and out, making directories, renaming, deleting, attributes and links all work, as on
a server. A container needs a shell (`sh`) and the usual tools (`ls`, `stat`, `cat`) for its files to be read; a
container built without them cannot be opened, which Navigator says. A container that stops while it is shown
closes the connection, and the panel goes back to the disk.

## A shell there

`Utilities > Remote shell > Docker container...`, *Podman container...* or *Android device (adb)...* picks a place in
the same link manager and opens a shell there in a window: `docker exec -it` with the user's login shell, or
`adb shell`, in the directory chosen. The window closes when the shell ends, and stays when the command itself
failed, so that you can read why.
