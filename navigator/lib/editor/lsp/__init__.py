"""The editor's language servers (the Language Server Protocol): a departure, asked for.

DN's editor knew nothing of the languages it edited beyond ``DN.HGL``'s
colours.  With Editor > Options > *Language server* on, a text whose name
``lsp.ini`` gives a server is opened on it, every edit sent, and what the
server reports is underlined in the text and marked in the line gutter
(Editor > Search > *Next problem*, Alt+Down).

- :mod:`.protocol` -- framing, positions, URIs;
- :mod:`.config` -- ``lsp.ini``;
- :mod:`.client` -- one server's process and JSON-RPC;
- :mod:`.servers` -- the servers running, shared by command and project root;
- :mod:`.sync` -- one text open on a server, and its problems.
"""
