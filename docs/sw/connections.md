# Miunganisho

Jinsi paneli inavyowekwa kwenye seva, na jinsi miunganisho unayoitumia inavyohifadhiwa. Kila aina ya mahali ni
nini, na njia nyingine za kufikia pamoja, ziko kwenye [Mahali pengine kuliko diski](drives.md).

## Kidhibiti cha viungo

Kila kipengee cha *Vifaa > Kiungo*, kama *SSH (SFTP)* (`Alt+F11`), hufungua miunganisho iliyohifadhiwa kwa
itifaki hiyo upande wa kushoto na mistari ya muunganisho mmoja upande wa kulia.

![Kisanduku cha kiungo cha SSH: miunganisho mitatu iliyohifadhiwa upande wa kushoto, jina, mpangishi, mtumiaji, poti na folda ya wa kwanza upande wa kulia](shots/link-manager.svg)

- Kisanduku hufunguka na mistari tupu. Ijaze na bonyeza *Unganisha* kwa muunganisho ambao haujahifadhiwa.
- Chagua muunganisho chini ya *Vilivyohifadhiwa* ili kuuweka kwenye mistari. Kubofya mara mbili huunganisha
  nao.
- *Mpya* hutengeneza muunganisho uliohifadhiwa, kwa jina unaloweza kuliandikia juu. *Hifadhi* huweka ulichobadilisha;
  muunganisho uliobadilishwa huwekwa alama `*`, na kuuacha huuliza kama kuhifadhi. *Futa* huuondoa muunganisho.
- *Unganisha* hupeleka paneli inayotumika huko. Kutoka *Vifaa > Ganda la mbali* hufungua ganda kwenye dirisha
  badala yake.

Mistari ni ile ya [muunganisho](#muunganisho). Kila mmoja hukumbuka ulichokuwa nacho hapo awali; `Down` kwenye
mstari hufungua historia yake.

Kidhibiti cha SSH kina vingine vitatu:

- *Chaguo za ssh* hupitishwa kwa `ssh` wakati ganda la mbali linapofunguliwa.
- *Usambazaji* huweka [usambazaji wa poti](#usambazaji-wa-poti) wa muunganisho.
- *Nakili ufunguo...* huweka mojawapo ya funguo zako za umma kwenye seva, ili miunganisho ya baadaye isihitaji
  nenosiri.

*Sanidi* ya kidhibiti cha rclone huendesha `rclone config` ili kuweka remote.

## Muunganisho

![Kisanduku cha kiungo cha SSH kilichojazwa: mpangishi, mtumiaji, poti, folda na jina, na Weka katika orodha ya Viungo](shots/connect.svg)

| Mstari | Ni nini |
|---|---|
| *Mpangishi* | Jina au anwani ya seva. Kwa SSH, jina la `Host` kutoka `~/.ssh/config` hufanya kazi, na kile ambacho faili inasema hujaza mtumiaji na poti zilizoachwa tupu |
| *Mtumiaji* | Mtumiaji wa kuunganisha kama yeye |
| *Poti* | Poti, wakati si ile ya kawaida ya itifaki |
| *Folda* | Mahali paneli inapoanzia kwenye seva |
| *Jina* | Jina ambalo muunganisho huhifadhiwa chini yake |

Mistari hutofautiana kidogo kati ya itifaki: muunganisho wa FTP una *Simba kwa TLS*, ambayo huufanya FTPS, na mahali
pa GVfs/KIO pana *Jina* na *URI* tu.

*Weka katika orodha ya Viungo* huhifadhi muunganisho chini ya jina lake, ili kuunganisha tena kwa hatua moja.

## Nenosiri na kaulisiri

Nenosiri la seva, au kaulisiri ya ufunguo wa kibinafsi, huulizwa muunganisho unapohitaji. *Hifadhi katika keyring*
hulikumbuka kwenye keyring ya eneo-kazi, kwa hiyo halioulizwi tena. Huonyeshwa tu mahali penye keyring ya
kuliweka.

## Ufunguo wa mpangishi usiojulikana

Mara ya kwanza unapounganisha kwenye seva ya SSH, ufunguo wake wa mpangishi hauko kwenye `~/.ssh/known_hosts`, na
unaulizwa kama kuendelea, kama `ssh` inavyouliza.

![Swali la Mpangishi wa SSH asiyejulikana: mpangishi, aina ya ufunguo wake na alama ya kidole, na vitufe vya Kubali, Hifadhi na Ghairi](shots/host-key.svg)

- *Kubali* huuamini ufunguo kwa muunganisho huu tu.
- *Hifadhi* pia huuandika kwenye `~/.ssh/known_hosts`, ili usiulizwe tena.
- *Ghairi* haiunganishi.

Linganisha alama ya kidole inayoonyeshwa na ile uliyopata kutoka kwa msimamizi wa seva kabla ya kukubali.

## Usambazaji wa poti

*Usambazaji* kwenye kidhibiti cha SSH huorodhesha usambazaji wa poti wa muunganisho. *Ongeza*, *Hariri* na *Futa*
hubadilisha orodha, ambayo huhifadhiwa pamoja na muunganisho unapohifadhi.

![Kisanduku cha Usambazaji wa poti: usambazaji mbili wa ndani, wa mbali mmoja na wa badilika wa SOCKS mmoja, wenye Ongeza, Hariri na Futa](shots/port-forwards.svg)

| Aina | Inachofanya |
|---|---|
| *Wa ndani (-L)* | Poti kwenye mashine hii huelekea lengo, linalofikiwa kutoka kwenye seva |
| *Wa mbali (-R)* | Poti kwenye seva huelekea lengo, linalofikiwa kutoka kwenye mashine hii |
| *Badilika, SOCKS (-D)* | Poti kwenye mashine hii ni proksi ya SOCKS kupitia seva |

*Anwani kusikiliza* na *Poti ya kusikiliza* ni upande unaosubiri miunganisho, na *Mpangishi lengwa* na *Poti
lengwa* ni mahali inapotumwa. Usambazaji wa badilika hauna lengo.

## Viungo vilivyohifadhiwa

*Vifaa > Viungo vilivyohifadhiwa* huorodhesha miunganisho iliyohifadhiwa ya kila itifaki katika kisanduku kimoja.
*Unganisha* hufungua ule ulio chini ya kielekezi, *Hariri* huubadilisha, *Ongeza* hutengeneza mpya na *Futa*
huuondoa. Mabadiliko huhifadhiwa unapotoka kwa *Sawa*.

![Kisanduku cha Viungo vilivyohifadhiwa: miunganisho mitano kupitia SFTP, FTP, SMB na S3, kila mmoja ukiwa na jina, itifaki na seva yake](shots/saved-links.svg)

*Vifaa > Tenganisha*, `Alt+H`, hufunga muunganisho; paneli iliyokuwa ikiuonyesha hurudi kwenye diski.
