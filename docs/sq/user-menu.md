# Menyja e përdoruesit dhe lidhjet e skedarëve

## Menyja e përdoruesit

`F2` hap një meny me komandat tuaja. Navigator-i kërkon një skedar me emrin `.navigator-menu.ini` në dosjen e
panelit dhe në çdo dosje mbi të; ky është menyja *lokale*. Kur nuk ka asnjë, përdor atë *globale*,
`menu.ini` në dosjen e konfigurimit të Navigator-it.

![Menyja e përdoruesit me të cilën vjen Navigator-i: katër komanda dhe pesë nënmenyra](shots/user-menu.svg)

Në meny, `F2` kalon mes menysë lokale dhe asaj globale, dhe `F4` hap në redaktues atë që shfaqet.
*Opsione > Përcaktimi i menysë globale* dhe *Përcaktimi i menysë lokale* i redaktojnë edhe ato.

### Shkrimi i një menyje

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` është një zë. Rreshtat e zhvendosur poshtë tij janë komanda të tjera për të njëjtin zë.
- `[Name]` fillon një nënmenu, dhe `[Name/Inner]` një brenda saj.
- Një rresht me vetëm `-` është ndarës.
- `~` para një shkronje e bën atë tastin e shpejtë të zërit. Një titull që fillon me `F1` deri në `F12` dhe një hapësirë
  zgjidhet me atë tast.

Këto qëndrojnë për skedarin nën kursor në panelin aktiv:

| Ju shkruani | Bëhet |
|---|---|
| `!` | Emri pa prapashtesën e tij |
| `.!` | Prapashtesa, me pikën e saj |
| `!.!` | I gjithë emri |
| `!\` | Dosja, që mbaron me `/` |
| `!/` | Dosja, pa `/` përfundimtare |
| `!!` | Një `!` |

Të njëjtat me `$` në vend të `!` qëndrojnë për skedarin në panelin tjetër, prandaj shkruani `$$` për një `$` tuajin. `%1` është një skedar që liston emrat
e shënuar të panelit aktiv, dhe `%2` ato të panelit tjetër.

`%3` deri në `%9` janë fjalë që pyeteni kur zëri ekzekutohet. Një rresht `<Title` i jep pyetjes një titull, dhe
`<=text` plotëson një përgjigje për të nisur prej saj.

Emrat citohen për guaskën aty ku duhet, prandaj mos vendosni thonjëza rreth tyre. Komandat ekzekutohen në
guaskën e konsolës, sikur t'i kishit shkruar vetë.

## Lidhjet e skedarëve

Pesë skedarë të tjerë në dosjen e konfigurimit tregojnë si trajtohet çdo lloj skedari. Secili ka një seksion për çdo
maskë skedari.

| Skedari | Çfarë vendos | Redaktohet nga |
|---|---|---|
| `extensions.ini` | Çfarë ekzekuton `Enter` për një skedar | *Opsione > Redakto skedarin e prapashtesave* |
| `viewers.ini` | Çfarë ekzekuton `F3` në vend të shikuesit | *Opsione > Shikuesit* |
| `editors.ini` | Çfarë ekzekuton `F4` në vend të redaktuesit | *Opsione > Redaktuesit* |
| `quickrun.ini` | Çfarë ekzekutojnë `Ctrl+Shift+F1` deri në `Ctrl+Shift+F10` | *Opsione > Redakto skedarin e ekzekutimit të shpejtë* |
| `highlight.ini` | Si e ngjyros një skedar redaktuesi dhe shikuesi, dhe opsionet e redaktuesit për të | *Opsione > Redakto skedarin e theksimit* |

`Alt+F3` përdor gjithmonë shikuesin e vetë Navigator-it. `Alt+F4` përdor programin e `editors.ini` ndërsa `F4` përdor redaktuesin e
Navigator-it, dhe anasjelltas; shih [redaktuesin](editor.md#hapja-e-një-skedari). Çdo skedar shkruhet me shembuj
herën e parë që nis Navigator-i. `highlight.ini` përshkruhet te [Theksimi i
sintaksës](editor.md#ngjyrosja-e-sintaksës).
