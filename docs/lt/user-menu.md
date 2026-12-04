# Naudotojo meniu ir failų susiejimai

## Naudotojo meniu

`F2` atveria jūsų pačių komandų meniu. Navigator ieško failo, vadinamo `.navigator-menu.ini`, skydelio kataloge
ir kiekviename aukštesniame kataloge; tai *vietinis* meniu. Kai tokio nėra, naudojamas *globalus* --
`menu.ini` Navigator konfigūracijos kataloge.

![Kartu su Navigator einantis naudotojo meniu: keturios komandos ir penki submeniu](shots/user-menu.svg)

Meniu `F2` perjungia vietinį ir globalų meniu, o `F4` atveria rodomą redaktoriuje.
*Parinktys > Globalaus meniu apibrėžtis* ir *Vietinio meniu apibrėžtis* taip pat juos redaguoja.

### Meniu rašymas

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` yra punktas. Įtrauktos eilutės po juo yra tos pačios punkto papildomos komandos.
- `[Name]` pradeda submeniu, o `[Name/Inner]` -- submeniu jo viduje.
- Eilutė tik su `-` yra skirtukas.
- `~` prieš raidę padaro ją punkto sparčiuoju klavišu. Užrašas, prasidedantis `F1`--`F12` ir tarpu, pasirenkamas
  tuo klavišu.

Šie žymenys reiškia failą po žymekliu aktyviame skydelyje:

| Rašote | Tampa |
|---|---|
| `!` | Vardas be plėtinio |
| `.!` | Plėtinys su tašku |
| `!.!` | Visas vardas |
| `!\` | Katalogas, pabaigoje su `/` |
| `!/` | Katalogas be galutinio `/` |
| `!!` | Simbolis `!` |

Tie patys žymenys su `$` vietoje `!` reiškia failą kitame skydelyje, tad savo `$` rašykite `$$`. `%1` yra failas,
kuriame išvardyti aktyvaus skydelio pažymėti vardai, o `%2` -- kito skydelio.

`%3`--`%9` yra žodžiai, kurių paklausiama, kai punktas vykdomas. Eilutė `<Title` suteikia klausimui
pavadinimą, o `<=text` įrašo atsakymą, nuo kurio pradėti.

Vardai apvalkalui reikiamais atvejais pridengiami, tad jų į kabutes nedėkite. Komandos vykdomos konsolės
apvalkale, tarsi būtumėte jas surinkę patys.

## Failų susiejimai

Dar penki failai konfigūracijos kataloge nurodo, kaip tvarkoma kiekviena failų rūšis. Kiekvienas turi skyrių
kiekvienai failų kaukei.

| Failas | Ką nusprendžia | Redaguojamas iš |
|---|---|---|
| `extensions.ini` | Ką `Enter` vykdo failui | *Parinktys > Redaguoti plėtinių failą* |
| `viewers.ini` | Ką `F3` vykdo vietoje peržiūros | *Parinktys > Peržiūros programos* |
| `editors.ini` | Ką `F4` vykdo vietoje redaktoriaus | *Parinktys > Redaktoriai* |
| `quickrun.ini` | Ką vykdo `Ctrl+Shift+F1`--`Ctrl+Shift+F10` | *Parinktys > Redaguoti Quick run failą* |
| `highlight.ini` | Kaip redaktorius ir peržiūra spalvina failą, ir redaktoriaus parinktys jam | *Parinktys > Redaguoti paryškinimo failą* |

`Alt+F3` visada naudoja Navigator peržiūrą. `Alt+F4` naudoja `editors.ini` programą, kai `F4` naudoja Navigator
redaktorių, ir atvirkščiai; žr. [redaktorių](editor.md#failo-atvėrimas). Kiekvienas failas pirmą kartą
paleidus Navigator užrašomas su pavyzdžiais. `highlight.ini` aprašytas skyriuje [Sintaksės
paryškinimas](editor.md#sintaksės-paryškinimas).
