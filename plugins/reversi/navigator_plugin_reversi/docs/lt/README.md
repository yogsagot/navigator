# Reversi

Stalo žaidimas dviem pusėms, tamsiesiems ir šviesiesiems. Žaiskite prieš kompiuterį arba prieš kitą žmogų prie tos
pačios klaviatūros. Pasirinkite `≡ > Žaidimai > Reversi`.

## Taisyklės

Kiekvienu ėjimu jūsų spalvos diskas padedamas į tuščią langelį taip, kad tarp jo ir kito jūsų disko atsidurtų tiesi
(gulsčia, stačia arba įstriža) kitos pusės diskų linija. Kiekvienas taip apsuptas diskas apsiverčia į jūsų spalvą.
Pirmieji eina tamsieji. Pusė, neturinti ėjimo, praleidžia ėjimą; kai nė viena pusė negali eiti, žaidimas baigiasi ir
laimi pusė, turinti daugiau diskų.

## Žaidimas

Langeliai, į kuriuos galite eiti, pažymėti mažu tašku.

| Klavišas | Ką daro |
|---|---|
| Rodyklės | Perkelia žymeklį |
| `Enter`, `Space` | Eina į žymeklio langelį |
| `Ctrl+Z`, `Alt+Backspace` | Anuliuoti: žaidžiant prieš kompiuterį – iki jūsų paskutinio ėjimo |
| `F2` | Naujas žaidimas |
| `F4` | Jūsų rezultatai prieš kompiuterį |
| `F5` | Nustatymai |
| `Esc` | Uždaro langą |

Spustelėjus langelį, einama į jį. Kiekvienos pusės diskai suskaičiuojami virš lentos. Po ja langas rodo, kieno
ėjimas, į kurį langelį ėjo kompiuteris, kada pusė praleidžia ėjimą ir kas laimėjo. Paskutinis kompiuterio ėjimas
rodomas kitos spalvos fone.

## Rezultatai

Prieš kompiuterį laimėti, pralaimėti ir lygiosiomis baigti žaidimai saugomi kiekvienam stiprumui atskirai.

## Nustatymai

| Pasirinkimas | Ką daro |
|---|---|
| Priešininkas | Kompiuteris arba kitas žmogus (prie klaviatūros einate paeiliui) |
| Stiprumas | Lengvas (žiūri vienu ėjimu į priekį ir ne visada teisingai), Įprastas (trimis ėjimais į priekį), Stiprus (galvoja iki sekundės per ėjimą, į priekį tiek, kiek suspėja) |
| Jūs žaidžiate | Tamsieji, kurie eina pirmi, arba Šviesieji |

OK pradeda naują žaidimą. Jie saugomi `navigator.ini` skyriuje `[plugin_reversi]`.
