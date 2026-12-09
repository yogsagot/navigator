# Assistant

The assistant plugin asks Claude, Anthropic's AI model, to explain files, to write a shell command for what you
describe, and to write commit messages. It sends something only when you choose one of its commands, and it says
what it sends before the first request of a session.

You need an Anthropic API key, from the Claude Console (`console.anthropic.com`). Set it in
`Options > Settings > Assistant` with *API key...*, or in the `ANTHROPIC_API_KEY` environment variable. If the
Anthropic command-line tool is logged in (`ant auth login`), that is used when no key is set. Requests are billed to
the key's account.

## Commands

| Command | Where | What it does |
|---|---|---|
| *Explain this file* | `Utilities > Plugins > Assistant`, a file's right-click menu (under *Plugins*) | Sends the file under the cursor and opens Claude's explanation in the viewer: what the file is, how it is put together, what stands out |
| *Summarise this file* | The same | The file's gist in a few sentences and its main points |
| *Command from description...* | `Utilities > Plugins > Assistant` | Asks what the command should do, and puts the command Claude writes on the command line, with a note saying what it does. **It is not run**: read it, change it if you need to, and press `Enter` yourself |
| *Suggest message (Assistant)...* | The git plugin's Commit window, `Git` menu | Sends what is staged (`git diff --cached`) and puts the message Claude writes in the message line. Edit it before you commit |

The answers to *Explain* and *Summarise* are Markdown pages, kept in Navigator's cache directory, so you can open them
again from `File View History`.

## What is sent

- *Explain* and *Summarise*: the file's name and its text. A file bigger than the limit in the settings (256 KiB at
  first) is asked about: you can send its first part or nothing. Binary files are not sent.
- *Command from description*: what you typed, the active panel's directory path, the name of your shell and of your
  operating system. No file names and no file contents.
- *Suggest message*: the staged changes, up to the same limit.

The first request of each Navigator session asks before sending, naming what is sent and the model. Nothing is sent
when Navigator starts, when a directory is listed, or when you view a file.

When the model declines to answer, you are told so. With Opus and Sonnet, the request carries Anthropic's server-side
fallback: if one model declines for safety reasons, another one Anthropic chooses answers instead, within the same
request.

## Settings

`Options > Settings > Assistant`:

| Setting | What it does |
|---|---|
| *Model* | Claude Opus 5.5 (the most capable, at first), Sonnet 5.5 (faster, half the price) or Haiku 5.5 (the fastest and cheapest) |
| *Effort* | How much the model thinks before it answers. *Medium* at first; *High* is slower and costs more, *Low* is quicker |
| *Most of a file sent* | The limit above which a file is asked about, in KiB |
| *Ask before a session's first request* | Off, nothing is asked unless a file is too big |
| *API key...* | Sets the key, kept in the desktop's keyring when *Save in keyring* is ticked, else in `navigator.ini` as plain text. An empty key removes it. The line beside it says where the key in use comes from |
