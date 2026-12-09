# Vaults

The vaults plugin opens encrypted vaults in a panel: you give the password, and the panel shows the files inside,
decrypted, to work with as any directory. Locking the vault closes it again.

| Kind | What a vault is | Needs |
|---|---|---|
| gocryptfs | A directory holding `gocryptfs.conf` | `gocryptfs` and FUSE |
| CryFS | A directory holding `cryfs.config` | `cryfs` and FUSE |
| VeraCrypt | A volume file, `.hc` (or TrueCrypt's `.tc`) | `veracrypt`, and permission to mount (it asks for it through sudo) |

A kind whose program is not installed says what to install.

## Opening

- `Enter` on a vault's `gocryptfs.conf` or `cryfs.config`, or on a VeraCrypt volume.
- `Disk > Plugins > Encrypted vaults > Open vault...`: the vault under the cursor, or the vault directory the panel is in.
- *Open vault...* in the right-click menu (under *Plugins*) of a vault.

The password is asked in a box (again, if it was wrong) and handed to the tool privately: it never appears on a
command line other users could see. The vault is opened in a private directory of Navigator's, and the panel goes
there. Open vaults are listed in the `Alt+F1`/`Alt+F2` box.

## Locking

`Disk > Plugins > Encrypted vaults > Lock vault` locks the vault the panel is in (or asks which, when several are open), and
*Lock all* locks every one. Each panel inside it first goes back to the vault in its directory, so nothing holds it
open; a vault still busy for a moment is tried again.

When Navigator quits, the vaults it opened are locked. A vault left open by a session that did not end normally is
tidied at the next start.

## Settings

In `navigator.ini`, under `[plugin_vaults]`:

| Setting | What it does |
|---|---|
| `enter_opens_vault` | `Enter` on a vault's configuration file or volume opens the vault (on at first); off, `Enter` opens it as any file |
| `lock_on_exit` | Lock the open vaults when Navigator quits (on at first) |
