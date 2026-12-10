# Pornirea Navigator

Comanda este `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` și `RIGHT` sunt directoarele pe care se deschid cele două panouri. Cu unul singur, ambele panouri se deschid
acolo; fără niciunul, ambele se deschid în directorul curent. Oricare dintre ele poate fi adresa unui loc din afara
discului, de exemplu `sftp://user@host/dir` sau `trash:///`, ori una adăugată de un [plugin](plugins.md), cum ar fi `ftp://host/`;
vedeți [Locuri din afara discului](drives.md).

O opțiune dată în linia de comandă este valabilă doar pentru acea sesiune. Ea are prioritate față de
[setări](settings.md) și nu este scrisă niciodată înapoi în ele.

## Fișiere și locuri

| Opțiune | Ce face |
|---|---|
| `-e FILE`, `--edit FILE` | Deschide fișierul în [editor](editor.md) la pornire. Dați-o de mai multe ori pentru mai multe fișiere. Un nume care nu există încă este creat la salvare |
| `--config PATH` | Citește și salvează setările în alt fișier decât `~/.config/navigator/navigator.ini` |
| `--database PATH` | Păstrează istoricele și marcajele în alt fișier decât `~/.local/state/navigator/navigator.db` |
| `--version` | Afișează versiunea și ce copie a Navigator este instalată, apoi iese |

Fișierele de lângă `navigator.ini` -- [meniul utilizatorului și asocierile de fișiere](user-menu.md), atribuirile
de taste, paletele -- nu se mută cu `--config`: rămân în `~/.config/navigator`.

## Culori și caractere

| Opțiune | Ce face |
|---|---|
| `--theme NAME` | Folosește altă schemă de culori |
| `--list-themes` | Afișează numele schemelor de culori, apoi iese |
| `--palette dos` | Afișează fiecare culoare așa cum o afișa placa VGA a lui DOS Navigator, oricare ar fi schema de culori proprie a terminalului |
| `--palette terminal` | Lasă cele șaisprezece culori în seama schemei de culori proprii a terminalului |
| `--reprogram-palette` | Setează cele șaisprezece culori ale terminalului la cele din DOS cât timp rulează Navigator, pentru un terminal căruia nu i se pot da culori în alt fel |
| `--colors DEPTH` | Câte culori afișează terminalul: `mono`, `8`, `16`, `256` sau `truecolor`. `auto` se ghidează după `$COLORTERM` și `$TERM` |
| `--glyphs SET` | Ce caractere desenează fontul terminalului: `ascii` desenează ramele cu `+` și `-`, `unicode` desenează chenare, `nerd` adaugă o pictogramă lângă fiecare nume de fișier pentru un Nerd Font. `auto` ghicește |
| `--marks LOOK` | Cum arată casetele de bifare și butoanele radio: `dos` înseamnă `[X]` și `(•)`, `brackets` înseamnă `[✓]` și `(●)`, `boxes` nu are paranteze |
| `--charset NAME` | Setul de caractere al unui terminal care nu este UTF-8, de exemplu `koi8-r`, `cp866` sau `iso8859-2`. Fără ea se folosește cel al localizării |
| `--graphics HOW` | Cum desenează vizualizatorul o imagine: `kitty`, `sixel` sau `none` pentru a-i afișa octeții. Fără ea terminalul este interogat |
| `--no-dim-modal` | Lasă ce se află în spatele unei casete de dialog în culori depline, nu estompat; `--dim-modal` reactivează estomparea |

[Taste și culori](customizing.md#culori) spune mai multe despre teme.

## Limbă și direcție

| Opțiune | Ce face |
|---|---|
| `--language CODE` | Limba titlurilor și a mesajelor, de exemplu `lv`, `ru`, `ja` sau `en`. Fără ea se folosește *Limbă* din setări, altfel `$LANG` |
| `--direction auto` | Oglindește ecranul când limba se scrie de la dreapta la stânga, cum sunt ebraica sau araba. Fără opțiune se folosește *Direcție text* din setări, care pornește cu această valoare |
| `--direction rtl` | Oglindește ecranul oricare ar fi limba, astfel încât să se citească de la dreapta la stânga |
| `--direction ltr` | Nu oglindește niciodată ecranul |
| `--bidi app` | Navigator așază singur textul de la dreapta la stânga înainte de a-l trimite. Fără opțiune terminalul este recunoscut și se alege modul potrivit |
| `--bidi words` | Fiecare cuvânt de la dreapta la stânga este trimis inversat, pentru un terminal precum kitty, care îl întoarce din nou |

Aceleași alegeri se află pe pagina [Interfață](settings.md#interfață) a setărilor.

## Când ceva nu merge

| Opțiune | Ce face |
|---|---|
| `--on-error dialog` | O eroare neașteptată afișează o casetă cu detaliile ei și puteți continua |
| `--on-error crash` | O eroare neașteptată închide Navigator și îi afișează detaliile |

În ambele cazuri eroarea este adăugată în `errors.log`, lângă baza de date: în `~/.local/state/navigator` sau în
directorul numit de `--database`. Pagina [Sistem](settings.md#sistem) a setărilor are aceeași alegere.

## În interiorul Navigator

Tastarea `nav` în linia de comandă proprie a Navigator nu pornește o a doua copie: spune că Navigator rulează
deja și că `Ctrl+O` revine la el.
