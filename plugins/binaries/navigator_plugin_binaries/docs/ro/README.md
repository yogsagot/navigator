# Binare

Pluginul binaries arată ce este un executabil sau o bibliotecă. `F3` pe un astfel de fișier îl deschide ca arbore, la
fel cum `F3` afișează datele unui fișier JSON: deschideți o ramură cu `Enter` sau `Right`, căutați cu `F7`, copiați o
valoare cu `Ctrl+Shift+C`. `Shift+F3` trece la octeții fișierului, iar `Alt+F3` afișează octeții de la început.

Un fișier este recunoscut după primii lui octeți, nu după nume, așa că se deschide și un program fără extensie:

| Tip | De unde provine |
|---|---|
| ELF | Linux, sistemele BSD și majoritatea celorlalte sisteme Unix: programe, biblioteci `.so`, obiecte `.o`, module de kernel |
| PE | Windows și EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS și iOS, inclusiv fișiere universale care conțin mai multe arhitecturi |

## Ce conține arborele

- **Fișier**: calea, dimensiunea și tipul.
- **Antet**: 32 sau 64 de biți, ordinea octeților, procesorul, tipul (program, bibliotecă, obiect), punctul de
  intrare. Pentru ELF, și interpretorul programului (linkerul dinamic).
- **Antete de program**, **Secțiuni** (ELF, PE), **Comenzi de încărcare** și **Segmente** (Mach-O): unde se află
  fiecare parte în fișier și în memorie.
- **Dinamic** (ELF): bibliotecile de care are nevoie, propriul soname și căile de rulare (run paths).
- **Biblioteci necesare**: fiecare bibliotecă pe care o încarcă și unde ar fi găsită pe acest calculator, sau
  *negăsit*. Pentru ELF, aceasta este ceea ce ar face linkerul dinamic: căile de rulare, `LD_LIBRARY_PATH`,
  `/etc/ld.so.cache` și directoarele implicite, luând doar o bibliotecă pentru același procesor și aceeași
  dimensiune. **Toate bibliotecile încărcate** urmărește și nevoile bibliotecilor înseși, cum face `ldd`, fără să
  ruleze nimic. Pentru un fișier Windows se caută doar în propriul lui director.
- **Simboluri**, **Simboluri dinamice** (ELF, Mach-O), **Importuri** și **Exporturi** (PE): fiecare nume, tipul și
  adresa lui, sau *nedefinit* când îl furnizează altă bibliotecă.
- **Șiruri**: secvențele de text lizibil din fișier, așa cum le găsește `strings`, fiecare sub deplasamentul lui.
- **Probleme**: ce nu a putut fi citit, când fișierul este deteriorat sau trunchiat. Ce a putut fi citit este afișat
  totuși.

Un fișier mare este citit sub o casetă *Citire fișier*, pe care `Esc` o anulează. Doar fișierele de pe disc sunt
citite astfel; pe altă unitate `F3` afișează octeții.

Meniul de clic dreapta al unui panou (sub *Pluginuri*) are *Informații despre binar* pe un fișier executabil sau o
bibliotecă, care deschide arborele chiar și când `F3` este setat să afișeze octeții.

## Setări

`Opțiuni > Setări > Binare`:

| Setare | Ce face |
|---|---|
| *F3 deschide informațiile unui executabil* | Dezactivat, `F3` afișează octeții unui binar ca la orice fișier; meniul de clic dreapta (sub *Pluginuri*) deschide în continuare arborele |
| *Cel mai scurt șir* | Cel mai mic număr de caractere la rând socotit drept șir (inițial 6) |
| *Număr maxim de șiruri* | Cel mai mare număr de șiruri pe care îl conține arborele (inițial 50000); 0 nu listează niciunul și citește mai repede |
