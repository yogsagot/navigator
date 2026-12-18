# Pleýer

Pleýer plagini siz işläp otyrkaňyz fonda saz çalýar: paneldäki aýdymlary ýa-da tutuş bukjalary saýlaň we olary
oýnadyň, kiçijik penjire bolsa nobaty görkezýär. Ol [mpv](https://mpv.io) ulanýar, ol gurnalan bolmaly (`mpv`
bukjasy); ol bolmasa buýruklar çal reňkde bolýar we muny aýdýar.

## Oýnatmak

`Gurallar > Plaginler > Nobaty oýnatmak` ýa-da ses faýlynyň ýa-da bukjanyň sag düwme menýusy (*Plaginler*
bölüminde):

| Buýruk | Näme edýär |
|---|---|
| *Saýlanany oýnatmak* | Saýlanan faýllary (ýa-da kursordaky faýly) häzir, nobatdakynyň ýerine oýnadýar |
| *Nobata goşmak* | Olary nobatdakynyň yzyna goşýar; hiç zat çalynmaýan bolsa, olary oýnadýar |
| *Pleýeri görkezmek* | Nobatyň penjiresini açýar |
| *Duruzmak* | Çalmagy duruzýar we nobaty boşadýar |

Bukja içindäki ähli zat bilen tutuşlygyna oýnadylýar. Pleý-sanawlar (`.m3u`, `.pls`, `.cue`) özleriniň sanawy ýaly
oýnadylýar.

## Pleýer penjiresi

Penjire näme çalynýandygyny, onuň näçe öňe gidendigini, ses güýjüni we nobaty görkezýär (`▶` çalynýan treki
belleýär). Ony ýapmak sazy çalnyp goýýar; *Pleýeri görkezmek* ony täzeden açýar. Onuň düwmeleri:

| Düwme | Näme edýär |
|---|---|
| `Space` | Säginmek ýa-da täzeden oýnatmak |
| `Enter` | Kursordaky treki oýnatmak |
| `Ctrl+Right` / `Ctrl+Left` | Indiki / öňki trek |
| `Right` / `Left` | Öňe / yza geçmek (5 sekunt) |
| `Gray +` / `Gray -` | Sesi güýçlendirmek / peseltmek |
| `Ins` | Paneldäki saýlanany nobata goşmak |
| `Del` | Kursordaky treki nobatdan aýyrmak |

Şolar penjiräniň *Pleýer* menýusynda hem bar we `Parametrler > Konfigurasiýa > Düwme baglamalary` içinde başga
düwmelere baglanyp bilner.

## Navigator ýapylanda

Saz duruýar. `stop_on_exit` öçürilen bolsa, ol çalmagyny dowam edýär we indiki Navigator şol bir nobaty alýar.

## Sazlamalar

`navigator.ini` içinde, `[plugin_player]` bölüminde:

| Sazlama | Näme edýär |
|---|---|
| `enter_plays` | Ses faýlynda `Enter` ony `extensions.ini` aýdýanyň ýerine oýnadýar (başda öçürilen) |
| `stop_on_exit` | Navigator ýapylanda saz duruýar (başda açyk) |
| `mpv_options` | mpv näme bilen işledilýär (başda `--no-video`: diňe ses) |
| `seek_seconds` | `Left` we `Right` näçe geçýär (5) |
