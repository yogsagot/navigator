# Teklak eta koloreak

## Laster-teklak

*Aukerak > Konfigurazioa > Laster-teklak* aukerak zein tekla zer egiten duen aldatzen du. Teklak ataletan
zerrendatuta daude, bakoitza funtzionatzen duen leku bati dagokiona: edonon, fitxategi-kudeatzailea, editorea,
ikustailea, elkarrizketa-koadroak eta abar.

![Laster-teklak koadroa: atalak ezkerrean, atal bateko komandoak beren teklekin, eta botoiak eskuinean](shots/key-bindings.svg)

Aukeratu komando bat eta sakatu berarentzat nahi duzun tekla.

*Gorde* aukerak multzo osoa fitxategi batean idazten du, eta *Kargatu* aukerak batekin irakurtzen du. Navigatorrek
lau multzorekin dator: lehenetsia, eta WordStar, DOS Navigator 1.51 eta Emacs-en ondokoak.

Loturak konfigurazio-karpetako `keybindings.ini` fitxategian gordetzen dira. Zerrendetan eta testuan kurtsorea
mugitzen duten teklak finkoak dira.

## Koloreak

*Aukerak > Koloreak* aukerak erabiltzen ari den gaiaren koloreak aldatzen ditu.

![Koloreak koadroa: Fitxategi-panela taldea hautatuta, bere elementuak, aurrealdeko eta atzealdeko koloreak, atributuak eta testuaren lagin bat](shots/colors.svg)

- *Taldea* eta *Elem.* aukerek zer koloreztatu hautatzen dute.
- *Aurrealdea* eta *Atzealdea* aukerek hamasei koloreen artean hautatzen dute; haien alboko lerroek edozein kolore
  onartzen dute, izen gisa edo `#rrggbb` gisa.
- Bost laukiek lodia, ilunduta, etzana, azpimarratua eta alderantzikatua ezartzen dituzte. `?` erakusten duen lauki
  batek atributua elementuak heredatzen duen bezala uzten du.

Pantaila aldaketekin batera jarraitzen du. *OK* aukerak aldaketak gai honentzat gordetzen ditu; *Utzi* aukerak
dena lehengoratzen du.

*Gorde paleta* aukerak koloreak zure gai propio gisa gordetzen ditu, `--theme` aukerak eta *Kargatu paleta*
aukerak gero aurkitzen dutena. *Kargatu paleta* aukerak beste gai baten koloreak hartzen ditu.

Beste gai bat erabiltzeko, abiarazi Navigator `--theme NAME` aukerarekin; `--list-themes` aukerak haien izenak ematen
ditu.
