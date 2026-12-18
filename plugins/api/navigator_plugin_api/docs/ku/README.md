# Klîentê API

![Daxwazek di klîentê API de: rêbaz û URL, jîngeh, rûpelên daxwazê, û JSONa ku vegeriya](shots/api-request.svg)

Klîentê API daxwazên HTTP dişîne û ya ku vedigere nîşan dide, wek Postman û Bruno dikin. Ew daxwazan wek Bruno diparêze: **berhevok** peldankek e ku pelê `bruno.json` tê de ye, û her daxwaz pelekî nivîsê yê `.bru` e tê de, ji ber vê yekê berhevok dikare di panelekê de were gerandin, di git de were parastin û di Bruno de jî were vekirin.

`Enter` li ser pelê `.bru` daxwazê di paceya wê de vedike. Yên din di *Amûr > Pêvek > Klîentê API* de ne:

| Tomar | Çi dike |
|---|---|
| *Daxwaza nû...* | Daxwazek di peldanka panelê de, ku navê wê di qutiyekê de tê dayîn. Peldanka ku di tu berhevokê de nîne dibe berhevok |
| *cURL îthal bike...* | Fermaneke `curl`, tê pêvekirin û wek daxwazeke nû vedibe |
| *Postman îthal bike...* | Berhevokeke Postman (v2.1) di peldankeke nû ya di peldanka panelê de dibe berhevok |
| *OpenAPI îthal bike...* | Belgeyeke OpenAPI 3 (JSON an YAML) dibe berhevok: ji bo her operasyonê daxwazek, ji bo her etîketê peldankek, ji bo her pêşkêşkarê jîngehek |
| *Jîngeh...* | Jîngehên berhevoka ku panel tê de ye |
| *Dîrok...* | Ya ku hatiye şandin, ya herî nû pêşî |

## Paceya daxwazê

Rêza jorîn rêbaz, URL û *Şîne* digire; rêza binê wê, ew **jîngeh** ku `{{variables}}` yên daxwazê jê têne tijîkirin. Di bin wan de rûpelên daxwazê ne:

- *Parametre*: query. Ew li dû URLê diçe, û URL li dû wê.
- *Sernivîs*: sernivîsên daxwazê bi xwe. Yên peldankên wê û yên berhevokê (`folder.bru`, `collection.bru`) dema tê şandin lê têne zêdekirin, û yên daxwazê bi xwe bi ser dikevin.
- *Laş*: cureyê wî -- tune, JSON, nivîs, XML, formeke URL-encoded an formeke multipart -- û nivîsa wî, di edîtorê de, an qadên wî. Qadeke multipart ku nirxa wê `@file(path)` be, wî pelî dişîne.
- *Rastandin*: tune, *inherit* (ya peldankê an ya berhevokê), Basic, Bearer, mifteyeke API di sernivîsekê de an di queryê de, an OAuth2 client credentials, ku tokena wê carekê tê girtin û heta ku dema wê biqede tê parastin.
- *Guherbar*: guherbarên daxwazê bi xwe.

Li ser rûpelekê ya rêzan, `Ins` yekê zêde dike, `Enter` wê diguherîne, `Del` wê jê dibe û `Space` wê di navbera tê şandin û tê parastin lê nayê şandin de diguherîne, wek bişkojkên li kêleka lîsteyê dikin.

Di bin rûpelan de ya ku vegeriya ye: rewş, dema ku girt û mezinahî, paşê laş -- JSON bi vekişandin û reng, Markdown û HTML wek ku `F3` wan nîşan dide -- û sernivîs. Guherbarek ku tiştek wê saz nake li kêleka jîngehê tê navandin, û wek ku hatiye nivîsandin tê şandin.

| Bişkojk | Çi dike |
|---|---|
| `Ctrl+Enter` | Daxwazê dişîne. *Daxwaz > Rawestîne* wê radiwestîne |
| `F2` | Daxwazê di pelê wê yê `.bru` de tomar dike. Daxwaza ku qet nehatiye tomarkirin navekî dipirse |
| `F3` | Laşê bersivê di paceyeke nîşanderê de |
| `Shift+F3` | Laşekî JSON wek dara daneyan a `F3` |
| `Shift+F2` | Laşê bersivê di pelekî de tomar dike |

*Daxwaz > Wekî cURL kopî bike* daxwazê wek fermaneke `curl` datîne ser panoyê, bi guherbarên wê tijîkirî û rastandina wê lê zêdekirî. Tomarkirin tiştên ku pace nîşan nade diparêze: berhevokeke ku di Bruno de hatiye çêkirin skrîpt û testên xwe diparêze, yên ku klîentê API wan naxebitîne.

## Guherbar û jîngeh

`{{name}}` di URLê, sernivîsekê, qadekê an laşê de dema daxwaz tê şandin tê tijîkirin, ji ya yekem a van ku wê saz dike: guherbarên daxwazê bi xwe, yên peldankên wê (ya herî nêzîk pêşî), jîngeha hilbijartî, paşê yên berhevokê bi xwe. `{{process.env.NAME}}` pelê `.env` ê li kêleka `bruno.json` dixwîne, paşê jîngeha Navigator bi xwe.

*Jîngeh...* jîngehên berhevokê (`environments/NAME.bru`) û guherbarên her yekê lîste dike. Guherbareke ku wek *Nepenî* hatiye nîşankirin nirxa xwe di kilîtdanka sermaseyê de diparêze, qet ne di pelê de: pel tenê navê wê dide, ji ber vê yekê berhevok dikare bêyî şîfre û tokenên xwe were parvekirin. Bêyî kilîtdankê, nirxa nepeniyê bi heman navî têxe pelê `.env`.

## Dîrok

Her daxwaza ku hatiye şandin bi ya ku vegeriya re tê parastin. *Dîrok...* wan lîste dike; parzûn rêzên ku tiştê di wê de hatiye nivîsandin digirin dihêle. `Enter` daxwazekê wek ku hatiye şandin vedike, netomarkirî, bi bersiva wê re nîşandayî; `F3` bersivê nîşan dide; `Del` tomarê jê dibe. *Dîrokê paqij bike*, li ser rûpela *Destpêk* a *Vebijark > Mîheng*, wê di her destpêkê de vala dike, wek ku dîrokên Navigator bi xwe jî vala dike.

## Di panelan de

Stûna *Rêbaz*, dema di *Rêkxistina stûnan* de hatiye nîşankirin, rêbaza her daxwazê li kêleka navê wê nîşan dide. Klîka rastê li ser pelekî `.bru` *Di klîentê API de veke* û *Wekî cURL kopî bike* pêşkêş dike, daxwaz wek ku hatiye nivîsandin.

## Mîheng

*Vebijark > Mîheng > Klîentê API* mohlet, gelo beralîkirin têne şopandin û sertîfîka têne kontrolkirin, laşê herî mezin ê tê xwendin, dîrok çend daxwazan diparêze, û gelo `Enter` li ser pelekî `.bru` wî li vir vedike, digire. Pêvek `httpx` hewce dike; bêyî wê tiştek nayê şandin, û paceya daxwazê dibêje çi divê were sazkirin.
