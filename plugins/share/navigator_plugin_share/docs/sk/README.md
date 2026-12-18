# Zdieľanie cez web

Zásuvný modul na zdieľanie cez web posiela súbory do telefónu, tabletu alebo iného počítača v tej istej sieti, bez
káblov, cloudu či aplikácií: Navigator ponúkne súbory na dočasnej webovej stránke a druhé zariadenie ju otvorí
naskenovaním QR kódu.

## Zdieľanie

Vyberte súbory (a adresáre) a zvoľte `Nástroje > Zásuvné moduly > Zdieľanie cez web...` alebo *Zdieľať v sieti...*
v kontextovej ponuke (pod *Zásuvné moduly*). Otvorí sa okno, v ktorom je:

- QR kód: naskenujte ho fotoaparátom telefónu a stránka sa otvorí;
- adresa na zadanie do prehliadača iného počítača (*Kopírovať adresu* ju vloží do schránky);
- koľkokrát sa niečo stiahlo, v titulku a vedľa adresy.

Stránka uvádza, čo sa zdieľa: každý súbor na stiahnutie, každý adresár ako zip jeho obsahu a, ak je položiek viac,
všetko ako jeden zip. Zdieľanie ukončíte zatvorením okna alebo stlačením *Ukončiť*; skončí aj vtedy, keď sa Navigator
ukončí. Kým zdieľa, môžete v Navigatore pokračovať v práci.

## Čo je dobré vedieť o bezpečnosti

- Adresa obsahuje náhodný kód. Zariadenie bez neho – alebo s nesprávnym – dostane *not found* a nikdy sa neponúkne nič
  iné: iba to, čo ste vybrali, nikdy iné súbory počítača. Odkaz vnútri zdieľaného adresára, ktorý vedie mimo neho, sa
  do jeho zipu nezaradí.
- Zdieľanie je iba v miestnej sieti a trvá, len kým je jeho okno otvorené.
- Stránka je obyčajné HTTP, nie HTTPS: ktokoľvek v tej istej sieti, kto vidí adresu, by si mohol súbory stiahnuť.
  Používajte ho v sieti, ktorej dôverujete (doma, nie na Wi-Fi v kaviarni).
- Firewall na tomto počítači môže iným zariadeniam zabrániť v prístupe: povoľte port uvedený v adrese, alebo nastavte
  pevný port (nižšie) a povoľte ten.

## Prijímanie súborov

Keď je `allow_upload` zapnuté, stránka má aj *Send files here* („Pošlite súbory sem“): súbory poslané z telefónu
pristanú v adresári panelu pod vlastnými názvami (očíslované, ak je názov obsadený), každý nanajvýš taký veľký, ako
dovoľuje limit. Na začiatku vypnuté.

## Nastavenia

V `navigator.ini` pod `[plugin_share]`:

| Nastavenie | Čo robí |
|---|---|
| `allow_upload` | Stránka prijíma súbory, ktoré sa na ňu pošlú (na začiatku vypnuté) |
| `max_upload_mib` | Najväčší súbor, ktorý sa dá poslať, v MiB (2048) |
| `address` | Adresa, na ktorej sa zdieľa; prázdne znamená adresu tohto počítača v miestnej sieti |
| `port` | Port; 0 (na začiatku) znamená ľubovoľný voľný |

QR kód potrebuje balík Python `segno`; bez neho okno ukazuje iba adresu.
