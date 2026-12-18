# Zana za PDF

Zana za PDF hufanya kazi kwenye faili za PDF zilizochaguliwa kwenye paneli: zile zilizowekwa alama, au ile iliyo chini
ya kielekezi. Ziko chini ya `Vifaa > Programu-jalizi > Zana za PDF`; *Zungusha kurasa* na *Toa kurasa* ziko pia katika
menyu ya kubofya kulia ya PDF (chini ya *Programu-jalizi*).

Kila faili jipya huwekwa kando ya asili, katika folda ileile, na faili lililopo haliandikwi juu yake kamwe: jina
lililokwisha kutumika hupewa nambari, kama katika `merged (2).pdf`. Isipokuwa pekee ni *Zungusha kurasa* pamoja na
*Badilisha asili*. Faili huandikwa lote au haliandikwi kabisa, na operesheni ndefu huonyesha maendeleo yake na
inaweza kusimamishwa.

## Unganisha

`Unganisha...` huweka kurasa za PDF zilizochaguliwa (mbili au zaidi) moja baada ya nyingine katika faili jipya.
Kisanduku huziorodhesha kwa mpangilio ambao kurasa zao zitafuatana: sogeza moja kwa *Sogeza juu* na *Sogeza chini*,
na lipe faili jipya jina (`merged.pdf` mwanzoni).

## Gawanya kuwa kurasa

Kila ukurasa wa kila PDF iliyochaguliwa huwa faili lake lenyewe: `report.pdf` hutoa `report-001.pdf`,
`report-002.pdf` na kadhalika.

## Toa kurasa

Huuliza kurasa zipi, kisha huziandika, kwa mpangilio ulioandikwa, katika faili jipya lenye jina kutokana nazo:
`report-p1-3,5.pdf`. Kurasa huandikwa kama katika kisanduku cha kuchapisha: `1-3, 5, 8-` ni kurasa 1 hadi 3, ukurasa
5, na ukurasa 8 hadi mwisho; `3,1` huweka ukurasa 3 kabla ya ukurasa 1.

## Zungusha kurasa

Huuliza kurasa zipi (zote mwanzoni) na kwa upande upi: digrii 90 saa, digrii 180, au digrii 90 kinyume saa. Matokeo
huenda katika `report-rotated.pdf`, au, pamoja na *Badilisha asili*, juu ya faili lenyewe.

## Simba na fumbua

`Simba...` huuliza nenosiri mara mbili na huandika `report-encrypted.pdf`, ambalo huuliza nenosiri hilo linapofunguliwa.
Hutumia AES-256 wakati kifurushi cha Python `cryptography` kimesakinishwa; bila hicho, RC4 iliyo dhaifu zaidi
hutumiwa na unaambiwa hivyo.

`Fumbua...` huuliza nenosiri la PDF zilizosimbwa zilizochaguliwa na huandika `report-decrypted.pdf` bila nenosiri.

PDF inayohitaji nenosiri haiwezi kuunganishwa, kugawanywa, kutolewa kurasa wala kuzungushwa: ifumbue kwanza.
