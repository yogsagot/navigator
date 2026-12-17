# Kontena na Android

Programu-jalizi ya Containers and Android hufungua faili zilizo ndani ya kontena la Docker au Podman linaloendeshwa,
au kwenye simu au kompyuta kibao ya Android, kwenye paneli: zivinjari, zionyeshe na uzihariri, na unakili faili
kuingia na kutoka kwa `F5`. Pia hufungua ganda huko. Kila hatua huendesha amri: `docker exec`, `podman exec` au
`adb shell`, kwa hivyo amri hiyo lazima iwe imesakinishwa. Kipengee ambacho amri yake inakosekana huwa kijivu, na
kidokezo chake husema nini cha kusakinisha.

## Kufungua kontena au kifaa

`Vifaa > Kiungo > Kontena la Docker...`, *Kontena la Podman...* au *Kifaa cha Android (adb)...* (pia chini ya
*Kiungo* katika orodha ya `Alt+F1`/`Alt+F2`) hufungua kidhibiti cha viungo kama cha itifaki nyingine. Chini ya viungo
vyako vilivyohifadhiwa huorodhesha kilichopo sasa: kontena zinazoendeshwa pamoja na picha zake, au vifaa
vilivyounganishwa pamoja na miundo yake. Chagua kimoja na bonyeza *Unganisha*. `Ctrl+R` husoma orodha tena, na *Mpya*
huweka kilichochaguliwa kama kiungo kilichohifadhiwa.

| Mstari | Ni nini |
|---|---|
| *Kontena* | Jina au ID ya kontena |
| *Mtumiaji* | Uendeshe kama nani ndani ya kontena (`exec -u`). Tupu ni mtumiaji wa kontena lenyewe |
| *Nambari tambulishi* | Nambari tambulishi ya kifaa, kama `adb devices` inavyoiorodhesha. Kifaa kilicho kwenye mtandao kina pia poti yake |
| *Folda* | Paneli inaanzia wapi. Tupu ni folda ya kazi ya kontena, au `/sdcard` kwenye kifaa |

Kutoka kwenye mstari wa amri: `nav docker://web/srv`, `nav podman://box/`, au `nav adb://R58M123ABC/sdcard/DCIM`.

Kifaa lazima kiwe na utatuzi wa USB umewashwa na kuruhusiwa kwa kompyuta hii. Kifaa ambacho bado hakijaruhusu
huorodheshwa kama *unauthorized*; ruhusu kwenye kifaa, kisha jaribu tena.

## Kinachofanya kazi

Kuonyesha, kuhariri, kunakili kuingia na kutoka, kuunda folda, kubadilisha majina, kufuta, sifa na viungo vyote
hufanya kazi, kama kwenye seva. Kontena linahitaji ganda (`sh`) na zana za kawaida (`ls`, `stat`, `cat`) ili faili
zake zisomwe; kontena lililojengwa bila hizo haliwezi kufunguliwa, na Navigator husema hivyo. Kontena linalosimama
likiwa linaonyeshwa hufunga muunganisho, na paneli hurudi kwenye diski.

## Ganda huko

`Vifaa > Ganda la mbali > Kontena la Docker...`, *Kontena la Podman...* au *Kifaa cha Android (adb)...* huchagua mahali
katika kidhibiti hicho hicho cha viungo na kufungua ganda huko kwenye dirisha: `docker exec -it` pamoja na ganda la
kuingia la mtumiaji, au `adb shell`, katika folda iliyochaguliwa. Dirisha hufungwa ganda linapoisha, na hubaki amri
yenyewe ikishindwa, ili uweze kusoma sababu.
