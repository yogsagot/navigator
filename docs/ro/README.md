# Ajutor Navigator

Navigator este o recreare a managerului de fișiere cu două panouri DOS Navigator pentru terminalele moderne.
Aceste pagini sunt manualul lui: aceleași fișiere sunt cele pe care le afișează `F1` în Navigator.

## Primii pași

Ecranul are sus o bară de meniu, două [panouri](panels.md) de fișiere, sub ele o [linie de comandă](console.md),
iar pe ultimul rând o bară de taste care arată ce fac tastele funcționale. Într-un terminal care raportează acest
lucru, ținerea apăsată a tastei `Alt`, `Ctrl` sau `Shift` arată ce fac tastele împreună cu ea.

| Tastă | Ce face |
|---|---|
| `Tab` | Trece de la un panou la celălalt |
| `Enter` | Intră într-un director sau deschide un fișier |
| `F3`, `F4` | [Vizualizează](viewer.md) sau [editează](editor.md) fișierul |
| `F5`, `F6` | [Copiere, sau redenumire și mutare](file-operations.md#copiere-și-mutare) |
| `F7` | Creează un director |
| `F8` | Șterge |
| `F10` | Deschide meniul |
| `Ctrl+O` | Afișează [consola](console.md) din spatele ferestrelor |
| `Alt+X` | Ieșire |
| `F1` | Ajutor pentru ceea ce faceți; consultați [Ajutor despre ajutor](help.md) |

Fiecare comandă se află în meniuri, cu tasta ei alături. `Alt+Shift+P` găsește o comandă după o parte tastată din
numele ei.

![Meniul Fișier deschis sub bara de meniu, fiecare comandă cu tasta ei](shots/file-menu.svg)

## Cuprins

Fișiere și directoare:

- [Panouri](panels.md): deplasarea, modurile de afișare, sortarea, marcarea, panoul de informații, coloanele,
  filtrul, căutarea fișierelor și a duplicatelor, fișierele listă
- [Operații cu fișiere](file-operations.md): copiere și mutare, redenumire, ștergere, anulare, atribute, legături,
  divizare și combinare, UU, sume de control, conversia textului, deschiderea cu altă aplicație,
  tipărire
- [Arhive](archives.md): formatele, deschiderea, testarea, crearea unei arhive și extragerea din ea
- [Comparare](compare.md): directoare, fereastra Sincronizare, două fișiere
- [Arbori de directoare](trees.md): arborele de lângă un panou, schimbarea directorului, fereastra arborelui
- [Alte locuri decât discul](drives.md): arhive, servere, containere, volume, imagini de disc, Coșul
- [Lucrul ca root](as-root.md): a face ceea ce nu aveți permisiunea să faceți, și accesul root
- [Conexiuni](connections.md): managerul de legături, parole, chei de gazdă, redirecționări de port, legături
  salvate
- [Marcaje](bookmarks.md): lista și tastele ei

Vizualizarea și modificarea fișierelor:

- [Vizualizatorul](viewer.md): tastele lui, deschiderea unui fișier, pagini, PDF-uri și imagini, căutarea,
  filtrarea rândurilor, arborele de date, tabelele
- [Editorul](editor.md): tastele lui, deschiderea unui fișier, blocuri, căutare și înlocuire, salt la un rând,
  margini, evidențierea sintaxei
- [Macrouri](macros.md): taste înregistrate și macrourile editorului

Lucrul cu Navigator:

- [Linia de comandă și consola](console.md): rularea comenzilor, ferestrele de comenzi, istoricele
- [Pornirea Navigator](command-line.md): opțiunile comenzii `nav`
- [Ferestre](windows.md): trecerea de la o fereastră la alta, două vederi ale aceluiași text, operații în fundal,
  salvarea desktopului, lista ferestrelor, paleta de comenzi
- [Casete de dialog](dialogs.md): tastele lor și alegerea unui fișier
- [Copiere și lipire](clipboard.md): tastele, instrumentele clipboardului și ce face fiecare terminal cu ele
- [Setări](settings.md): fiecare pagină din Opțiuni > Setări
- [Taste și culori](customizing.md): atribuirile de taste, culorile unei teme
- [Meniul utilizatorului și asocierile de fișiere](user-menu.md)
- [Pluginuri](plugins.md): activarea, dezactivarea, instalarea și eliminarea lor, catalogul, `nav plugin`

Instrumente:

- [Calculatorul](calculator.md): cele patru fețe ale lui, expresii și taste
- [Utilitare](utilities.md): mediul, informațiile de sistem,
  calendarul, tabelul de caractere, SmartPad, meniul de sistem
- [Jocul](game.md): tastele lui, Top Ten, configurarea lui

- [Ajutor despre ajutor](help.md): ajutor acolo unde vă aflați și tastele acestei ferestre
