# Seifid

Seifide plugin avab krüpteeritud seifid paneelis: te annate parooli ja paneel näitab seifis olevaid faile dekrüpteerituna, et saaksite nendega töötada nagu iga kataloogiga. Seifi lukustamine sulgeb selle uuesti.

| Liik | Mis on seif | Vajab |
|---|---|---|
| gocryptfs | Kataloog, milles on `gocryptfs.conf` | `gocryptfs` ja FUSE |
| CryFS | Kataloog, milles on `cryfs.config` | `cryfs` ja FUSE |
| VeraCrypt | Köitefail, `.hc` (või TrueCrypti `.tc`) | `veracrypt` ja õigust haakida (küsib seda sudo kaudu) |

Liik, mille programm pole paigaldatud, ütleb, mida paigaldada.

## Avamine

- `Enter` seifi failil `gocryptfs.conf` või `cryfs.config` või VeraCrypti köitel.
- `Ketas > Pluginad > Krüpteeritud seifid > Ava seif...`: kursori all olev seif või seifikataloog, milles paneel on.
- *Ava seif...* seifi paremklõpsumenüüs (all *Pluginad*).

Parool küsitakse dialoogiaknas (uuesti, kui see oli vale) ja antakse tööriistale privaatselt: see ei ilmu kunagi käsureale, mida teised kasutajad võiksid näha. Seif avatakse Navigatori privaatses kataloogis ja paneel läheb sinna. Avatud seifid on loetletud `Alt+F1`/`Alt+F2` loendis.

## Lukustamine

`Ketas > Pluginad > Krüpteeritud seifid > Lukusta seif` lukustab seifi, milles paneel on (või küsib, millise, kui mitu on avatud), ja *Lukusta kõik* lukustab need kõik. Iga paneel seifi sees läheb kõigepealt tagasi kataloogi, kus seif asub, et miski seda lahti ei hoiaks; seifi, mis on veel hetkeks hõivatud, proovitakse uuesti.

Kui Navigator suletakse, lukustatakse seifid, mille see avas. Seif, mis jäi lahti seansist, mis ei lõppenud tavapäraselt, korrastatakse järgmisel käivitamisel.

## Seaded

Failis `navigator.ini`, jaotises `[plugin_vaults]`:

| Seade | Mida see teeb |
|---|---|
| `enter_opens_vault` | `Enter` seifi seadistusfailil või köitel avab seifi (alguses sees); väljas avab `Enter` selle nagu iga faili |
| `lock_on_exit` | Lukustab avatud seifid, kui Navigator suletakse (alguses sees) |
