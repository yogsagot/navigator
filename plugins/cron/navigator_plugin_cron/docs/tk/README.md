# Cron

cron plagini bu kompýuterde meýilnama boýunça işleýän ähli zady bir penjirede görkezýär: öz crontab-yňyzy, ulgamyň
crontab-laryny (`/etc/crontab` we `/etc/cron.d`) hem-de systemd-iň taýmerlerini, ulgamyňkylary we öz taýmerleriňizi.

## Penjire

`Gurallar > Plaginler > Cron işleri we taýmerler...` ony açýar. Her setir bir iş ýa-da bir taýmer, ilki indiki
işlejek:

| Sütün | Näme görkezýär |
|---|---|
| *Indiki* | Haçan indiki gezek işlejekdigi, meýilnamadan hasaplanýar (taýmer üçin systemd-iň aýdyşy ýaly); başlangyçda işleýän iş üçin `@reboot` |
| *Meýilnama* | cron meýilnamasy (`*/15 * * * *`, `@daily`) ýa-da *taýmer* |
| *Ulan.* | Kimiň adyndan işleýändigi |
| *Çeşme* | Siziňkiler üçin `crontab`, ulgam faýlynyň ady ýa-da taýmeriň unit-i (öz taýmerleriňiz üçin *(siziňki)*) |
| *Buýruk* | Näme işleýändigi ýa-da taýmeriň başladýan hyzmaty |

Setiriň gysga maglumaty taýmeriň soňky gezek haçan işländigini, işiň bolsa haýsy faýlyň haýsy setirindedigini
aýdýar. Öz meýilnamasy boýunça indi işlemejek iş solgun görkezilýär. `Ctrl+R` hemme zady täzeden okaýar.

## Düwmeler

| Düwme | Näme edýär |
|---|---|
| `F4`, `Enter` | *Üýtgetmek*: Navigator-yň redaktorynda crontab-yňyzy ýa-da işiň ýerleşýän ulgam faýlyny |
| `Ins` | *Täze*: redaktorda crontab-yňyz, işiň nähili ýazylýandygyny aýdýan setir bilen |
| `F3` | *Žurnal*: taýmeriň hyzmatynyň žurnaly, görkezijide yzarlanýar (cron öz işleriniň çykyşyny ulgam žurnalyna ýazýar ýa-da poçta bilen iberýär) |
| `F5` | *Häzir işletmek*: taýmeriň hyzmaty häzir başladylýar; cron işiniň buýrugy okap işletmegiňiz üçin buýruk setirine goýulýar |

## Crontab-yňyzy üýtgetmek

Öz işleriňiziň birinde `F4` (ýa-da `Ins`) crontab-yňyzy redaktorda açýar. Ony ýazdyranyňyzda (`F2`), ol `crontab`
bilen gurnalýar we penjire ony täzeden okaýar. Eger cron ony kabul etmese -- meýilnamada ýalňyşlyk bar bolsa --
cron-yň aýdany görkezilýär we hiç zat üýtgemeýär: setiri düzediň we ýene ýazdyryň.

Ulgamyň crontab-lary bolşy ýaly açylýar; olary ýazdyrmak root talap edýär, muny redaktor teklip edýär (*Root
hökmünde*). Taýmer systemd unit-idir: ony `Gurallar > Plaginler > Hyzmatlar` içinde (`F4`) üýtgediň.
