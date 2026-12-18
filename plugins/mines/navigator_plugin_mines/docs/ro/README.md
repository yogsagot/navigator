# Mine

Jocul câmpului minat: unele căsuțe ale terenului ascund mine. Deschideți fiecare căsuță care nu este mină; o căsuță deschisă arată câte mine o ating. Dacă deschideți o mină, jocul este pierdut. Alegeți `≡ > Jocuri > Mine`.

## Jocul

Prima căsuță nu este niciodată o mină și deschide o zonă de la care să porniți. O căsuță fără mine în jur își deschide și vecinele. Marcați cu un steguleț o căsuță de care sunteți sigur; contorul de deasupra terenului arată minele rămase, minus stegulețele dumneavoastră.

| Mouse | Ce face |
|---|---|
| Butonul stâng | Deschide căsuța. Pe un număr deschis ale cărui stegulețe sunt toate puse, deschide toate celelalte căsuțe din jurul lui |
| Butonul drept | Pune un steguleț pe căsuță; din nou, un semn de întrebare (vezi Configurare); din nou, nimic |
| Butonul din mijloc | Deschide în jurul unui număr deschis, cum face butonul stâng pe el |

| Tastă | Ce face |
|---|---|
| Săgeți, `Home`, `End`, `PgUp`, `PgDn` | Mută cursorul |
| `Space`, `Enter` | Deschide căsuța, sau în jurul unui număr deschis |
| `F`, `Ins` | Steguleț, semn de întrebare, nimic |
| `F2` | Un joc nou |
| `F4` | Recorduri |
| `F5` | Configurare |
| `Esc` | Închide fereastra |

Ceasul pornește la prima căsuță și se oprește cât timp sunteți în altă fereastră.

## Cei mai buni timpi

Pentru fiecare teren se păstrează cei mai buni zece timpi. Un timp destul de bun pentru listă vă cere numele.

## Configurare

| Opțiune | Ce face |
|---|---|
| Teren | Începător (9 × 9, 10 mine), Intermediar (16 × 16, 40 mine), Expert (30 × 16, 99 mine) sau Personalizat |
| Lățime, Înălțime, Mine | Terenul personalizat: între 5 și 30 lățime, între 5 și 16 înălțime, cel puțin o mină și o căsuță liberă |
| Semne de întrebare | Al doilea clic dreapta pe un steguleț face un semn de întrebare; dezactivat, șterge stegulețul |

OK începe un joc nou. Sunt păstrate în `navigator.ini` sub `[plugin_mines]`.
