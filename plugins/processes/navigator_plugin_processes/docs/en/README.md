# Process list

*Utilities > Plugins > Process list* shows the running processes.

![The Process list window: eight processes with their user, state, CPU share, memory and command](shots/process-list.svg)

| Key | What it does |
|---|---|
| Typing, `F4` | Filter the list to the processes whose command, name, user or number contains the text; `Esc` clears it |
| `Ctrl+T` | Show the processes as a tree of parents and children |
| `Ctrl+H` | Show only your own processes |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Sort by number, user, state, CPU load, memory, command |
| `Left`, `Right` | Scroll long commands |
| `F3` | Show the details of a process |
| `F7` | Send a signal you choose |
| `F8`, `Del` | End the process, after asking |
| `Ctrl+R` | Read the list again |

A click on a column's title sorts by it. When a signal is refused for want of permission you are offered to send
it as root.

## System monitor

*Utilities > Plugins > System monitor* shows the load on each processor, the memory and swap in use, and the temperatures
and fan speeds the machine reports.

![The System monitor window: a bar for each processor, memory and swap, and two temperatures](shots/system-monitor.svg)

*Options > Settings > Processes* says how often each window reads again, in seconds; 0 reads only when you
press `Ctrl+R`.
