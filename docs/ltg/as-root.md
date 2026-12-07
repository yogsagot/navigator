# Dorbs kai root

Kod solis jiusu diskā tiek atsaceits, jo jiusim nav atļuovis, Navigator var atkuortuot tū kai root. Jei vaicoj paroli ar
`sudo`, voi leidz `pkexec` vaicuot. Parole netiek saglobuota, bet root pīkļuve paliek vaļā da pors minutem piec pādejuo
sūļa i aizvārās, kod Navigator izīt.

## Vaicuojums Kai root

Kod kopiešona, puorvītuošona, dzēšona, puorsaukšona, direktorejis voi saitis izveiduošona, atributu maiņa, saglobuošona
redaktorā voi faila lasīšona tiek atsaceita, ziņuojums piedūvoj *Kai root*: blokus *Izlaist* i *Atceļt*, ka ir vēļ faili,
ar kuriem var turpynuot, kai kopiešonā voi dzēšonā, i blokus viņ *Atceļt* cytaiž. Izaveļit tū, dūdit paroli, i solis
tiek atkuortuots kai root -- tai pat kai kotrs tuoļuoks tuos pošys darbeibys solis, vairuok navaicojūt.

Īīšona direktorejā, kuru jius navarit lasīt, vaicoj tū pošu. Pēc atbyldis paneļs uzskaita direktoreju kai root: juo
ceļs tiek ruodeits kai `root:///path`, i kopiešona, dzēšona, skotuošona, lobuošona i cytys darbeibys tī dorbojās kai
jebkur cytur. Komandys, kuras struoduotu kai jius, a na kai root, kai *Izvade paneli* i *Ruodeit cītuos saitis*, tī ir
pelēkys. Kuopšona iz direktoreju, kuru jius varit lasīt, atgrīž paneli iz disku.

## Root pīkļuve

*Reiki > Dabuot root pīkļuvi* vaicoj paroli vīnu reizi i patur root pīkļuvi vaļā: kamār tā nav aiztaiseita, direktoreja,
kuru jius navarit lasīt, atveras kai root, navaicojūt, i [konsule](console.md) palaiž root čaulu, kas seko panelim. Kamār tā
ir vaļā, *ROOT* tiek ruodeits izvieļnis joslā blokus pulksteņam, i taustenu joslā, ka izvieļnis josla ir slāpta voi
radzama konsule.

*Reiki > Aiztaiseit root pīkļuvi* -- tys pats īraksts, puorsaukts, kamār root pīkļuve ir vaļā -- voi klikšķs iz *ROOT*
aiztaisa jū: paneli, kuri skateja kai root, īt atpakaļ iz disku, i konsule atgrīžās pi jiusu pošu čaulys.

Root pīkļuve aizvārās ari pate, ka jū kuortu laiku nalītoj, i vysod, kod Navigator izīt.

## Īstatejumi

Lopā [Sistema](settings.md#sistema) īstatejumūs:

- *Root pīkļuve* izavielej, kai kļūt par root: *auto* lītoj `sudo`, cytaiž `pkexec`; *sudo* i *pkexec* lītoj tū vīnu;
  *Napīduovuot* jū izslāgt. Ar *Napīduovuot* voi ka nav ni vīna nu programom īinstaleita, nikas napīduovoj *Kai root*.
- *Turēt root vaļā dīkstuovē* ir minešu skaits, cik ilgi root pīkļuve paliek vaļā piec pādejuo sūļa. Ar `0` tā aizvārās,
  tiklīdz kotra darbeiba beidzās.

Ka Navigator jau ir palaists kai root, nikas napīduovoj: kotrs solis ir root.
