# Amazon S3

The S3 plugin opens buckets in a panel: on Amazon S3, or on any service that speaks its protocol, such as MinIO,
Ceph, Cloudflare R2, Backblaze B2, Wasabi or DigitalOcean Spaces. Browse them, view and edit files, and copy files in
and out with `F5`. It needs the `boto3` Python package, which installing the plugin brings.

## Opening a bucket

`Utilities > Link > S3 (Amazon S3)...` (or *S3* under *Link* in the `Alt+F1`/`Alt+F2` box) opens a link manager
like the other protocols' (Help's *Connections* page), with these lines:

| Line | What it is |
|---|---|
| *Endpoint* | The service's address. A new link starts with Amazon's, `s3.amazonaws.com`; a regional one such as `s3.eu-west-1.amazonaws.com` works too. Any other address, such as `minio.lan:9000`, is a service of its own |
| *Access key* | Who you are. Empty uses the AWS credentials already set up (the environment, `~/.aws`, an instance's role); the name of a `~/.aws` profile uses that profile; anything else is an access key ID, and its secret key is asked for as a password |
| *Bucket/dir* | The bucket, and a directory inside it, where the panel starts. Empty lists the buckets |
| *Encrypt with TLS (HTTPS)* | Ticked, the service is reached over HTTPS (`s3://`); unticked, over plain HTTP (`s3+http://`), as a MinIO on the next machine often is |

The secret key can be kept in the desktop's keyring when it is asked for; it is never written anywhere else.

From the command line: `nav s3://s3.amazonaws.com/bucket/dir`, or `nav s3+http://KEY@minio.lan:9000/bucket`.

## What is shown

The root lists the account's buckets. A key that may not list them can still open a bucket by name. Inside a
bucket, directories are the objects' prefixes up to a `/`.

- A file is uploaded whole when it is copied in: a large one goes up in parts as it is read.
- Renaming a file copies it on the server and deletes the original. A directory is copied and then deleted.
- Objects have no permissions, owners or links to set, and their time is when they were uploaded.

## When it fails

An endpoint that cannot be reached closes the connection, and the panel goes back to the disk. A wrong secret key is
asked for again. With no credentials at all, Navigator says to give an access key or set one up in `~/.aws`.
