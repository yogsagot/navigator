# Cron

Programu-jalizi ya cron huonyesha katika dirisha moja kila kitu kinachoendeshwa kwa ratiba kwenye kompyuta hii:
crontab yako mwenyewe, crontab za mfumo (`/etc/crontab` na `/etc/cron.d`), na vipima muda vya systemd, vya mfumo na
vyako mwenyewe.

## Dirisha

`Vifaa > Programu-jalizi > Kazi za cron na vipima muda...` hulifungua. Kila safu ni kazi au kipima muda, kile
kitakachoendeshwa kwanza kikiwa juu:

| Safu wima | Kinachoonyesha |
|---|---|
| *Ifuatayo* | Kitaendeshwa lini tena, kilichohesabiwa kutoka kwa ratiba (kwa kipima muda, kama systemd inavyosema); `@reboot` kwa kazi inayoendeshwa mfumo unapowashwa |
| *Ratiba* | Ratiba ya cron (`*/15 * * * *`, `@daily`), au *kipima muda* |
| *Mtumiaji* | Kinaendeshwa kama nani |
| *Kutoka* | `crontab` kwa zako, jina la faili ya mfumo, au kitengo (unit) cha kipima muda (*(yako)* kwa vyako mwenyewe) |
| *Amri* | Kinachoendeshwa, au huduma ambayo kipima muda huanzisha |

Kidokezo cha safu kinasema kipima muda kiliendeshwa mara ya mwisho lini, na kazi iko kwenye mstari upi wa faili ipi.
Kazi ambayo haitaendeshwa tena kwa ratiba yake inaonyeshwa ikiwa imefifia. `Ctrl+R` husoma kila kitu upya.

## Vitufe

| Kitufe | Kinachofanya |
|---|---|
| `F4`, `Enter` | *Hariri*: crontab yako, au faili ya mfumo ambamo kazi iko, katika kihariri cha Navigator |
| `Ins` | *Mpya*: crontab yako katika kihariri, pamoja na mstari unaoeleza jinsi kazi inavyoandikwa |
| `F3` | *Kumbukumbu*: jarida la huduma ya kipima muda, likifuatiliwa katika kitazamaji (cron huandika matokeo ya kazi zake kwenye kumbukumbu ya mfumo, au huyatuma kwa barua pepe) |
| `F5` | *Endesha sasa*: huduma ya kipima muda huanzishwa sasa; amri ya kazi ya cron huwekwa kwenye mstari wa amri ili uisome na uiendeshe |

## Kuhariri crontab yako

`F4` kwenye mojawapo ya kazi zako (au `Ins`) hufungua crontab yako katika kihariri. Unapoihifadhi (`F2`), husakinishwa
kwa `crontab`, na dirisha huisoma upya. Ikiwa cron itaikataa -- kosa katika ratiba --, kile cron ilichosema
kinaonyeshwa na hakuna kinachobadilika: rekebisha mstari na uhifadhi tena.

Crontab za mfumo hufunguka jinsi zilivyo; kuzihifadhi kunahitaji root, ambayo kihariri hutoa (*Kama root*). Kipima
muda ni kitengo cha systemd: hariri kipima muda hicho katika `Vifaa > Programu-jalizi > Huduma` (`F4`).
