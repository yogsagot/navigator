# Cron

The cron plugin shows everything that runs on a schedule on this computer in one window: your own crontab, the
system's crontabs (`/etc/crontab` and `/etc/cron.d`), and systemd's timers, the system's and your own.

## The window

`Utilities > Plugins > Cron jobs and timers...` opens it. Each row is a job or a timer, the next to run first:

| Column | What it shows |
|---|---|
| *Next* | When it runs next, worked out from the schedule (for a timer, as systemd says); `@reboot` for a job that runs at start-up |
| *Schedule* | The cron schedule (`*/15 * * * *`, `@daily`), or *timer* |
| *User* | Whom it runs as |
| *From* | `crontab` for yours, the system file's name, or the timer's unit (*(yours)* for your own) |
| *Command* | What runs, or the service a timer starts |

A row's tooltip says when a timer last ran, and which line of which file a job is on. A job that will not run again on
its schedule is dimmed. `Ctrl+R` reads everything again.

## Keys

| Key | What it does |
|---|---|
| `F4`, `Enter` | *Edit*: your crontab, or the system file the job is in, in Navigator's editor |
| `Ins` | *New*: your crontab in the editor, with a line saying how a job is written |
| `F3` | *Log*: a timer's service's journal, followed in the viewer (cron writes its jobs' output to the system log, or mails it) |
| `F5` | *Run now*: a timer's service started now; a cron job's command put on the command line for you to read and run |

## Editing your crontab

`F4` on one of your jobs (or `Ins`) opens your crontab in the editor. When you save it (`F2`), it is installed with
`crontab`, and the window reads it again. If cron refuses it -- a mistake in a schedule -- what cron said is shown and
nothing changes: fix the line and save again.

The system's crontabs open as they are; saving them needs root, which the editor offers (*As root*). A timer is a
systemd unit: edit it in `Utilities > Plugins > Services` (`F4`).
