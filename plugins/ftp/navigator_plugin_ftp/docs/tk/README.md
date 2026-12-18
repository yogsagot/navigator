# FTP

FTP plagini FTP ýa-da FTPS serweriniň faýllaryny panelde açýar: olary gözden geçiriň, faýllary görüň we
redaktirläň, `F5` bilen içine we daşyna göçüriň. Onuň üçin hiç zat gurnamak gerek däl: FTP Python-yň bir bölegi.

## Serweri açmak

`Gurallar > Baglanyşyk > FTP...` (ýa-da `Alt+F1`/`Alt+F2` penjiresinde *Baglanyşyk* bölüminiň aşagyndaky *FTP*)
beýleki protokollaryňky ýaly baglanyşyk dolandyryjysyny açýar (Kömegiň *Baglanyşyklar* sahypasy), ýöne bir goşmaça
setiri bar:

- *TLS bilen şifrlemek (FTPS)*: bellenen bolsa, sessiýa we maglumatlar TLS arkaly geçýär (`ftps://`); bellenmedik
  bolsa, adaty FTP (`ftp://`). Täze baglanyşyk bellenmedik ýagdaýda başlaýar.

Boş galdyrylan *Ulanyjy* anonim hökmünde girýär. Serwer parol isleýän bolsa, parol soralýar we ony iş stolunyň
açarlar toplumynda saklap bolýar.

Buýruk setirinden: `nav ftp://user@host/dir` ýa-da `nav ftps://host/`.

## Näme işleýär

Sanawlamak, görmek, redaktirlemek, içine we daşyna göçürmek, bukja döretmek, adyny üýtgetmek, pozmak we rugsatlary
üýtgetmek diskdäki ýaly işleýär. Faýllaryny `MLSD` bilen sanawlaýan serwer olaryň takyk wagtlaryny berýär; köne
serweriň `LIST`-i mümkin boldugyça gowy okalýar. Serweriň kesen birikmesi täzeden gurulýar.
