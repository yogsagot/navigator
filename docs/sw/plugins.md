# Programu-jalizi

Programu-jalizi ni msimbo ulioandikwa na mtu mwingine zaidi ya waandishi wa Navigator, ambao Navigator hupakia inapoanza.
Programu-jalizi inaweza kuongeza amri, vipengee vya menyu, madirisha, mipangilio, safu wima za paneli, miunganisho na
miundo ya kumbukumbu, au kukataa operesheni (programu-jalizi inaweza kuzuia faili fulani zisifutwe, kwa mfano).
Programu-jalizi si sehemu ya DOS Navigator, ambayo haikuwa na yoyote.

**Programu-jalizi huendeshwa kwa haki zako**: inaweza kusoma na kubadilisha chochote unachoweza. Sakinisha
programu-jalizi kutoka katalogi, ambayo programu-jalizi zake zimesomwa na mtu, au kutoka kwa watu unaowaamini.

Kila badiliko la programu-jalizi huanza kufanya kazi Navigator inapoanza tena. Navigator haipakii wala haiondoi
programu-jalizi kamwe ikiwa inaendeshwa.

## Mahali programu-jalizi huongeza kwenye menyu

Programu-jalizi hazirefushi menyu za Navigator. Mchezo uko katika `≡ > Michezo`, ambayo huchukua nafasi ya *Mchezo*
mara programu-jalizi ya mchezo inaposakinishwa, na mchezo wa Navigator wenyewe ukiwa wa kwanza. Kile ambacho
programu-jalizi huongeza kwenye menyu nyingine kiko katika menyu ndogo ya *Programu-jalizi* ya menyu hiyo
(`Vifaa > Programu-jalizi`, `Diski > Programu-jalizi`), kama vile kile inachoongeza kwenye menyu ya kubofya kulia kiko
katika menyu ndogo ya *Programu-jalizi* ya menyu hiyo. Kila moja huonekana tu wakati programu-jalizi fulani imeweka
kitu ndani yake.

Kipengele kilichokuwa sehemu ya Navigator kabla hakijawa mojawapo ya
[programu-jalizi za Navigator yenyewe](#programu-jalizi-za-navigator-yenyewe) hubaki mahali pake pa zamani:
*Faili > Miradi*, *Faili > Usimbaji > Usimbaji fiche*, *Kihariri > Chaguo > Onyesho lililogawanywa*, *Kihariri > Seva ya lugha*, *Diski > Ukubwa wa folda*, na vipengee vya *Vifaa > Kiungo* na
*Vifaa > Ganda la mbali*.

## Programu-jalizi za Navigator yenyewe

Waandishi wa Navigator huandika programu-jalizi hizi pia, lakini si sehemu ya vifurushi vya Navigator: sakinisha moja
kutoka [katalogi](#katalogi) au kwa `nav plugin install ID`. Ikishasakinishwa, mwongozo wake huorodheshwa chini ya
*Programu-jalizi* mwishoni mwa yaliyomo ya Usaidizi.

| Programu-jalizi | Kile inachoongeza |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | Seva za FTP na FTPS, hisa za Windows na Samba, Amazon S3 na hifadhi inayolingana nayo, na kila rimoti ambayo rclone inayo |
| `containers`, `k8s` | Kontena za Docker na Podman, vifaa vya Android kupitia adb, podi za Kubernetes |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument na mingineyo huonyeshwa kama ukurasa na `F3` |
| `encryption` | *Faili > Usimbaji > Usimbaji fiche*, kwa GnuPG au age |
| `dirsizes` | *Diski > Ukubwa wa folda*: kinachochukua nafasi ndani ya folda |
| `preview` | *Kihariri > Chaguo > Onyesho lililogawanywa*: Onyesha maandishi ya Markdown au HTML yakiwa yametolewa kando yake |
| `lsp` | *Kihariri > Seva ya lugha*: Fungua maandishi kwenye seva ya lugha ambayo lsp.ini inaitaja kwa ajili yake |
| `api` | *Vifaa > Programu-jalizi > Mteja wa API*: maombi ya HTTP yanayotumwa na kuhifadhiwa kama Bruno anavyofanya, pamoja na mazingira na historia; kuleta Postman, OpenAPI na cURL |
| `irc` | *Vifaa > Programu-jalizi > Mteja wa IRC*: IRC kama mIRC inavyoiongea, kichupo kwa kila chaneli na mazungumzo ya faragha, pamoja na kumbukumbu na uhamisho wa faili wa DCC |
| `projects` | *Faili > Miradi*: mti wa folda kando ya kihariri, faili zake katika vichupo |
| `processes`, `services` | Orodha ya michakato na kifuatiliaji cha mfumo; huduma za mfumo |
| `git`, `vcs` | Kumbukumbu, commit na matawi ya git; herufi za hali kwa git, Mercurial, Subversion na Jujutsu |

Katalogi huorodhesha zilizobaki: nakala rudufu, picha za hali, vyumba salama, lebo, picha, muziki, zana za PDF,
kicheza muziki, kazi za cron, kushiriki kupitia wavuti, msaidizi na michezo.

## Kisanduku cha Programu-jalizi

`Chaguo > Dhibiti programu-jalizi` huorodhesha kila programu-jalizi, pamoja na toleo lake na hali yake:

| Hali | Maana yake |
|---|---|
| Inaendeshwa | Imepakiwa na inafanya kazi |
| Zima | Imezimwa; Navigator haiipakii |
| Imeshindwa | Ilitoa hitilafu wakati wa kupakia au kuanza, na iliachwa. Mistari chini ya orodha husema kwa nini, kwanza; [`Kwa nini`](#programu-jalizi-ikishindwa) huonyesha ripoti nzima |
| Si ya Navigator hii | Iliandikwa kwa toleo jingine la Navigator, au la kiolesura chake cha programu-jalizi, na haipakiwi |
| Itawashwa ikianza upya, Itazimwa ikianza upya, Itafutwa ikianza upya, *toleo* ikianza upya | Badiliko linalosubiri Navigator ianze tena |

Mistari chini ya orodha inahusu programu-jalizi iliyo chini ya kishale: kwa nini ilishindwa au iliachwa, ikiwa
ndivyo, kisha maelezo yake, aina yake na lebo zake, kisha inakotoka: imesakinishwa na Navigator, imesakinishwa kwa
pip, au folda katika `plugins/` kando ya `navigator.ini`.

| Kitufe | Kinachofanya |
|---|---|
| Wezesha, Zima | Huwasha au huzima programu-jalizi kuanzia uanzishaji ujao. Huandikwa katika `navigator.ini`, chini ya `[plugins]` |
| Ondoa | Huondoa programu-jalizi ambayo Navigator ilisakinisha, na huuliza kama iondoe pia mipangilio yake, majedwali yake katika hifadhidata na faili zake. Programu-jalizi iliyosakinishwa kwa pip huondolewa kwa pip; iliyo katika `plugins/` kwa kufuta folda yake |
| Sakinisha | Husakinisha programu-jalizi kutoka faili au anwani (tazama hapa chini) |
| Katalogi | Hufungua [katalogi](#katalogi) |
| Mipangilio | Hufungua ukurasa wa programu-jalizi katika `Chaguo > Mipangilio`, kwa programu-jalizi inayoendeshwa ambayo ina ukurasa huo |
| Kwa nini | Kwa programu-jalizi iliyoshindwa au iliyoachwa: [kwa nini](#programu-jalizi-ikishindwa), kikamilifu |
| Anzisha upya | Huanzisha Navigator tena, ikibakiza madirisha kwenye eneo-kazi, ili mabadiliko yaanze kufanya kazi. Huuliza kuhusu maandishi ambayo hayajahifadhiwa na kazi ya chinichini kama vile kufunga kunavyofanya |
| Funga | Hufunga kisanduku. Kile ambacho vitufe vilifanya hubaki |

## Programu-jalizi ikishindwa

`Kwa nini` hufungua kisanduku chenye sababu ya programu-jalizi kushindwa na, chini yake, ripoti ambayo Navigator
iliandika katika `errors.log` (kando ya hifadhidata yake) wakati programu-jalizi ilipotoa hitilafu ilipokuwa ikiingizwa,
ikisajiliwa au ikianzishwa: hitilafu na mistari ya msimbo ilikotoka, mstari wa mwisho ukiwa hitilafu yenyewe. `Nakili`
huweka sababu na ripoti kwenye ubao wa kunakili, ili kuzituma kwa yeyote anayetunza programu-jalizi hiyo.
Programu-jalizi iliyoachwa kabla msimbo wake wowote haujaendeshwa (`plugin.toml` yake haikuweza kusomwa, au ni ya
Navigator nyingine) haina ripoti: sababu ndiyo pekee iliyopo.

Sababu za kawaida:

| Sababu | Cha kufanya |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Programu-jalizi inahitaji maktaba ambayo haijasakinishwa. Isakinishe upya kutoka katalogi, ambayo husakinisha inachohitaji, au sakinisha maktaba hiyo |
| `... is not an installed package` | Sehemu ya kuingilia inataja kifurushi ambacho Python haiwezi kukipata: programu-jalizi iliyoondolewa kwa pip lakini si kikamilifu. Isakinishe upya au iondoe kwa pip |
| `... has the id` | Programu-jalizi mbili zina kitambulisho kimoja; ya kwanza kupatikana hupakiwa na nyingine huachwa |

## Katalogi

`Katalogi` husoma faharasa ya programu-jalizi, orodha ya programu-jalizi ambazo watunzaji wa Navigator wamezisoma, na
huzionyesha katika gridi kubwa kadiri skrini inavyoruhusu. Andika katika `Tafuta` (au andika tu ndani ya gridi) ili
kubakiza programu-jalizi zenye kila neno lililoandikwa katika jina, maelezo au lebo zao. `Aina` hubakiza zile za aina
moja: faili na diski, vitazamaji na hati, usanidi wa programu, mfumo, medianuwai, tija, AI, michezo, au zote. Kila safu
huonyesha:

| Safu wima | Inachoonyesha |
|---|---|
| Hali | *Imesakinishwa*, *Sasisho* (toleo jipya kuliko lako limetoka), *Haipatikani* (hakuna toleo linalofaa Navigator hii, Python au kompyuta hii), au hakuna kitu: haijasakinishwa |
| Programu-jalizi, Jina | Kitambulisho cha programu-jalizi na jina lake |
| Aina | Ni programu-jalizi ya aina gani (kwenye skrini pana vya kutosha; vinginevyo huonyeshwa chini ya gridi) |
| Ya karibuni | Toleo lake jipya zaidi linalofaa Navigator hii, Python na kompyuta hii |
| Imesakinishwa | Toleo ulilonalo, ikiwa lipo |
| Maelezo | Inachofanya (kwenye skrini pana vya kutosha; vinginevyo huonyeshwa chini ya gridi) |

Programu-jalizi zilizosakinishwa huchorwa kwa rangi ya kuangazia ya orodha, masasisho kwa herufi nzito, na zisizopatikana
kwa rangi hafifu. Bofya kichwa cha safu wima ili kupanga kwayo, na tena ili kugeuza mpangilio. Mstari juu ya gridi
huhesabu programu-jalizi zilizoorodheshwa, ngapi zimesakinishwa na ngapi zina sasisho. Chini ya gridi kuna maelezo ya
programu-jalizi iliyo kwenye kishale, aina yake na lebo zake, na kile kilichosakinishwa kutoka kwayo.

Kitufe kilicho kando yake husema kitakachofanya: `Sakinisha` husakinisha toleo jipya zaidi linalofaa, `Huisha` hubadilisha
toleo lako kwa hilo, na husomeka `Imesakinishwa` (na hakifanyi chochote) ukiwa na la karibuni. Kubofya safu mara mbili,
au Enter juu yake, hufanya vivyo hivyo. Katalogi hubaki wazi, safu yake ikigeuka *Imesakinishwa*, ili uweze kuendelea
na programu-jalizi inayofuata. `Sasisha zote`, juu, husasisha kila programu-jalizi yenye sasisho, moja baada ya
nyingine chini ya upau wa maendeleo; `Ghairi` husimama mara programu-jalizi inayosakinishwa inapokamilika, na
programu-jalizi inayoshindwa hutajwa mwishoni huku zilizobaki zikiendelea kusasishwa. Kilichosakinishwa huendeshwa
kuanzia Navigator itakapoanza tena: kufunga katalogi hurudi kwenye kisanduku cha Programu-jalizi, ambapo
`Anzisha upya` hufanya hivyo.

Kila programu-jalizi na kila maktaba inayohitaji hupakuliwa na kukaguliwa dhidi ya checksum ambayo faharasa hutoa;
faili inayotofautiana hukataliwa. Faharasa imetiwa sahihi, na Navigator hukagua sahihi hiyo wakati `gpg` imesakinishwa.
Mstari ulio chini ya katalogi ukisema kwamba faharasa haijathibitishwa, Navigator haikuweza kuikagua, na inategemea
muunganisho salama na checksum.

## Kusakinisha kutoka faili

`Sakinisha` huomba wheel ya programu-jalizi (faili ya `.whl`), `.zip` ya kifurushi chake, au anwani ya `https://` ya
mojawapo. Hakuna aliyekagua programu-jalizi iliyosakinishwa kwa njia hii, kwa hiyo Navigator huuliza kabla ya
kuisakinisha.

## Kutoka mstari wa amri

Amri ya `nav plugin` hufanya vivyo hivyo bila kufungua Navigator:

```
nav plugin list                    kila programu-jalizi na hali yake
nav plugin search WORDS            programu-jalizi za katalogi zenye maneno hayo (--category ID: za aina moja)
nav plugin install NAME            programu-jalizi kutoka katalogi (NAME==VERSION kwa toleo moja)
nav plugin install FILE.whl        programu-jalizi kutoka faili au anwani ya https://, baada ya kuuliza
nav plugin update                  matoleo mapya ya kile ambacho katalogi ilisakinisha
nav plugin disable NAME            na enable
nav plugin remove NAME             --purge huondoa pia mipangilio, majedwali na faili zake
nav plugin info NAME               kile ambacho programu-jalizi husema kuhusu yenyewe, na mahali ilipo
```

`nav --no-plugins` huanzisha Navigator bila programu-jalizi yoyote, jambo linalosaidia wakati programu-jalizi inazuia
Navigator kufanya kazi.

## Mahali programu-jalizi huhifadhiwa

Navigator huhifadhi programu-jalizi inazosakinisha katika `~/.local/share/navigator/plugins/` (chini ya
`$XDG_DATA_HOME` wakati umewekwa), na faili za programu-jalizi yenyewe katika `~/.local/share/navigator/plugin-data/`.
Navigator haipakii programu-jalizi yoyote kutoka folda ambayo mtumiaji mwingine anaweza kubadilisha. Kurasa za msaada
za programu-jalizi huorodheshwa kwenye ukurasa wa yaliyomo wa msaada huu, chini ya *Programu-jalizi*.
