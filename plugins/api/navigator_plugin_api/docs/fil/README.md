# API client

![Isang kahilingan sa API client: ang method at URL, ang environment, ang mga pahina ng kahilingan, at ang JSON na ibinalik](shots/api-request.svg)

Nagpapadala ang API client ng mga HTTP request at ipinapakita kung ano ang bumalik, gaya ng Postman at Bruno. Iniimbak
nito ang mga kahilingan sa paraan ng Bruno: ang isang **collection** ay folder na may file na `bruno.json`, at ang bawat
kahilingan ay isang text file na `.bru` sa loob nito, kaya ang isang collection ay maba-browse sa panel, maitatago sa
git at mabubuksan din sa Bruno.

Ang `Enter` sa isang `.bru` file ay nagbubukas ng kahilingan sa window nito. Nasa *Mga Utility > Mga plugin > API client*
ang iba pa:

| Entry | Ano ang ginagawa nito |
|---|---|
| *Bagong kahilingan...* | Isang kahilingan sa direktoryo ng panel, pinangalanan sa isang kahon. Ang direktoryong wala sa anumang collection ay ginagawang collection |
| *I-import ang cURL...* | Isang `curl` command na idinikit, binuksan bilang bagong kahilingan |
| *I-import ang Postman...* | Isang Postman collection (v2.1) na ginawang collection sa isang bagong folder ng direktoryo ng panel |
| *I-import ang OpenAPI...* | Isang OpenAPI 3 na dokumento (JSON o YAML) na ginawang collection: isang kahilingan para sa bawat operasyon, isang folder para sa bawat tag, isang environment para sa bawat server |
| *Mga environment...* | Ang mga environment ng collection na kinaroroonan ng panel |
| *Kasaysayan...* | Ang naipadala na, pinakabago ang una |

## Ang window ng kahilingan

Nasa itaas na linya ang method, ang URL at *Ipadala*; sa linya sa ilalim nito, ang **environment** na pinagkukunan ng
mga `{{variables}}` ng kahilingan. Sa ilalim ng mga iyon ang mga pahina ng kahilingan:

- *Mga param*: ang query. Sumusunod ito sa URL, at sumusunod dito ang URL.
- *Mga header*: ang sariling mga header ng kahilingan. Ang sa mga folder nito at sa collection (`folder.bru`,
  `collection.bru`) ay idinadagdag kapag ipinadala, at nananaig ang sariling header ng kahilingan.
- *Body*: ang uri nito -- wala, JSON, text, XML, URL-encoded na form o multipart na form -- at ang teksto nito, sa
  editor, o ang mga field nito. Ang multipart field na ang halaga ay `@file(path)` ay nagpapadala ng file na iyon.
- *Auth*: wala, *inherit* (ang sa folder o sa collection), Basic, Bearer, isang API key sa header o sa query, o OAuth2
  client credentials, na ang token ay kinukuha nang isang beses at itinatago hanggang mag-expire.
- *Mga variable*: ang sariling mga variable ng kahilingan.

Sa isang pahina ng mga linya, nagdaragdag ang `Ins` ng isa, ine-edit ito ng `Enter`, binubura ito ng `Del` at
pinagpapalit ito ng `Space` sa pagitan ng ipinapadala at itinatago pero hindi ipinapadala, gaya ng mga button sa tabi
ng listahan.

Sa ilalim ng mga pahina ang bumalik: ang status, ang tagal at ang laki, pagkatapos ang body -- naka-indent at may kulay
ang JSON, ang Markdown at HTML ay ipinapakita gaya ng pagpapakita ng `F3` -- at ang mga header. Ang variable na walang
nagtatakda ay pinapangalanan sa tabi ng environment, at ipinapadala gaya ng pagkakasulat.

| Key | Ano ang ginagawa nito |
|---|---|
| `Ctrl+Enter` | Ipadala ang kahilingan. Pinahihinto ito ng *Kahilingan > Ihinto* |
| `F2` | I-save ang kahilingan sa `.bru` file nito. Ang kahilingang hindi pa na-save ay nagtatanong ng pangalan |
| `F3` | Ang body ng response sa isang viewer window |
| `Shift+F3` | Ang JSON na body bilang data tree ng `F3` |
| `Shift+F2` | I-save ang body ng response sa isang file |

Inilalagay ng *Kahilingan > Kopyahin bilang cURL* ang kahilingan sa clipboard bilang `curl` command, nakapuno ang mga
variable nito at nakadagdag ang auth nito. Iniingatan ng pag-save ang hindi ipinapakita ng window: ang collection na
ginawa sa Bruno ay nananatili ang mga script at test nito, na hindi pinapatakbo ng API client.

## Mga variable at environment

Ang `{{name}}` sa URL, sa header, sa field o sa body ay pinupunan kapag ipinadala ang kahilingan, mula sa una sa mga ito
na nagtatakda nito: ang sariling mga variable ng kahilingan, ang sa mga folder nito (pinakamalapit ang una), ang napiling
environment, pagkatapos ang sa collection mismo. Binabasa ng `{{process.env.NAME}}` ang `.env` file sa tabi ng
`bruno.json`, pagkatapos ang sariling environment ng Navigator.

Inililista ng *Mga environment...* ang mga environment ng collection (`environments/NAME.bru`) at ang mga variable ng
bawat isa. Ang variable na may markang *Lihim* ay itinatago ang halaga nito sa keyring ng desktop, hindi kailanman sa
file: pangalan lang nito ang nasa file, kaya maibabahagi ang collection nang wala ang mga password at token nito. Kung
walang keyring, ilagay ang halaga ng lihim sa `.env` file sa ilalim ng parehong pangalan.

## Kasaysayan

Itinatago ang bawat ipinadalang kahilingan kasama ang natanggap nito. Inililista ang mga ito ng *Kasaysayan...*; ang
filter ay nag-iiwan lang ng mga linyang may laman ng itinype dito. Binubuksan ng `Enter` ang kahilingan gaya noong
ipinadala ito, hindi naka-save, kasama ang sagot nito; ipinapakita ng `F3` ang sagot; binubura ng `Del` ang entry.
Ang *I-clear ang History*, sa pahinang *Pagsisimula* ng *Mga opsyon > Mga Setting*, ay nag-aalis ng laman nito sa bawat
pagsisimula, gaya ng ginagawa nito sa sariling mga history ng Navigator.

## Sa mga panel

Ang column na *Method*, kapag naka-tsek sa *Ayos ng mga Column*, ay nagpapakita ng method ng bawat kahilingan sa tabi
ng pangalan nito. Ang right click sa isang `.bru` file ay nag-aalok ng *Buksan sa API client* at *Kopyahin bilang
cURL*, ang kahilingan gaya ng pagkakasulat.

## Mga setting

Nasa *Mga opsyon > Mga Setting > API client* ang timeout, kung susundan ang mga redirect at susuriin ang mga
certificate, ang pinakamalaking body na babasahin, kung ilang kahilingan ang itatago ng kasaysayan, at kung binubuksan
dito ng `Enter` sa isang `.bru` file ito.
Kailangan ng plugin ang `httpx`; kung wala ito walang naipapadala, at sinasabi ng window ng kahilingan kung ano ang i-install.
