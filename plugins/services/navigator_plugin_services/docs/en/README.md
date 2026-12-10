# Services

*Utilities > Plugins > Services* lists the system's services and controls them, through systemd, OpenRC, runit or SysVinit.

![The Services window: seven units with their state and whether they start at boot](shots/services.svg)

| Key | What it does |
|---|---|
| `Enter` | Show the details of a service |
| `F3` | Show its log, and follow it |
| `F4` | Edit its configuration |
| `F5`, `F6`, `F7` | Start, restart, reload |
| `F8`, `Del` | Stop, after asking |
| `Ctrl+E`, `Ctrl+D` | Enable and disable starting at boot |
| `Ctrl+U` | Show your own services |
| `Ctrl+A` | Show units of every type |
| `Ctrl+S` | Filter the list |
| `Ctrl+R` | Read the list again |

Changing a system service usually needs root, which you are offered.

*Options > Settings > Services* says which service manager the window talks to (*Automatic* is the one
running), how often it reads the services again (0: only on `Ctrl+R`), and how many of a log's last lines `F3`
shows before following it.
