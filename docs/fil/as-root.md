# Paggamit bilang root

Kapag tinanggihan ang isang hakbang sa disk mo dahil kulang ka sa pahintulot, magagawa itong muli ng Navigator
bilang root. Hihingin nito ang password mo sa pamamagitan ng `sudo`, o hahayaang magtanong ang `pkexec`. Hindi
itinatago ang password, ngunit nananatiling bukas ang root access sa loob ng ilang minuto pagkatapos ng huling
hakbang nito, at nagsasara kapag umalis ang Navigator.

## Ang tanong na Bilang root

Kapag tinanggihan ang pagkopya, paglipat, pagbura, pagpapalit ng pangalan, paggawa ng direktoryo o link, pagbabago
ng mga attribute, pag-save sa editor o pagbasa ng file, iaalok ng mensahe ang *Bilang root*: sa tabi ng *Laktawan*
at *Kansela* kapag may iba pang file na ipagpapatuloy, gaya sa pagkopya o pagbura, at sa tabi ng *Kansela* lamang
sa ibang kaso. Piliin ito, ibigay ang password mo, at uulitin ang hakbang bilang root -- at gayundin ang bawat
susunod na hakbang ng parehong operasyon, nang hindi na nagtatanong muli.

Ang pagpasok sa direktoryong hindi mo mababasa ay nagtatanong din ng parehong tanong. Kapag nasagot, inililista ng
panel ang direktoryo bilang root: ipinapakita ang path nito bilang `root:///path`, at gumagana roon ang pagkopya,
pagbura, pagtingin, pag-edit at iba pa gaya saanman. Kulay-abo roon ang mga utos na tatakbo bilang ikaw sa halip na
root, gaya ng *Sa panel* at *Ipakita ang hard link*. Ibinabalik ng pag-akyat sa direktoryong mababasa mo ang panel
sa disk.

## Root access

Humihingi ang *Mga Utility > Buksan ang root access* ng password nang isang beses at pinananatiling bukas ang root
access: hangga't hindi ito isinasara, bumubukas bilang root ang direktoryong hindi mo mababasa nang hindi
nagtatanong, at nagpapatakbo ang [console](console.md) ng root shell na sumusunod sa panel. Habang bukas ito,
ipinapakita ang *ROOT* sa menu bar sa tabi ng orasan, at sa key bar kapag nakatago ang menu bar o ipinapakita ang
console.

Isinasara ito ng *Mga Utility > Isara ang root access* -- ang parehong entry, na pinalitan ng pangalan habang bukas
ang root access -- o ng pag-click sa *ROOT*: bumabalik sa disk ang mga panel na nagba-browse bilang root, at
bumabalik ang console sa sarili mong shell.

Kusa ring nagsasara ang root access kapag matagal na itong hindi nagagamit, at palagi kapag umalis ang Navigator.

## Mga setting

Sa pahina ng [Sistema](settings.md#sistema) ng mga setting:

- Pinipili ng *Root access* kung paano magiging root: ginagamit ng *Awto* ang `sudo`, kung wala, ang `pkexec`; ang
  *sudo* at *pkexec* ay gumagamit ng isang iyon; ang *Huwag ialok* ay nag-o-off nito. Kapag *Huwag ialok*, o kapag
  walang naka-install na alinman sa dalawang programa, walang nag-aalok ng *Bilang root*.
- Ang *Bukas ang root habang idle* ay kung ilang minutong nananatiling bukas ang root access pagkatapos ng huling
  hakbang nito. Kapag `0`, nagsasara ito pagkatapos ng bawat operasyon.

Kapag tumatakbo na ang Navigator bilang root, walang iniaalok: root ang gumagawa ng bawat hakbang.
