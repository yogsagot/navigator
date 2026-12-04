# Mahali pengine zaidi ya diski

Paneli inaweza kuonyesha zaidi ya folda za diski yako. Popote ilipo, faili hutazamwa, huhaririwa, hunakiliwa
na hufutwa kwa njia ile ile.

## Majalada

`Enter` kwenye jalada, kama faili ya zip au tar, huingia ndani yake kana kwamba ni folda. Nakili faili kutoka
ndani yake, au kuziweka ndani yake, kwa `F5`. [Majalada](archives.md) inaeleza kuunda na kutoa.

## Seva, kontena na vifaa

*Vifaa > Kiungo* hufungua paneli kwenye mashine au huduma nyingine. Kila kipengee hubakiza orodha ya
miunganisho uliyofanya, ili uunganishe tena; [Miunganisho](connections.md) inaeleza kisanduku chake.

| Kipengee | Kinafikia nini |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | Seva kupitia SSH |
| *FTP* | Seva ya FTP au FTPS |
| *SMB* | Sehemu inayoshirikiwa ya Windows |
| *S3* | Ndoo katika S3 au huduma inayooana nayo |
| *Kontena la Docker*, *Kontena la Podman* | Faili zilizo ndani ya kontena linaloendeshwa |
| *Kifaa cha Android* | Simu au kompyuta kibao, kupitia `adb` |
| *Rimoti ya rclone* | Rimoti yoyote iliyowekwa katika `rclone`, kama Google Drive au Dropbox |
| *Kiungo cha GVfs/KIO* | Chochote ambacho eneo-kazi linaweza kufikia, kama simu kupitia MTP au seva ya WebDAV |

Kipengee huonyeshwa kwa kijivu wakati programu inayohitaji haijasakinishwa; kidokezo chake hutaja programu
hiyo.

Unaweza pia kuandika anwani mahali ambapo folda inaulizwa, kama `sftp://user@host/dir` au
`smb://host/share`.

*Vifaa > Ganda la mbali* hufungua ganda kwenye seva, ndani ya kontena au kwenye kifaa. *Vifaa >
Tenganisha*, `Alt+H`, hufunga muunganisho; paneli iliyokuwa ikiuonyesha hurudi kwenye diski.

## Volyumu

*Diski > Volyumu* huorodhesha diski na vyombo vinavyoondolewa, na huvipachika, huviondoa na kuvitoa.

![Dirisha la Volyumu: volyumu tatu zenye aina yake, jinsi zilivyojaa, na nafasi tupu na ukubwa wake](shots/volumes.svg)

### Picha za diski

`Enter` kwenye picha ya diski, faili ya `.iso` au `.img`, au *Diski > Weka picha ya diski* kielekezi kikiwa
juu yake, huiweka kwa kusoma tu na kuifungua kwenye paneli. *Diski > Ondoa picha ya diski*, ndani ya picha au
juu yake, huiondoa tena na kurudisha paneli zilizokuwa ndani yake kwenye faili ya picha. Hii inahitaji
udisks2, ambayo kompyuta nyingi za eneo-kazi huiendesha; *ENTER huweka picha za diski* kwenye ukurasa wa
[Paneli za faili](settings.md#paneli-za-faili) wa mipangilio huzima sehemu ya `Enter`.

## Pipa la taka

![Pipa la taka kwenye paneli: folda moja na faili nne zilizofutwa, na ile iliyo chini ya kielekezi ilitoka wapi na ilifutwa lini](shots/trash.svg)

`F8` huhamisha faili zilizo kwenye diski kwenye Pipa la taka badala ya kuzifuta wakati *F8 huhamisha kwa Pipa
la taka* imeteuliwa kwenye ukurasa wa [Paneli za faili](settings.md#paneli-za-faili) wa mipangilio. Kisanduku cha
[Futa](file-operations.md#kufuta) kisha huwa na *Hamisha kwenye Pipa la taka* imeteuliwa; ondoa uteuzi ili
kufuta faili kabisa. [Tendua](file-operations.md#tendua), `Ctrl+Z`, hurudisha uhamisho wa mwisho kwenye Pipa la
taka.

*Diski > Pipa la taka*, au kubofya mara mbili kwenye pipa la taka, huonyesha faili zilizo kwenye Pipa la taka
kwenye paneli inayotumika. Mstari ulio chini ya paneli unasema faili iliyo chini ya kielekezi ilitoka wapi na
ilifutwa lini.

- *Faili > Rejesha kutoka Pipa la taka* huzirudisha faili zilizochaguliwa mahali zilipotoka.
- `F8` hapo huzifuta kabisa.
- `F5` huzinakili nje, kama kutoka folda yoyote.

*Diski > Mwaga Pipa la taka* hufuta kila kitu kwenye Pipa la taka kabisa, baada ya kuuliza.

## Alamisho

`Alt+F1` na `Alt+F2` hufungua orodha ya folda zenye alamisho kwa paneli ya kushoto na ya kulia, na `Alt+C`
kwa inayotumika. [Alamisho](bookmarks.md) ina vitufe vya orodha.
