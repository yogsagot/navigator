# Balíčky

Zásuvný modul packages vám řekne, ze kterého nainstalovaného balíčku soubor pochází, a nechá vás procházet, co který
balíček nainstaloval. Čte vlastní databázi balíčků systému: databázi dpkg na Debianu a Ubuntu, pacmanu na Archu a rpm
na Fedoře a openSUSE.

## Sloupec Balíček

Okno *Nastavení sloupců* (`Alt+K`) nabízí pro podrobné zobrazení sloupec *Balíček*, zpočátku vypnutý: balíček, který
daný soubor nainstaloval. Soubory, které nenainstaloval žádný balíček, a adresáře, které sdílí více balíčků, neukazují
nic. `Alt+B` (pořadí řazení) nabízí *podle balíčku*.

Když se sloupec zobrazí poprvé, databáze balíčků se načte na pozadí, což na systému s mnoha balíčky trvá několik
sekund; sloupec se zaplní, jakmile je hotovo. Znovu se načte až poté, co se balíčky nainstalují nebo odeberou.

## Balíček tohoto souboru

*Balíček tohoto souboru* v místní nabídce souboru (pravé tlačítko myši, pod *Zásuvné moduly*) řekne, který balíček ho
nainstaloval, i s jeho verzí, a nabídne vypsat všechny soubory toho balíčku jako výpis hledání, abyste si je mohli
prohlédnout nebo zkopírovat; `..` vrací do adresáře.

Na systému, kde je `/bin` odkazem na `/usr/bin`, se soubor najde, ať jeho balíček uvedl kteroukoli z obou cest.

## Nainstalované balíčky

`Nástroje > Spojení > Nainstalované balíčky...` nebo adresa `pkg:///` otevře panel se všemi nainstalovanými balíčky a
jejich nainstalovanou velikostí. Uvnitř balíčku jsou soubory, které nainstaloval, v jejich adresářích, tak jak jsou teď
na disku: `F3` jeden zobrazí a `F5` ho zkopíruje ven. Nic se tam nedá změnit.

V tom panelu *Přejít na soubor na disku* v místní nabídce (pod *Zásuvné moduly*) přenese panel k souboru tam, kde
skutečně je.
