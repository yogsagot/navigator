# Adresáře HTTP

Zásuvný modul Adresáře HTTP otevírá v panelu výpis adresáře webového serveru: stránky, které Apache, nginx, lighttpd,
Caddy nebo `python -m http.server` vytvoří z adresáře, například zrcadlo distribuce, stažené soubory sestavovacího
serveru nebo sdílenou složku kolegy. Jejich soubory se vypíší stejně jako soubory adresáře. `F3` jeden zobrazí, `F5`
zkopíruje soubory ven do druhého panelu a `Enter` vstoupí do adresáře.

## Otevření

- `Nástroje > Spojení > Adresář HTTP...` nebo *Adresář HTTP...* pod *Spojení* v seznamu `Alt+F1`/`Alt+F2`: napište
  adresu, například `https://mirror.example.org/pub/`.
- Na příkazovém řádku při spuštění: `nav https://mirror.example.org/pub/`.

`Alt+H` (Odpojit) ho zavře, stejně jako každé spojení.

## Co se zobrazuje

Názvy pocházejí z odkazů stránky: každý odkaz na něco v tomto adresáři je položka a odkaz končící na `/` je adresář.
Odkazy jinam, odkazy stránky pro řazení a její nadřazený adresář se vynechávají. Čas a velikost jsou to, co ukazuje
stránka. Mnoho serverů velikost zaokrouhluje (`12K`), takže velikosti v panelu mohou být přibližné; při zobrazení nebo
kopírování se použije přesná velikost ze serveru.

`F3` čte velký soubor po částech, pokud to server dovolí, takže se velký soubor otevře hned. Jinak se soubor nejprve
stáhne celý. Nic nelze zapisovat: kopírování do panelu, mazání, přejmenování a vytváření adresářů jsou zašedlé.

## Hesla

Server, který žádá heslo, potřebuje v adrese přihlašovací jméno: `https://ann@files.example.org/private/`. Navigator
se pak zeptá na heslo a *Uložit do klíčenky* ho uchová v klíčence pracovní plochy. Posílá se jen tomuto serveru
a nepředává se tam, kam server přesměruje.

Pro všechno, co potřebuje heslo, dávejte přednost adresám `https://`: přes `http://` putuje heslo nešifrované.
