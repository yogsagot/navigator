# Player

Pluginul player redă muzică în fundal cât timp lucrați: selectați melodii sau directoare întregi într-un panou și
redați-le, iar o fereastră mică arată coada. Folosește [mpv](https://mpv.io), care trebuie să fie instalat (pachetul
`mpv`); fără el comenzile sunt gri și spun acest lucru.

## Redare

`Utilitare > Pluginuri > Coadă de redare` sau meniul de clic dreapta (sub *Pluginuri*) al unui fișier audio ori al
unui director:

| Comandă | Ce face |
|---|---|
| *Redare selecție* | Redă fișierele selectate (sau cel de sub cursor) acum, în locul a ceea ce era în coadă |
| *Adăugare în coadă* | Le adaugă după ce este în coadă; le redă dacă nu se redă nimic |
| *Afișare player* | Deschide fereastra cozii |
| *Oprire* | Oprește redarea și golește coada |

Un director este redat întreg, cu tot ce conține. Listele de redare (`.m3u`, `.pls`, `.cue`) sunt redate așa cum
sunt alcătuite.

## Playerul

Fereastra arată ce se redă, cât a avansat, volumul și coada (`▶` marchează piesa redată). Închiderea ei lasă muzica
să continue; *Afișare player* o deschide din nou. Tastele ei:

| Tastă | Ce face |
|---|---|
| `Space` | Pauză sau redare din nou |
| `Enter` | Redă piesa de sub cursor |
| `Ctrl+Right` / `Ctrl+Left` | Piesa următoare / anterioară |
| `Right` / `Left` | Derulare înainte / înapoi (5 secunde) |
| `Gray +` / `Gray -` | Volum mai tare / mai încet |
| `Ins` | Adaugă selecția panoului în coadă |
| `Del` | Scoate din coadă piesa de sub cursor |

Aceleași se găsesc în meniul *Player* al ferestrei și pot fi reatribuite în `Opțiuni > Configurare > Atribuire taste`.

## Când Navigator se închide

Muzica se oprește. Cu `stop_on_exit` dezactivată, continuă să cânte, iar următorul Navigator preia aceeași coadă.

## Setări

În `navigator.ini`, sub `[plugin_player]`:

| Setare | Ce face |
|---|---|
| `enter_plays` | `Enter` pe un fișier audio îl redă, în locul a ceea ce spune `extensions.ini` (dezactivată la început) |
| `stop_on_exit` | Muzica se oprește când Navigator se închide (activată la început) |
| `mpv_options` | Cu ce este pornit mpv (`--no-video` la început: doar sunet) |
| `seek_seconds` | Cât de departe derulează `Left` și `Right` (5) |
