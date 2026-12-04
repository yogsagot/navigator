# Iné miesta než disk

Panel môže zobrazovať viac než adresáre vášho disku. Nech je kdekoľvek, súbory sa prezerajú, upravujú, kopírujú a
odstraňujú rovnako.

## Archívy

`Enter` na archíve, napríklad súbore zip alebo tar, vstúpi dovnútra, akoby to bol adresár. Súbory z neho alebo do
neho skopírujete klávesom `F5`. Vytváranie a rozbaľovanie opisujú [Archívy](archives.md).

## Servery, kontajnery a zariadenia

*Nástroje > Pripojenie* otvorí panel na inom počítači alebo službe. Každá položka uchováva zoznam pripojení,
ktoré ste vytvorili, aby sa dalo pripojiť znova; jej okno opisuje časť [Pripojenia](connections.md).

| Položka | Čo sprístupní |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | Server cez SSH |
| *FTP* | Server FTP alebo FTPS |
| *SMB* | Zdieľanie Windows |
| *S3* | Bucket v S3 alebo kompatibilnej službe |
| *Kontajner Docker*, *Kontajner Podman* | Súbory vnútri bežiaceho kontajnera |
| *Zariadenie Android* | Telefón alebo tablet cez `adb` |
| *Vzdialené úložisko rclone* | Ľubovoľné úložisko nastavené v `rclone`, napríklad Google Drive alebo Dropbox |
| *Pripojenie GVfs/KIO* | Čokoľvek, čo dokáže sprístupniť pracovné prostredie, napríklad telefón cez MTP alebo server WebDAV |

Položka je zašednutá, keď program, ktorý potrebuje, nie je nainštalovaný; jeho názov uvádza bublinová nápoveda.

Adresu môžete napísať aj tam, kde sa žiada adresár, napríklad `sftp://user@host/dir` alebo
`smb://host/share`.

*Nástroje > Vzdialený shell* otvorí shell na serveri, v kontajneri alebo na zariadení. *Nástroje > Odpojiť*,
`Alt+H`, pripojenie zatvorí; panel, ktorý ho zobrazoval, sa vráti na disk.

## Zväzky

*Disk > Zväzky* vypíše disky a vymeniteľné médiá a pripája, odpája a vysúva ich.

![Okno Zväzky: tri zväzky s typom, zaplnením, voľným miestom a veľkosťou](shots/volumes.svg)

### Obrazy diskov

`Enter` na obraze disku, súbore `.iso` alebo `.img`, alebo *Disk > Pripojiť obraz* s kurzorom na ňom, ho pripojí
iba na čítanie a otvorí v paneli. *Disk > Odpojiť obraz*, v obraze alebo na ňom, ho znova odpojí a panely, ktoré
v ňom boli, vráti na súbor obrazu. Vyžaduje to udisks2, ktorý beží na väčšine pracovných prostredí; voľba *ENTER
pripojí obrazy diskov* na stránke [Panely súborov](settings.md#panely-súborov) v nastaveniach túto úlohu klávesu
`Enter` vypne.

## Kôš

![Kôš v paneli: adresár a štyri súbory, ktoré boli odstránené, a odkiaľ pochádza súbor pod kurzorom a kedy bol odstránený](shots/trash.svg)

`F8` presunie súbory na disku do koša namiesto ich odstránenia, keď je na stránke
[Panely súborov](settings.md#panely-súborov) v nastaveniach začiarknuté *F8 presúva do koša*. Okno
[Odstránenie](file-operations.md#zmazanie) má potom začiarknuté *Presunúť do koša*; zrušením začiarknutia súbory
odstránite natrvalo. [Späť](file-operations.md#vrátenie), `Ctrl+Z`, vráti posledný presun do koša.

*Disk > Kôš*, alebo dvojité kliknutie na kôš, zobrazí súbory v koši v aktívnom paneli. Riadok pod panelom hovorí,
odkiaľ súbor pod kurzorom pochádza a kedy bol odstránený.

- *Súbor > Obnoviť z koša* vráti vybrané súbory tam, odkiaľ pochádzajú.
- `F8` tam ich odstráni natrvalo.
- `F5` ich skopíruje von, ako z ktoréhokoľvek adresára.

*Disk > Vyprázdniť kôš* po opýtaní natrvalo odstráni všetko v koši.

## Záložky

`Alt+F1` a `Alt+F2` otvoria zoznam záložiek adresárov pre ľavý a pravý panel a `Alt+C` pre aktívny.
Klávesy zoznamu opisuje časť [Záložky](bookmarks.md).
