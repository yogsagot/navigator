# Práce jako root

Když je krok na vašem disku odmítnut, protože vám chybí oprávnění, Navigator jej může provést znovu jako root.
Zeptá se na vaše heslo přes `sudo`, nebo nechá zeptat `pkexec`. Heslo se neuchovává, ale přístup root zůstane
otevřený několik minut po posledním kroku a zavře se, když Navigator skončí.

## Otázka Jako root

Když je odmítnuto kopírování, přesun, mazání, přejmenování, vytvoření adresáře nebo odkazu, změna atributů, uložení
v editoru nebo čtení souboru, hlášení nabídne tlačítko *Jako root*: vedle tlačítek *Přeskočit* a *Storno*, když
zbývají další soubory, s nimiž lze pokračovat, jako při kopírování nebo mazání, a jinak jen vedle tlačítka
*Storno*. Zvolte je, zadejte heslo a krok se provede znovu jako root -- a stejně tak každý další krok téže operace,
bez dalšího ptaní.

Vstup do adresáře, který nesmíte číst, položí stejnou otázku. Po odpovědi panel vypíše adresář jako root: jeho cesta
se zobrazí jako `root:///path` a kopírování, mazání, prohlížení, úpravy a vše ostatní tam fungují jako kdekoli
jinde. Příkazy, které by běžely jako vy, a ne jako root, například *Výstup do panelu* a *Zobrazit pevné odkazy*,
jsou tam zašedlé. Přechod nahoru do adresáře, který číst smíte, vrátí panel na disk.

## Přístup root

*Nástroje > Přístup root* se jednou zeptá na heslo a ponechá přístup root otevřený: dokud se nezavře, adresář,
který nesmíte číst, se otevře jako root bez ptaní a [konzole](console.md) spouští shell roota, který sleduje panel.
Dokud je otevřený, zobrazuje se *ROOT* na liště nabídek vedle hodin a na řádku kláves, když je lišta nabídek
skrytá nebo je zobrazena konzole.

*Nástroje > Zavřít přístup root* -- tatáž položka, přejmenovaná, dokud je přístup root otevřený -- nebo kliknutí
na *ROOT* jej zavře: panely, které procházely jako root, se vrátí na disk a konzole se vrátí k vašemu vlastnímu
shellu.

Přístup root se také zavře sám, když se nějakou dobu nepoužívá, a vždy, když Navigator skončí.

## Nastavení

Na stránce [Systém](settings.md#systém) v nastavení:

- *Přístup root* volí, jak se stát rootem: *Automaticky* použije `sudo`, jinak `pkexec`; *sudo* a *pkexec* použijí
  ten daný; *Nenabízet* funkci vypne. S volbou *Nenabízet*, nebo když není nainstalován ani jeden z programů, nic
  *Jako root* nenabízí.
- *Držet root otevřený* je počet minut, po které přístup root zůstane otevřený po posledním kroku. S hodnotou `0`
  se zavře, jakmile každá operace skončí.

Když Navigator už běží jako root, nic se nenabízí: každý krok patří rootovi.
