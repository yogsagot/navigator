# Poçta

Poçta plagini poçta faýllaryny Navigator-yň zip-i açyşy ýaly açýar: `.eml` (bir hat) ýa-da `.mbox` (köp hatly poçta
gutusy) faýlynyň üstünde `Enter` onuň içine girýär. Içindäkini `F3` bilen görüň, goşundylary bolsa `F5` bilen beýleki
panele göçüriň. Içindäki hiç zady üýtgedip bolmaýar.

## Içinde näme bar

`.mbox` her hat üçin bir bukjany saklaýar, olar faýldaky tertibi boýunça belgilenýär, senesi we temasy bilen:
`12 2026-12-01 Invoice for November`. `.eml` şol faýllaryň özüni gönüden-göni saklaýar.

| Faýl | Ol näme |
|---|---|
| `message.txt` | Kimden we kime, senesi we temasy, soňra hatyň teksti |
| `message.html` | Hatyň HTML görnüşi, eger bar bolsa (`F3` ony ýerleşdirilen görnüşde görkezýär) |
| `message.eml` | Hat faýlda nähili bolsa şeýle, sözbaşylary bilen bilelikde |
| Her goşundy | Öz ady bilen. Bir atly iki goşundy belgilenýär (`data (2).csv`); ady ýok goşundy `attachment-N` diýlip atlandyrylýar |
| Ugradylan hat | `Subject.eml` hökmünde, `Enter` öz gezeginde onuň hem içine girýär |

## Beýleki poçta faýllary

Bu giňeltmeleriň biri bolmadyk poçta faýly -- Thunderbird-iň `Inbox`-y, Maildir-iň bir faýly -- onuň üstünde
`Ctrl+PgDn` (`Faýl > Arhiw > Arhiwi açmak`) bilen açylýar.

Uly poçta gutusy açylanda bir gezek okalýar, `Esc` saklap bilýän penjiräniň aşagynda.

## Sazlamalar

`navigator.ini` faýlyndaky `[plugin_mail] enter_opens_mail` (başda açyk): öçürilen bolsa, `.eml` ýa-da `.mbox` faýlynyň
üstünde `Enter` ony beýleki islendik faýl ýaly poçta programmaňyzda açýar; `Ctrl+PgDn` bolsa öňküsi ýaly içine girýär.
Üýtgeşme indiki işe girizilende güýje girýär.
