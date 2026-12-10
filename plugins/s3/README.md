# Amazon S3 for Navigator

A Navigator plugin for `s3://[key@]endpoint[:port]/bucket/key` and `s3+http://` (plain HTTP): Amazon S3 and any
endpoint speaking its protocol (MinIO, Ceph, R2, B2, Wasabi, Spaces) in a panel -- the buckets at the root, prefixes
as directories, copying both ways, erasing and renaming, through boto3. It was Navigator's own drive until
2026-12-10. Its user's manual is [navigator_plugin_s3/docs/en/README.md](navigator_plugin_s3/docs/en/README.md),
F1's page under *Plugins* once it is installed.

It needs `boto3`, which installing it brings. It is **not** part of Navigator's own packages; users install it from
the plugin index:

```
nav plugin install s3
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/s3                      # Navigator with it loaded from here
nav plugin check plugins/s3                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/s3/tests  # its tests, against moto's S3 server (requirements-dev.txt)
```

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: `s3+http` and `s3` registered, the second with Navigator's generic link manager read through a `sessions.LinkForm` (the TLS box choosing the scheme, *Endpoint*, *Access key*, *Bucket/dir*, Amazon's endpoint to start from, the secret key's question) |
| `drive.py` | `S3Drive`: the endpoint and credentials, buckets at the root, prefixes as directories, multipart uploads, ranged reads |
