# Trezorji

Vtičnik za trezorje odpira šifrirane trezorje v plošči: vnesete geslo in plošča pokaže datoteke v trezorju,
dešifrirane, da z njimi delate kot s katero koli mapo. Ko trezor zaklenete, se znova zapre.

| Vrsta | Kaj je trezor | Potrebuje |
|---|---|---|
| gocryptfs | Mapa, ki vsebuje `gocryptfs.conf` | `gocryptfs` in FUSE |
| CryFS | Mapa, ki vsebuje `cryfs.config` | `cryfs` in FUSE |
| VeraCrypt | Datoteka nosilca, `.hc` (ali TrueCryptova `.tc`) | `veracrypt` in dovoljenje za priklop (zanj vpraša prek sudo) |

Pri vrsti, katere program ni nameščen, piše, kaj je treba namestiti.

## Odpiranje

- `Enter` na trezorjevi datoteki `gocryptfs.conf` ali `cryfs.config` ali na nosilcu VeraCrypt.
- `Disk > Vtičniki > Šifrirani trezorji > Odpri trezor...`: trezor pod kazalcem ali mapa trezorja, v kateri je plošča.
- *Odpri trezor...* v kontekstnem meniju trezorja (pod *Vtičniki*).

Geslo se vpraša v oknu (znova, če je bilo napačno) in se orodju preda zasebno: nikoli se ne pojavi v ukazni
vrstici, ki bi jo lahko videli drugi uporabniki. Trezor se odpre v zasebni mapi Navigatorja in plošča gre tja.
Odprti trezorji so navedeni v seznamu `Alt+F1`/`Alt+F2`.

## Zaklepanje

`Disk > Vtičniki > Šifrirani trezorji > Zakleni trezor` zaklene trezor, v katerem je plošča (ali vpraša, katerega, če jih je odprtih več), in
*Zakleni vse* zaklene vse. Vsaka plošča v njem se najprej vrne v mapo, v kateri trezor leži, da ga nič ne drži
odprtega; trezor, ki je še za trenutek zaseden, se poskusi zakleniti znova.

Ko se Navigator konča, se trezorji, ki jih je odprl, zaklenejo. Trezor, ki je ostal odprt po seji, ki se ni
končala normalno, se pospravi ob naslednjem zagonu.

## Nastavitve

V `navigator.ini`, pod `[plugin_vaults]`:

| Nastavitev | Kaj naredi |
|---|---|
| `enter_opens_vault` | `Enter` na trezorjevi nastavitveni datoteki ali nosilcu odpre trezor (sprva vklopljeno); izklopljeno pa `Enter` odpre datoteko kot katero koli drugo |
| `lock_on_exit` | Zaklene odprte trezorje, ko se Navigator konča (sprva vklopljeno) |
