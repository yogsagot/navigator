# Argazkiak

photos osagarriak irudi baten EXIFak dioena erakusten du paneletan, irudiak noiz atera ziren arabera berrizendatzen ditu, eta irudi asko batera eraldatzen ditu. Pillow behar du, Pythonen irudi-liburutegia (`pip install Pillow`); hura gabe komandoak grisez agertzen dira eta hala esaten dute.

## Paneletan

*Zutabeen ezarpenak* koadroak (`Alt+K`) hiru zutabe ditu ikuspegi xehaturako, hasieran desaktibatuta:

| Zutabea | Zer erakusten duen |
|---|---|
| *Atera zen* | Irudia noiz atera zen, kamerak erregistratu bezala |
| *Kamera* | Kameraren marka eta modeloa |
| *Pixelak* | Haren zabalera eta altuera, ikusten den moduan (kamerak biratuta erregistratu zuen irudi bat biratuta erakusten da) |

`Alt+B` teklak (ordena) *ateratze-dataren arabera* du: irudiak zaharrenetik hasita, eta gero noiz atera ziren esaten ez duten fitxategiak.

Irudiak zutabe horietako bat erakusten den bitartean edo panela ateratze-dataren arabera ordenatuta dagoen bitartean bakarrik irakurtzen dira; beraz, osagarriak ez du ezer kostatzen horiek erabiltzen ez dituzun karpeta batean. JPEG, TIFF, PNG, WebP eta (Pillowen haietarako pluginekin) HEIC eta AVIF irudiak irakurtzen dira.

## Ateratze-dataren arabera berrizendatzea

Hautatu irudiak eta aukeratu `Tresnak > Osagarriak > Argazkiak (EXIF) > Berrizendatu ateratze-dataren arabera...`, edo sarrera bera irudi baten eskuineko klikeko menuan (*Osagarriak* azpian). Berrizendatze anitzeko koadroa (`Alt+A`) irekitzen du, irudi bakoitzaren ateratze-data haren ordu gisa eta `[Y]-[M]-[D]_[h][m][s]` izen-maskara dituela; beraz, `IMG_4021.jpg` `2026-07-14_183302.jpg` bihurtzen da. Koadroak egiten duen guztia hor dago: aldatu maskara (`[Y][M][D]_[C:3]`, `[N]_[Y]`...), ikusi izen berri bakoitza ezer berrizendatu aurretik, eta desegin berrizendatzea `Ctrl+Z` teklarekin. Noiz atera zen esaten ez duen irudi batek bere fitxategiaren ordua erabiltzen du.

Hemen hasitako maskara ez da koadroaren maskara propio gisa gordetzen: hurrengo `Alt+A` teklak han azken aldiz erabili zenuenetik abiatzen da.

## Irudiak eraldatzea

Hautatu irudiak eta aukeratu `Tresnak > Osagarriak > Argazkiak (EXIF) > Eraldatu irudiak...`:

| Aukera | Zer egiten duen |
|---|---|
| *Zuzendu* | Irudi bakoitza biratzen du kamerak eutsi zela erregistratu zuen moduaren arabera, leku guztietan zuzen ikus dadin |
| *Txikitu* | Alderik luzeena emandako pixel kopurua baino handiagoa duen irudia txikitzen du; txikiagoa dena dagoen bezala uzten da |
| *Kendu metadatuak* | EXIFa (kamera, ezarpenak, atera zen lekua) eta kolore-profila kanpoan uzten ditu. Egin hori irudiak partekatu aurretik |
| *Mantendu fitxategien orduak* | Fitxategi berriek jatorrizkoen aldatze-orduak gordetzen dituzte |
| *Fitxategi-formatua* | JPEG, PNG, WebP edo TIFF gisa gordetzen du, edo bakoitza bere formatuan |
| *Kalitatea* | JPEG eta WebPrako: 95 nekez bereizten da jatorrizkotik, baxuagoak fitxategi txikiagoa ematen du |
| *Idatzi* | Jatorrizkoen gainean, edo izenari atzizkia gehituta duten fitxategi berri gisa (`photo_edited.jpg`) |

JPEG bat berriro gordetzean kalitate pixka bat galtzen da aldi bakoitzean, aukeratutakoa edozein dela ere. Beste formatu batera bihurtzeak fitxategi berri bat idazten du (`photo.png`) eta jatorrizkoa uzten du. Irudi bakoitza osorik idazten da edo ez da batere idazten: huts egiten duena amaieran zerrendatzen da, eta besteak egiten dira.
