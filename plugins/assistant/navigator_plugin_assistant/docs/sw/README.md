# Msaidizi

Programu-jalizi ya assistant humwomba Claude, modeli ya AI ya Anthropic, aeleze faili, aandike amri ya ganda kwa kile
unachoeleza, na aandike jumbe za commit. Hutuma kitu tu unapochagua mojawapo ya amri zake, na kabla ya ombi la kwanza
la kipindi husema kile inachotuma.

Unahitaji ufunguo wa API wa Anthropic, kutoka Claude Console (`console.anthropic.com`). Uweke katika
`Chaguo > Mipangilio > Msaidizi` kwa *Ufunguo wa API...*, au katika kigeu cha mazingira `ANTHROPIC_API_KEY`. Ikiwa
zana ya mstari wa amri ya Anthropic imeingia (`ant auth login`), hiyo hutumiwa wakati hakuna ufunguo uliowekwa. Maombi
hutozwa kwenye akaunti ya ufunguo.

## Amri

| Amri | Wapi | Inafanya nini |
|---|---|---|
| *Eleza faili hii* | `Vifaa > Programu-jalizi > Msaidizi`, menyu ya kubofya kulia ya faili (chini ya *Programu-jalizi*) | Hutuma faili iliyo chini ya kielekezi na kufungua maelezo ya Claude katika kitazamaji: faili ni nini, imeundwa vipi, nini kinajitokeza |
| *Fupisha faili hii* | Vivyo hivyo | Kiini cha faili katika sentensi chache na hoja zake kuu |
| *Amri kutoka kwa maelezo...* | `Vifaa > Programu-jalizi > Msaidizi` | Huuliza amri inapaswa kufanya nini, na huweka amri anayoandika Claude kwenye mstari wa amri, pamoja na dokezo linalosema inafanya nini. **Haiendeshwi**: isome, ibadilishe ukihitaji, kisha ubonyeze `Enter` mwenyewe |
| *Pendekeza ujumbe (Msaidizi)...* | Dirisha la Commit la programu-jalizi ya git, menyu ya `Git` | Hutuma kilichowekwa stage (`git diff --cached`) na huweka ujumbe anaoandika Claude kwenye mstari wa ujumbe. Uhariri kabla ya kufanya commit |

Majibu ya *Eleza* na *Fupisha* ni kurasa za Markdown zinazohifadhiwa katika folda ya kache ya Navigator, kwa hiyo
unaweza kuzifungua tena kutoka `Historia ya kutazama faili`.

## Kinachotumwa

- *Eleza* na *Fupisha*: jina la faili na maandishi yake. Kwa faili kubwa kuliko kikomo kilicho katika mipangilio
  (256 KiB mwanzoni) unaulizwa: unaweza kutuma sehemu yake ya kwanza au kutotuma chochote. Faili za binary hazitumwi.
- *Amri kutoka kwa maelezo*: ulichoandika, njia ya folda ya paneli inayotumika, jina la ganda lako na la mfumo wako wa
  uendeshaji. Hakuna majina ya faili wala maudhui ya faili.
- *Pendekeza ujumbe*: mabadiliko yaliyowekwa stage, hadi kikomo hicho hicho.

Ombi la kwanza la kila kipindi cha Navigator huuliza kabla ya kutuma, likitaja kinachotumwa na modeli. Hakuna
kinachotumwa Navigator inapoanza, folda inapoorodheshwa, au unapotazama faili.

Modeli inapokataa kujibu, unaambiwa hivyo. Kwa Opus na Sonnet, ombi hubeba mbadala wa upande wa seva wa Anthropic:
ikiwa modeli moja inakataa kwa sababu za usalama, nyingine ambayo Anthropic huchagua hujibu badala yake, ndani ya ombi
hilo hilo.

## Mipangilio

`Chaguo > Mipangilio > Msaidizi`:

| Mpangilio | Inafanya nini |
|---|---|
| *Modeli* | Claude Opus 5.5 (yenye uwezo mkubwa zaidi, mwanzoni), Sonnet 5.5 (ya haraka zaidi, nusu ya bei) au Haiku 5.5 (ya haraka kuliko zote na ya bei nafuu kuliko zote) |
| *Jitihada* | Kiasi ambacho modeli hufikiri kabla ya kujibu. *Wastani* mwanzoni; *Juu* ni polepole zaidi na hugharimu zaidi, *Chini* ni haraka zaidi |
| *Kiwango cha faili kutumwa* | Kikomo kwa KiB ambacho faili inayokizidi huulizwa |
| *Uliza kabla ya ombi la kwanza la kipindi* | Kikiwa kimezimwa, hakuna kinachoulizwa isipokuwa faili ikiwa kubwa mno |
| *Ufunguo wa API...* | Huweka ufunguo, unaohifadhiwa kwenye keyring ya eneo-kazi wakati *Hifadhi kwenye keyring* imetiwa alama, vinginevyo katika `navigator.ini` kama maandishi wazi. Ufunguo mtupu huuondoa. Mstari ulio kando yake unasema ufunguo unaotumika unatoka wapi |
