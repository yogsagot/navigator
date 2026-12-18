# SMB (Windows umumy bukjasy)

SMB plagini Windows ýa-da Samba umumy bukjasynyň faýllaryny panelde açýar: olary gözden geçiriň, faýllary görüň we
redaktirläň, `F5` bilen içine we daşyna göçüriň. Oňa `smbprotocol` Python paketi gerek, ol plagin gurnalanda bile
gelýär.

## Umumy bukjany açmak

`Gurallar > Baglanyşyk > SMB (Windows umumy bukjasy)...` (ýa-da `Alt+F1`/`Alt+F2` penjiresinde *Baglanyşyk*
bölüminiň aşagyndaky *SMB*) beýleki protokollaryňky ýaly baglanyşyk dolandyryjysyny açýar (Kömegiň *Baglanyşyklar*
sahypasy). *Umumy bukja/dir* setiriniň birinji ady umumy bukjadyr, ondan soňky bölegi bolsa onuň içindäki bukja:
`public/docs`. Boş galdyrylsa, panel serweriň umumy bukjalaryny sanawlaýar.

Serwer parol isleýän bolsa, parol soralýar we ony iş stolunyň açarlar toplumynda saklap bolýar. *Ulanyjy* bolmasa,
Navigator myhman hökmünde ýa-da eýýäm bar bolan Kerberos biletiňiz bilen birikýär.

Buýruk setirinden: `nav smb://user@server/share/dir`.

## Näme işleýär

Sanawlamak, görmek, redaktirlemek, içine we daşyna göçürmek, bukja döretmek, adyny üýtgetmek we pozmak diskdäki ýaly
işleýär. Windows rugsatlary görkezilmeýär we üýtgedilmeýär.
