# FTP

Programu-jalizi ya FTP hufungua faili za seva ya FTP au FTPS kwenye paneli: zivinjari, zionyeshe na uzihariri, na
uzinakili kuingia na kutoka kwa `F5`. Haihitaji kitu chochote kusakinishwa: FTP ni sehemu ya Python.

## Kufungua seva

`Vifaa > Kiungo > FTP...` (au *FTP* chini ya *Kiungo* katika orodha ya `Alt+F1`/`Alt+F2`) hufungua kidhibiti cha
viungo kama cha itifaki nyingine (ukurasa wa *Miunganisho* wa Usaidizi), chenye mstari mmoja zaidi:

- *Simba fiche kwa TLS (FTPS)*: kikiwa kimewekwa alama, kipindi na data hupita kupitia TLS (`ftps://`); kisipowekwa
  alama, FTP ya kawaida (`ftp://`). Kiungo kipya huanza bila alama.

*Mtumiaji* akiachwa wazi, huingia kama mtumiaji asiyejulikana (anonymous). Nenosiri huulizwa seva inapolihitaji, na
linaweza kuhifadhiwa kwenye keyring ya eneo-kazi.

Kutoka kwenye mstari wa amri: `nav ftp://user@host/dir`, au `nav ftps://host/`.

## Kinachofanya kazi

Kuorodhesha, kuonyesha, kuhariri, kunakili kuingia na kutoka, kuunda folda, kubadilisha majina, kufuta na kubadilisha
ruhusa hufanya kazi kama kwenye diski. Seva inayoorodhesha faili zake kwa `MLSD` hutoa nyakati zake kamili; `LIST` ya
seva ya zamani husomwa kadiri inavyowezekana. Muunganisho ambao seva inaukata huundwa tena.
