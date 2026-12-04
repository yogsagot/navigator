# Mga koneksyon

Kung paano inilalagay ang panel sa isang server, at kung paano iniingatan ang mga koneksyong ginagamit mo. Ang
bawat uri ng lugar, at ang iba pang paraan para marating ang isa, ay nasa [Mga lugar na hindi disk](drives.md).

## Ang link manager

Ang bawat entry ng *Mga Utility > Link*, gaya ng *SSH (SFTP)* (`Alt+F11`), ay nagbubukas ng mga koneksyong iniingatan
para sa protocol na iyon sa kaliwa at ng mga linya ng isang koneksyon sa kanan.

![Ang SSH link box: tatlong naka-save na koneksyon sa kaliwa, ang pangalan, host, login, port at direktoryo ng una sa kanan](shots/link-manager.svg)

- Walang laman ang mga linya kapag bumukas ang box. Punan ang mga ito at pindutin ang *Kumonekta* para sa
  koneksyong hindi iniingatan.
- Pumili ng koneksyon sa ilalim ng *Nai-save* para ilagay ito sa mga linya. Kumokonekta rito ang double click.
- Gumagawa ang *Bago* ng iniingatang koneksyon, sa pangalang maaari mong tapatan ng type. Iniingatan ng *I-save* ang
  binago mo; may markang `*` ang binagong koneksyon, at nagtatanong kung ise-save kapag umalis dito. Inaalis ng
  *Burahin* ang koneksyon.
- Ipinapadala ng *Kumonekta* ang aktibong panel doon. Mula sa *Mga Utility > Remote shell*, nagbubukas ito ng shell
  sa isang window.

Ang mga linya ay yaong sa [isang koneksyon](#isang-koneksyon). Natatandaan ng bawat isa ang laman nito dati; binubuksan
ng `Down` sa isang linya ang kasaysayan nito.

Tatlo pa ang nasa SSH manager:

- Ang *Opsyon ng ssh* ay ipinapasa sa `ssh` kapag nagbukas ng remote shell.
- Itinatakda ng *Mga forward* ang mga [port forward](#mga-port-forward) ng koneksyon.
- Inilalagay ng *Kopyahin ang key* ang isa sa mga pampublikong key mo sa server, para hindi na kailanganin ng
  password ng mga susunod na koneksyon.

Pinapatakbo ng *Configure* ng rclone manager ang `rclone config` para i-set up ang mga remote.

## Isang koneksyon

![Ang SSH link box na may laman: host, login, port, direktoryo at pangalan, at Keep in the Link list](shots/connect.svg)

| Linya | Ang ibig sabihin |
|---|---|
| *Host* | Ang pangalan o address ng server. Para sa SSH, gumagana ang pangalang `Host` mula sa `~/.ssh/config`, at pinupunan ng sinasabi ng file ang login at port na iniwang walang laman |
| *Login* | Ang user na ikokonekta |
| *Port* | Ang port, kapag hindi ito ang karaniwan ng protocol |
| *Direktoryo* | Kung saan nagsisimula ang panel sa server |
| *Pangalan* | Ang pangalang pag-iingatan ng koneksyon |

Bahagyang nagkakaiba ang mga linya sa pagitan ng mga protocol: ang koneksyon sa FTP ay may *I-encrypt gamit ang TLS*,
na ginagawa itong FTPS, at ang lugar na GVfs/KIO ay may *Pangalan* at *URI* lamang.

Iniingatan ng *Ingatan sa listahan ng Link* ang koneksyon sa pangalan nito, para makakonekta muli sa isang hakbang.

## Mga password at passphrase

Hinihingi ang password ng server, o ang passphrase ng pribadong key, kapag kailangan ito ng koneksyon. Tinatandaan
ito ng *I-save sa keyring* sa keyring ng desktop, kaya hindi na ito itatanong muli. Ipinapakita lamang ito kung may
keyring na mapag-iingatan.

## Hindi kilalang host key

Sa unang pagkonekta mo sa SSH server, wala pa ang host key nito sa `~/.ssh/known_hosts`, at tatanungin ka kung
magpapatuloy, gaya ng pagtatanong ng `ssh`.

![Ang tanong na Unknown SSH host: ang host, ang uri ng key at fingerprint nito, at ang mga button na Accept, Save at Cancel](shots/host-key.svg)

- Pinagkakatiwalaan ng *Tanggapin* ang key para sa koneksyong ito lamang.
- Isinusulat din ito ng *I-save* sa `~/.ssh/known_hosts`, kaya hindi ka na tatanungin muli.
- Hindi kumokonekta ang *Kansela*.

Ihambing ang ipinapakitang fingerprint sa isang nakuha mo sa administrator ng server bago tumanggap.

## Mga port forward

Inililista ng *Mga forward* sa SSH manager ang mga port forward ng koneksyon. Binabago ng *Idagdag*, *I-edit* at
*Burahin* ang listahan, na iniingatan kasama ng koneksyon kapag nag-save ka.

![Ang Port forwards box: dalawang local forward, isang remote at isang dynamic na SOCKS, na may Add, Edit at Delete](shots/port-forwards.svg)

| Uri | Ang ginagawa nito |
|---|---|
| *Lokal (-L)* | Ang port sa makinang ito ay patungo sa pupuntahan, na inaabot mula sa server |
| *Remote (-R)* | Ang port sa server ay patungo sa pupuntahan, na inaabot mula sa makinang ito |
| *Dynamic, SOCKS (-D)* | Ang port sa makinang ito ay SOCKS proxy sa pamamagitan ng server |

Ang *Address* at *Port na pakikinggan* ang dulong naghihintay ng mga koneksyon, at ang *Host na pupuntahan* at
*Port na pupuntahan* kung saan sila ipinapadala. Walang pupuntahan ang dynamic na forward.

## Mga naka-save na link

Inililista ng *Mga Utility > Mga naka-save na link* ang mga iniingatang koneksyon ng bawat protocol sa isang box.
Binubuksan ng *Kumonekta* ang nasa ilalim ng cursor, binabago ito ng *I-edit*, gumagawa ng bago ang *Idagdag* at
inaalis ito ng *Burahin*. Iniingatan ang mga pagbabago kapag umalis ka gamit ang *OK*.

![Ang Saved links box: limang koneksyon sa SFTP, FTP, SMB at S3, bawat isa na may pangalan, protocol at server](shots/saved-links.svg)

Isinasara ng *Mga Utility > Diskonekta*, `Alt+H`, ang koneksyon; bumabalik sa disk ang panel na nagpapakita nito.
