# Reversi

Namizna igra za dve strani, temno in svetlo. Igrajte proti računalniku ali proti drugi osebi za isto tipkovnico.
Izberite `≡ > Igre > Reversi`.

## Pravila

Z vsako potezo postavite žeton svoje barve na prazno polje tako, da med njim in drugim vašim žetonom ujame ravno
vrsto (vodoravno, navpično ali diagonalno) žetonov druge strani. Vsak ujeti žeton se obrne v vašo barvo. Prvi so na
potezi temni. Stran, ki nima poteze, preskoči; ko nobena stran ne more narediti poteze, je igre konec in zmaga stran
z več žetoni.

## Igranje

Polja, na katera lahko igrate, so označena z majhno piko.

| Tipka | Kaj naredi |
|---|---|
| Puščice | Premikajo kazalec |
| `Enter`, `Space` | Igra na polje pod kazalcem |
| `Ctrl+Z`, `Alt+Backspace` | Razveljavi: proti računalniku nazaj do vaše zadnje poteze |
| `F2` | Nova igra |
| `F4` | Vaš izid proti računalniku |
| `F5` | Nastavitve igre |
| `Esc` | Zapre okno |

Klik na polje igra nanj. Žetoni vsake strani so prešteti nad ploščo. Pod njo okno pove, kdo je na potezi, na katero
polje je igral računalnik, kdaj stran preskoči in kdo je zmagal. Zadnja poteza računalnika je prikazana v drugi
barvi.

## Rezultati

Igre, ki ste jih proti računalniku dobili, izgubili ali končali neodločeno, se hranijo za vsako moč.

## Nastavitve igre

| Izbira | Kaj naredi |
|---|---|
| Nasprotnik | Računalnik ali druga oseba (za tipkovnico se izmenjujeta) |
| Moč | Lahka (gleda eno potezo naprej in nima vedno prav), Normalna (tri poteze naprej), Težka (razmišlja do sekunde na potezo, tako daleč naprej, kot pride) |
| Igrate z | Temni, ki so prvi na potezi, ali Svetli |

OK začne novo igro. Hranijo se v `navigator.ini` pod `[plugin_reversi]`.
