# Encryption

*File > Encoding > Encryption* encrypts and decrypts files with GnuPG (`gpg`) or `age`. A program that is not
installed is greyed.

![The Encrypt Files box: the program, a passphrase or recipients' keys, and two options](shots/encryption.svg)

*Encrypt* works on the tagged files, and everything inside a tagged directory. Each file is written beside itself
as `NAME.gpg` or `NAME.age`.

- *Program* is *GnuPG (gpg)* or *age*.
- *Encrypt to* a *Passphrase*, typed twice, or to *Recipients' keys*. Recipients are separated by spaces: key IDs
  or fingerprints for gpg, keys or files of keys for age. *Keys...* picks from gpg's keys.
- *ASCII armor* writes the encrypted files as text; gpg names them `NAME.asc`.
- *Delete originals* removes each file once its encrypted copy is written.

*Decrypt* works on the tagged encrypted files, or the one under the cursor, and writes each back beside itself
under its name without the ending. A passphrase is asked for only when a file needs one, and once for all of them.
