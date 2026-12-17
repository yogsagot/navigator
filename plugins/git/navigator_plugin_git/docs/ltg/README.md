# Git

Git spraudnis atnas Navigator git: kotra faila statusu i zoru paneļūs, i PyCharm git reikus -- repozitoreja viesturi ar
juos zorim, lūgu izmainu pīvīnuošonai i īsyuteišonai i zoru lūgu. Tys stroboj ar repozitoreju, kurā atsarūn aktivais
paneļs, i pats palaiž komandu `git`, tod jam vajag tik instalātu git.

| Komanda | Tausteņs | Kū tei attaisa |
|---|---|---|
| `Reiki > Spraudni > Git > Žurnals` | `Ctrl+Shift+G` | [Žurnals](#žurnals) |
| `Reiki > Spraudni > Git > Īsyuteit...` | `Alt+Shift+G` | [Īsyuteišonys lūgs](#īsyuteišonys-lūgs) |
| `Reiki > Spraudni > Git > Zori...` | `Ctrl+Shift+B` | [Zori](#zori) |

Tausteņs, kū jau izmontoj cyts spraudnis voi jiusu taustenu pīsaiste, palīk breivs; `Īstatejumi > Konfiguraceja >
Taustenu pīsaiste` lūgu taustenus ruoda sadaļuos *Git viesture* i *Git īsyuteišona*. Uorpus repozitoreja komandys ir
pelākys, i izvieļne pasoka, kuo deļ. Paneļa faila konteksta izvieļnē (zam *Spraudni*) ir *Git: faila viesture*, kas
attaisa tik ituo faila Žurnalu.

## Žurnals

Kreisajā pusē ir zori: *Vysi zori*, teikušais (*HEAD*), lokalī, attuolī (piec attuoluo repozitoreja) i birkys.
`Enter` iz zora ruoda juo viesturi.

Lobajā pusē ir īsyuteijumi, jaunuokī augšā, kotram īsyuteijumu grafs, zori i birkys pi juo, tema, autors, datums i
eisais kods. Raksteitais tik iz *Filtrs* rindu vērs jim, kas atstuoj tik tūs īsyuteijumus, kuru temā, autorā voi kodā
ir kotrs īraksteitais vuords. Žurnals nūlosa tik daudz īsyuteijumu, cik pasoka `Īstatejumi > Parametri > Git` (sōkumā
1000).

Zam īsyuteijumim ir tys, kas zam kursora (kods, autors, datums i vyss ziņuojums), i faili, kurus tys maineja. `Enter`
voi `F3` iz faila ruoda jū blokus juo versejai pyrma īsyuteijuma.

| Tausteņs | Kū tys dora |
|---|---|
| `Tab`, `Shift+Tab` | Puorvītuotīs storp zorim, īsyuteijumim i failim |
| `Enter` | Iz zora: juo viesture; iz īsyuteijuma: pi juo failim; iz faila: juo izmainis |
| `F3` | Fails zam kursora blokus juo versejai pyrma īsyuteijuma |
| `Ctrl+A` | Vysu zoru viesture |
| `Ctrl+R` | Nūlaseit repozitoreju vēļreiz |
| `Esc` | Aiztaiseit lūgu |

## Īsyuteišonys lūgs

Dorba kūka izmainis grupuos *Konflikti*, *Pīvīnuotī*, *Izmainis* i *Naizsekuotī*, kotram failam tys burts, kū jam dūd
paneli: `M` maineits, `A` pīvīnuots, `D` dzāsts, `R` puorsaukts, `?` naizsekuots, `U` konfliktā. Fails, kas maineits i
pīvīnuotajā, i piec tuo, pasaruoda divreiz.

| Tausteņs | Kū tys dora |
|---|---|
| `Space`, `Ins` | Pīvīnuot failu zam kursora voi izjimt, jo tys jau pīvīnuots; iz grupys viersroksta: vysu grupu. Konfliktā asuoša faila pīvīnuošona atzeimej jū kai atrisynuotu |
| `Gray +`, `Gray -` | Pīvīnuot vysys izmainis, izjimt vysu pīvīnuotū |
| `Enter`, `F3` | Fails blokus ūtrai juo versejai: pīvīnuots fails blokus HEAD versejai, cyti blokus pīvīnuotajai |
| `F4` | Lobuot failu |
| `Ctrl+Enter` | Īsyuteit |
| `Ctrl+R` | Nūlaseit dorba kūku vēļreiz |

Ziņuojumu rakstit rindā *Ziņuojums* voi vysu Navigator redaktorā ar *Ziņuojums*: saglobojit jū tī, i lūgs jū pajem
atpakaļ. Atzeimejit *Lobuot pādejū*, kab mainātu pādejū īsyuteijumu, nu tuo vītā taiseit jaunu; tukšs ziņuojums tod
tik aizpiļdeits ar pādejuo īsyuteijuma ziņuojumu. *Īsyuteit* ir pelāks, cikom kaut kas nav pīvīnuots i nav ziņuojuma.
*Atsaukt* piec vaicuojuma atsauc izmainis failā zam kursora (voi vysā grupā, iz juos viersroksta); faili, kurus git
naizsek, palīk naaizskarti.

Lūgs nūlosa dorba kūku vēļreiz kotru reizi, kod Navigator sagloboj failu voi pabeidz kopiešonu, puorvītuošonu voi
dzēšonu.

Cyti spraudni var pīlikt lūga *Git* izvieļnei veidus, kai rakstit ziņuojumu: asistenta spraudņa
*Īteikt ziņuojumu (Asistents)* uzroksta ziņuojumu nu tuo, kas pīvīnuots.

## Zori

Zoru lūgs: juo viersroksts ir teikušais zors, tod *Jauns zors*, *Puorīt iz birku voi verseju*, lokalī zori i attuolī.
Izavielejūt zoru, attaisuos tys, kū ar jū var dareit:

- *Puorīt* puorīt iz jū. Attuols zors tik izveiduots kai jauns lokals zors, kas jam sekoj.
- *Jauns zors nu ituo* izveidoj zoru, kas suokās tī, i puorīt iz jū.
- *Apvīnuot ar teikušū* apvīnoj jū ar teikušū zoru. Jo apvīnuošona apsastuoj pi konfliktim, lūgs tū pasoka:
  atrisynojit tūs, pīvīnojit failus īsyuteišonys lūgā i īsyuteit.
- *Puorsaukt* puorsauc lokalu zoru.
- *Dzēst* piec vaicuojuma dzēš lokalu zoru. Zoru, kura īsyuteijumi nav nivīnā cytā zorā, dzēš tik piec ūtra
  vaicuojuma.

Jo git atsasoka (pīvadumam, dorba kūkā ir izmainis, kuras puorīšona puorraksteitu), tik parodeits juo poša ziņuojums.
Piec kotras izmainis paneli i attaiseitī spraudņa lūgi nūlosa repozitoreju vēļreiz.

## Statuss paneļūs

Git dorba kūkā kotrs faila i direktorejis nūsaukums paneļā beidzās ar burtu, `Īstatejumi > Kruosys` *VCS* kruosuos:

| Burts | Nūzeime |
|---|---|
| `M` | Maineits |
| `A` | Pīvīnuots (sagataveits īsyuteišonai) |
| `D` | Dzāsts |
| `R` | Puorsaukts voi kopāts |
| `?` | Naizsekuots |
| `!` | Ignorāts |
| `U` | Naapvīnuots: konflikts, kū vajag atrisynuot |

Direktoreja daboj stypruokū burtu nu tuo, kas tymā maineits (`U`, tod `M`, `D`, `R`, `A`, `?`); ignorāts fails par sovu
direktoreju nikuo naposoka. Paneļa viersroksts nūsauc zoru i cik tys apsteidz voi atpalīk nu augšteces (`main ↑2↓1`;
atvīnuots HEAD ruoda sovu īsyuteijumu), i viersroksta padūms soka tū pošu vuordūs. Zors atsakuopj, pyrma ceļš tyktu
saeisynuots par daudz.

Git tik nūlaseits piec kotra saroksta, spraudņa poša pavedīnī, tod lāns `git status` paneli naaizkavej. Ar īslāgtu
*Automatiski atjaunuot paneļus* (`Īstatejumi > Failu puorvaldnīks > Īstateišona`) ari uorpus Navigator izdareits `git add` voi
`git commit` ir radzams iz reizis. Nūlosa vīneigi lokalū disku, nikod arhivu voi *Meklēt:* sarokstu.

## Īstatejumi

`Īstatejumi > Parametri > Git`:

| Īstatejums | Kū tys dora |
|---|---|
| *Īsyuteijumi vīnā nūlaseišonā* | Cik īsyuteijumu nūlosa Žurnals |
| *Zeimēt īsyuteijumu grafu* | Grafs blokus temom |
| *Attaiseit viesturi ar vysim zorim* | Žurnals suokās ar vysu zoru viesturi, cytaiž ar teikušū zoru |
| *Git marķiejums* | Kotra faila burts i zors paneļūs ([Statuss paneļūs](#statuss-paneļūs)) |
