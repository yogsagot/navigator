# Luajtësi

Shtojca player luan muzikë në sfond ndërsa punoni: përzgjidhni këngë ose dosje të tëra në një panel dhe luajini, dhe
një dritare e vogël shfaq radhën. Përdor [mpv](https://mpv.io), i cili duhet të jetë i instaluar (paketa `mpv`); pa
të komandat janë gri dhe e thonë arsyen.

## Luajtja

`Mjetet > Shtojcat > Luaj radhën`, ose menyja e klikimit të djathtë (nën *Shtojcat*) e një skedari zanor ose e një
dosjeje:

| Komanda | Çfarë bën |
|---|---|
| *Luaj të përzgjedhurat* | Luan menjëherë skedarët e përzgjedhur (ose atë nën kursor), në vend të asaj që ishte në radhë |
| *Shto në radhë* | I shton pas asaj që është në radhë; i luan nëse nuk po luhet asgjë |
| *Shfaq luajtësin* | Hap dritaren e radhës |
| *Ndalo* | Ndalon luajtjen dhe zbraz radhën |

Një dosje luhet e tëra, me gjithçka që ka brenda. Listat e luajtjes (`.m3u`, `.pls`, `.cue`) luhen ashtu siç janë.

## Dritarja Luajtësi

Dritarja shfaq çfarë po luhet, sa ka ecur, volumin dhe radhën (`▶` shënon pjesën që po luhet). Kur e mbyllni, muzika
vazhdon; *Shfaq luajtësin* e hap përsëri. Tastet e saj:

| Tasti | Çfarë bën |
|---|---|
| `Space` | Pushim, ose luaj përsëri |
| `Enter` | Luan pjesën nën kursor |
| `Ctrl+Right` / `Ctrl+Left` | Pjesa tjetër / e mëparshme |
| `Right` / `Left` | Kalim përpara / prapa (5 sekonda) |
| `Gray +` / `Gray -` | Volumi lart / poshtë |
| `Ins` | Shton përzgjedhjen e panelit në radhë |
| `Del` | Heq nga radha pjesën nën kursor |

Të njëjtat janë në menynë *Luajtësi* të dritares dhe mund të ricaktohen te `Opsione > Konfigurimi > Tastet e shkurtra`.

## Kur Navigator mbyllet

Muzika ndalon. Me `stop_on_exit` të fikur ajo vazhdon, dhe Navigator i radhës e merr po atë radhë.

## Cilësimet

Në `navigator.ini`, nën `[plugin_player]`:

| Cilësimi | Çfarë bën |
|---|---|
| `enter_plays` | `Enter` mbi një skedar zanor e luan atë, në vend të asaj që thotë `extensions.ini` (i fikur në fillim) |
| `stop_on_exit` | Muzika ndalon kur Navigator mbyllet (i ndezur në fillim) |
| `mpv_options` | Me çfarë niset mpv (`--no-video` në fillim: vetëm zë) |
| `seek_seconds` | Sa larg kalojnë `Left` dhe `Right` (5) |
