# Kushiriki wavuti

Programu-jalizi ya kushiriki kwenye wavuti hutuma faili kwa simu, kompyuta kibao au kompyuta nyingine kwenye mtandao
uleule, bila nyaya, wingu wala programu: Navigator hutoa faili kwenye ukurasa wa wavuti wa muda, na kifaa kingine
huufungua kwa kuchanganua msimbo wa QR.

## Kushiriki

Chagua faili (na folda) kisha chagua `Vifaa > Programu-jalizi > Shiriki kwenye wavuti...`, au
*Shiriki kwenye mtandao...* katika menyu ya kubofya kulia (chini ya *Programu-jalizi*). Dirisha hufunguka likiwa na:

- msimbo wa QR: uchanganue kwa kamera ya simu ili kufungua ukurasa;
- anwani, ya kuandika katika kivinjari cha kompyuta nyingine (*Nakili anwani* huiweka kwenye ubao wa kunakili);
- mara ngapi kitu kimepakuliwa, kwenye kichwa na kando ya anwani.

Ukurasa huorodhesha kinachoshirikiwa: kila faili la kupakua, kila folda kama zip ya kilichomo ndani yake, na, kukiwa
na zaidi ya kimoja, vyote kama zip moja. Funga dirisha, au bonyeza *Acha kushiriki*, ili kumaliza kushiriki; pia
huisha Navigator inapofungwa. Unaweza kuendelea kufanya kazi katika Navigator wakati inashiriki.

## Unachopaswa kujua kuhusu usalama

- Anwani ina msimbo wa nasibu. Kifaa kisicho nao — au chenye msimbo usio sahihi — hupata *not found*, na hakuna
  kingine chochote kinachotolewa kamwe: ni kile ulichochagua tu, kamwe si faili nyingine za kompyuta. Kiungo ndani ya
  folda inayoshirikiwa kinachoelekeza nje yake huachwa nje ya zip yake.
- Kushiriki ni kwenye mtandao wa ndani tu, na hudumu tu wakati dirisha lake liko wazi.
- Ukurasa ni HTTP ya kawaida, si HTTPS: mtu yeyote kwenye mtandao uleule anayeona anwani anaweza kuchukua faili.
  Itumie kwenye mtandao unaouamini (nyumbani, si kwenye Wi-Fi ya mgahawa).
- Ngome (firewall) kwenye kompyuta hii inaweza kuzuia vifaa vingine: ruhusu mlango unaoonyeshwa kwenye anwani, au weka
  mlango usiobadilika (hapa chini) na uruhusu huo.

## Kupokea faili

`allow_upload` ikiwa imewashwa, ukurasa pia una *Send files here* ("Tuma faili hapa"): faili zinazotumwa kutoka kwenye
simu huingia kwenye folda ya paneli, kwa majina yao wenyewe (zikiwa na nambari ikiwa jina limeshatumika), kila moja
isiyozidi kikomo. Imezimwa mwanzoni.

## Mipangilio

Katika `navigator.ini`, chini ya `[plugin_share]`:

| Mpangilio | Kinachofanya |
|---|---|
| `allow_upload` | Ukurasa hupokea faili zinazotumwa kwake (imezimwa mwanzoni) |
| `max_upload_mib` | Faili kubwa zaidi linaloweza kutumwa, kwa MiB (2048) |
| `address` | Anwani ya kushiriki; ikiwa tupu, anwani ya kompyuta hii kwenye mtandao wa ndani |
| `port` | Mlango; 0 (mwanzoni), wowote ulio huru |

Msimbo wa QR unahitaji kifurushi cha Python `segno`; bila hicho dirisha huonyesha anwani pekee.
