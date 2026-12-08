# Mail

The mail plugin opens mail files the way Navigator opens a zip: `Enter` on an `.eml` (one message) or an `.mbox` (a
mailbox of many) goes inside it. View what is there with `F3`, and copy attachments out to the other panel with `F5`.
Nothing inside can be changed.

## What is inside

An `.mbox` holds one directory for each message, numbered in the order they are in the file, with the date and the
subject: `12 2026-12-01 Invoice for November`. An `.eml` holds the same files directly.

| File | What it is |
|---|---|
| `message.txt` | Who it is from and to, the date and the subject, then the message's text |
| `message.html` | The HTML version of the message, when it has one (`F3` shows it laid out) |
| `message.eml` | The message as it is in the file, headers and all |
| Each attachment | Under its own name. Two attachments with one name are numbered (`data (2).csv`); one without a name is called `attachment-N` |
| A forwarded message | As `Subject.eml`, which `Enter` goes into in its turn |

## Other mail files

A mail file without one of these extensions -- Thunderbird's `Inbox`, a single file of a Maildir -- is opened with
`Ctrl+PgDn` (`File > Archive > Open archive`) on it.

A large mailbox is read once when it is opened, under a box that `Esc` stops.

## Settings

`[plugin_mail] enter_opens_mail` in `navigator.ini` (on at first): off, `Enter` on an `.eml` or `.mbox` opens it as any
other file, in your mail program; `Ctrl+PgDn` still goes inside. It takes effect at the next start.
