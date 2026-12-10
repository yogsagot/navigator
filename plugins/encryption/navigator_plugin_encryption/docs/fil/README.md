# Encryption

Ang *File > Encoding > Encryption* ay nag-e-encrypt at nagde-decrypt ng mga file gamit ang GnuPG (`gpg`) o `age`.
Kulay-abo ang programang hindi naka-install.

![Ang Encrypt Files box: ang programa, isang passphrase o mga key ng tatanggap, at dalawang opsyon](shots/encryption.svg)

Gumagana ang *I-encrypt* sa mga markadong file, at sa lahat ng nasa loob ng markadong direktoryo. Isinusulat ang
bawat file sa tabi nito bilang `NAME.gpg` o `NAME.age`.

- Ang *Programa* ay *GnuPG (gpg)* o *age*.
- *I-encrypt sa* isang *Passphrase*, na itinatype nang dalawang beses, o sa *Mga key ng tatanggap*. Pinaghihiwalay
  ng espasyo ang mga tatanggap: key ID o fingerprint para sa gpg, mga key o file ng mga key para sa age. Pumipili
  ang *Mga key...* mula sa mga key ng gpg.
- Isinusulat ng *ASCII armor* ang mga na-encrypt na file bilang teksto; pinapangalanan sila ng gpg na `NAME.asc`.
- Inaalis ng *Burahin ang mga orihinal* ang bawat file kapag naisulat na ang na-encrypt na kopya nito.

Gumagana ang *I-decrypt* sa mga markadong na-encrypt na file, o sa nasa ilalim ng cursor, at isinusulat ang bawat
isa pabalik sa tabi nito sa pangalang walang hulapi. Hinihingi lamang ang passphrase kapag kailangan ito ng file,
at isang beses para sa lahat.
