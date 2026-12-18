# HTTP kataloogid

Plugin HTTP kataloogid avab paneelil veebiserveri kataloogiloendi: lehed, mille Apache, nginx, lighttpd, Caddy või `python -m http.server` kataloogist teevad, näiteks distributsiooni peegel, ehitusserveri allalaadimised või kolleegi jagatud kaust. Nende failid loetletakse nagu kataloogi omad. `F3` näitab ühte, `F5` kopeerib failid sealt teisele paneelile ja `Enter` läheb kataloogi sisse.

## Avamine

- `Tööriistad > Ühendus > HTTP kataloog...` või *HTTP kataloog...* `Alt+F1`/`Alt+F2` loendi osas *Ühendus*: sisestage
  aadress, näiteks `https://mirror.example.org/pub/`.
- Käsurealt käivitamisel: `nav https://mirror.example.org/pub/`.

`Alt+H` (Katkesta ühendus) sulgeb selle, nagu iga ühenduse.

## Mida näidatakse

Nimed tulevad lehe linkidest: iga link millelegi selles kataloogis on kirje ja `/`-ga lõppev link on kataloog. Lingid mujale, lehe sortimislingid ja selle ülemkataloog jäetakse välja. Aeg ja suurus on need, mida leht näitab. Paljud serverid ümardavad suurust (`12K`), nii et paneeli suurused võivad olla ligikaudsed; vaatamisel või kopeerimisel kasutatakse serveri täpset suurust.

`F3` loeb suurt faili tükkhaaval, kui server seda lubab, nii et suur fail avaneb kohe. Muidu tuuakse fail enne tervikuna ära. Midagi ei saa kirjutada: paneelile kopeerimine, kustutamine, ümbernimetamine ja kataloogide loomine on hallid.

## Paroolid

Server, mis küsib parooli, vajab aadressis kasutajanime: `https://ann@files.example.org/private/`. Navigator küsib siis parooli ja *Salvesta võtmerõngasse* hoiab seda töölaua võtmerõngas. Parool saadetakse ainult sellele serverile ega anta edasi sinna, kuhu server ümber suunab.

Eelistage kõige jaoks, mis vajab parooli, `https://` aadresse: üle `http://` liigub parool krüptimata.
