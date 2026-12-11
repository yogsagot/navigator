# API client

![A request in the API client: the method and URL, the environment, the request's pages, and the JSON it got back](shots/api-request.svg)

The API client sends HTTP requests and shows what comes back, as Postman and Bruno do. It keeps requests the way
Bruno does: a **collection** is a folder holding a `bruno.json` file, and each request is a `.bru` text file in it,
so a collection can be browsed in a panel, kept in git and opened in Bruno too.

`Enter` on a `.bru` file opens the request in its window. *Utilities > Plugins > API client* has the rest:

| Entry | What it does |
|---|---|
| *New request...* | A request in the panel's directory, named in a box. A directory in no collection is made one |
| *Import cURL...* | A `curl` command, pasted, opened as a new request |
| *Import Postman...* | A Postman collection (v2.1) made a collection in a new folder of the panel's directory |
| *Import OpenAPI...* | An OpenAPI 3 document (JSON or YAML) made a collection: a request for each operation, a folder for each tag, an environment for each server |
| *Environments...* | The environments of the collection the panel is in |
| *History...* | What was sent, newest first |

## The request window

The top line holds the method, the URL and *Send*; the line under it, the **environment** the request's
`{{variables}}` are filled from. Under them are the request's pages:

- *Params*: the query. It follows the URL, and the URL follows it.
- *Headers*: the request's own headers. Those of its folders and of the collection (`folder.bru`,
  `collection.bru`) are added when it is sent, the request's own winning.
- *Body*: its kind -- none, JSON, text, XML, a URL-encoded form or a multipart form -- and its text, in the editor,
  or its fields. A multipart field whose value is `@file(path)` sends that file.
- *Auth*: none, *inherit* (the folder's or the collection's), Basic, Bearer, an API key in a header or the query,
  or OAuth2 client credentials, whose token is fetched once and kept until it expires.
- *Vars*: the request's own variables.

On a page of lines, `Ins` adds one, `Enter` edits it, `Del` deletes it and `Space` switches it between sent and
kept but not sent, as the buttons beside the list do.

Under the pages is what came back: the status, the time it took and the size, then the body -- JSON indented and
coloured, Markdown and HTML shown as `F3` shows them -- and the headers. A variable nothing sets is named beside
the environment, and sent as it is written.

| Key | What it does |
|---|---|
| `Ctrl+Enter` | Send the request. *Request > Stop* stops it |
| `F2` | Save the request to its `.bru` file. A request never saved asks for a name |
| `F3` | The response's body in a viewer window |
| `Shift+F3` | A JSON body as `F3`'s data tree |
| `Shift+F2` | Save the response's body to a file |

*Request > Copy as cURL* puts the request on the clipboard as a `curl` command, its variables filled in and its auth
added. Saving keeps what the window does not show: a collection made in Bruno keeps its scripts and tests, which
the API client does not run.

## Variables and environments

`{{name}}` in the URL, a header, a field or the body is filled in when the request is sent, from the first of these
that sets it: the request's own variables, its folders' (the nearest first), the environment chosen, then the
collection's own. `{{process.env.NAME}}` reads the `.env` file beside `bruno.json`, then Navigator's own
environment.

*Environments...* lists the collection's environments (`environments/NAME.bru`) and the variables of each. A
variable marked *Secret* keeps its value in the desktop's keyring, never in the file: the file only names it, so a
collection can be shared without its passwords and tokens. Without a keyring, put a secret's value in the `.env`
file under the same name.

## History

Each request sent is kept with what it got back. *History...* lists them; the filter keeps the lines holding what is
typed in it. `Enter` opens a request as it was sent, unsaved, its answer shown; `F3` shows the answer; `Del` deletes
the entry. *Clear History*, on the Startup page of *Options > Settings*, empties it at each start, as it does
Navigator's own histories.

## In the panels

The *Method* column, ticked in *Columns Setup*, shows each request's method beside its name. A right click on a
`.bru` file offers *Open in API client* and *Copy as cURL*, the request as it is written.

## Settings

*Options > Settings > API client* has the timeout, whether redirects are followed and certificates checked, the
largest response body read, how many requests the history keeps, and whether `Enter` on a `.bru` file opens it here.
The plugin needs `httpx`; without it nothing is sent, and the request window says what to install.
