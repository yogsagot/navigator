# Dorbs kai root

Kod solis jiusu diskā teik atsaceits, jo jiusim nav atļuovis, Navigator var atkuortuot tū kai root. Jei vaicoj paroli ar
`sudo`, voi leidz `pkexec` vaicuot. Parole nateik saglobuota, bet root pīkļuve palīk vaļā da pors minutem piec pādejuo
sūļa i aiztaisuos, kod Navigator izīt.

## Vaicuojums Kai root

Kod kopiešona, puorvītuošona, dzēšona, puorsaukšona, direktorejis voi saitis izveiduošona, atributu maiņa, saglobuošona
redaktorā voi faila laseišona teik atsaceita, ziņuojums pīduovoj *Kai root*: blokus *Izlaist* i *Atceļt*, ka ir vēļ faili,
ar kuriem var turpynuot, kai kopiešonā voi dzēšonā, i blokus viņ *Atceļt* cytaiž. Izaveļit tū, dūdit paroli, i solis
teik atkuortuots kai root -- tai pat kai kotrs tuoļuoks tuos pošys darbeibys solis, vairuok navaicojūt.

Īīšona direktorejā, kuru jius navarit laseit, vaicoj tū pošu. Piec atbyldis paneļs uzskaita direktoreju kai root: juo
ceļs teik ruodeits kai `root:///path`, i kopiešona, dzēšona, skotuošona, lobuošona i cytys darbeibys tī dorbojās kai
jebkur cytur. Komandys, kuras struoduotu kai jius, a na kai root, kai *Izvade paneli* i *Ruodeit cītuos saitis*, tī ir
pelēkys. Kuopšona iz direktoreju, kuru jius varit laseit, atgrīž paneli iz disku.

## Root pīkļuve

*Reiki > Dabuot root pīkļuvi* vaicoj paroli vīnu reizi i patur root pīkļuvi vaļā: kamār tei nav aiztaiseita, direktoreja,
kuru jius navarit laseit, attaisuos kai root, navaicojūt, i [konsule](console.md) palaiž root čaulu, kas sekoj panelim. Kamār tei
ir vaļā, *ROOT* teik ruodeits izvieļnis joslā blokus pulksteņam, i taustenu joslā, ka izvieļnis josla ir slāpta voi
radzama konsule.

*Reiki > Aiztaiseit root pīkļuvi* -- tys pats īraksts, puorsaukts, kamār root pīkļuve ir vaļā -- voi klikšķs iz *ROOT*
aiztaisa jū: paneli, kuri skateja kai root, īt atpakaļ iz disku, i konsule atgrīžās pi jiusu pošu čaulys.

Root pīkļuve aiztaisuos ari pate, ka jū kuortu laiku nalītoj, i vysod, kod Navigator izīt.

## Īstatejumi

Lopā [Sistema](settings.md#sistema) īstatejumūs:

- *Root pīkļuve* izavielej, kai kļūt par root: *auto* lītoj `sudo`, cytaiž `pkexec`; *sudo* i *pkexec* lītoj tū vīnu;
  *Napīduovuot* jū izslādz. Ar *Napīduovuot* voi ka nav ni vīna nu programom instalāta, nikas napīduovoj *Kai root*.
- *Turēt root vaļā dīkstuovē* ir minešu skaits, cik ilgi root pīkļuve palīk vaļā piec pādejuo sūļa. Ar `0` tei aiztaisuos,
  tikleidz kotra darbeiba beidzās.

Ka Navigator jau ir palaists kai root, nikas napīduovoj: kotrs solis ir root.
