# Web share

The web share plugin sends files to a phone, a tablet or another computer on the same network, without cables, cloud
or apps: Navigator offers the files on a temporary web page, and the other device opens it by scanning a QR code.

## Sharing

Select files (and directories) and choose `Utilities > Plugins > Web share...`, or *Share on the network...* in the right-click
menu (under *Plugins*). A window opens with:

- a QR code: scan it with the phone's camera to open the page;
- the address, to type into another computer's browser (`Copy address` puts it on the clipboard);
- how many times something has been downloaded, in the title and beside the address.

The page lists what is shared: each file to download, each directory as a zip of what is in it, and, with more than
one, everything as one zip. Close the window, or press *Stop sharing*, to end the share; it also ends when Navigator
quits. You can go on working in Navigator while it shares.

## What it is safe to know

- The address holds a random code. A device without it -- or with a wrong one -- gets *not found*, and nothing else is
  ever offered: only what you selected, never other files of the computer. A link inside a shared directory that
  leads out of it is left out of its zip.
- The share is on the local network only, and lasts only while its window is open.
- The page is plain HTTP, not HTTPS: anyone on the same network who sees the address could fetch the files. Use it on
  a network you trust (home, not a café's Wi-Fi).
- A firewall on this computer may keep other devices out: allow the port shown in the address, or set a fixed port
  (below) and allow that.

## Receiving files

With `allow_upload` on, the page also has *Send files here*: files sent from the phone land in the panel's directory,
under their own names (numbered if the name is taken), each no larger than the limit. Off at first.

## Settings

In `navigator.ini`, under `[plugin_share]`:

| Setting | What it does |
|---|---|
| `allow_upload` | The page takes files sent to it (off at first) |
| `max_upload_mib` | The largest file that can be sent, in MiB (2048) |
| `address` | The address to share on; empty, this computer's address on the local network |
| `port` | The port; 0 (at first), any free one |

The QR code needs the `segno` Python package; without it the window shows the address only.
