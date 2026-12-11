# Mga plugin

Ang plugin ay code na isinulat ng iba bukod sa mga may-akda ng Navigator, na ikinakarga ng Navigator kapag nagsisimula
ito. Maaaring magdagdag ang isang plugin ng mga utos, mga item sa menu, mga window, mga setting, mga column ng panel,
mga koneksyon at mga format ng archive, o tumanggi sa isang operasyon (halimbawa, maaaring pigilan ng isang plugin ang
pagbura ng ilang file). Hindi bahagi ng DOS Navigator ang mga plugin; wala itong kahit isa.

**Tumatakbo ang plugin nang may mga karapatan mo**: kaya nitong basahin at baguhin ang anumang kaya mo. Mag-install ng
mga plugin mula sa katalogo, na ang mga plugin ay binasa na ng isang tao, o mula sa mga taong pinagkakatiwalaan mo.

Nagkakabisa ang bawat pagbabago sa mga plugin sa susunod na pagsisimula ng Navigator. Hindi kailanman nagkakarga o
nag-aalis ang Navigator ng plugin habang tumatakbo ito.

## Kung saan nagdadagdag ang mga plugin sa mga menu

Hindi pinahahaba ng mga plugin ang mga menu ng Navigator. Nasa `≡ > Mga laro` ang isang laro, na pumapalit sa *Laro*
kapag may naka-install na plugin na laro, at nauuna ang sariling laro ng Navigator. Ang idinadagdag ng plugin sa ibang
menu ay nasa submenu na *Mga plugin* ng menu na iyon (`Mga Utility > Mga plugin`, `Disk > Mga plugin`), gaya ng ang
idinadagdag nito sa right-click menu ay nasa submenu na *Mga plugin* ng menu na iyon. Lumalabas lamang ang bawat isa
kapag may inilagay doon ang ilang plugin.

Ang feature na bahagi ng Navigator bago ito naging isa sa
[sariling mga plugin ng Navigator](#ang-sariling-mga-plugin-ng-navigator) ay nananatili sa dati nitong lugar:
*File > Mga proyekto*, *File > Encoding > Encryption*, *Editor > Mga opsyon > Hating silip*, *Editor > Language server*, *Disk > Laki ng mga direktoryo*, at ang mga entry ng
*Mga Utility > Link* at *Mga Utility > Remote shell*.

## Ang sariling mga plugin ng Navigator

Isinusulat din ng mga may-akda ng Navigator ang mga plugin na ito, pero hindi sila bahagi ng mga package ng Navigator:
mag-install ng isa mula sa [katalogo](#ang-katalogo) o gamit ang `nav plugin install ID`. Kapag naka-install na,
nakalista ang manual nito sa ilalim ng *Mga plugin* sa dulo ng mga nilalaman ng Tulong.

| Plugin | Ano ang idinadagdag nito |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | Mga FTP at FTPS server, mga share ng Windows at Samba, Amazon S3 at mga storage na katugma nito, at bawat remote na mayroon ang rclone |
| `containers`, `k8s` | Mga container ng Docker at Podman, mga Android device sa pamamagitan ng adb, mga pod ng Kubernetes |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument at iba pang ipinapakita ng `F3` bilang pahina |
| `encryption` | *File > Encoding > Encryption*, gamit ang GnuPG o age |
| `dirsizes` | *Disk > Laki ng mga direktoryo*: kung ano ang kumukuha ng espasyo sa ilalim ng isang direktoryo |
| `preview` | *Editor > Mga opsyon > Hating silip*: Ipakita nang naka-render ang Markdown o HTML na teksto sa tabi nito |
| `lsp` | *Editor > Language server*: Buksan ang teksto sa language server na itinakda ng lsp.ini para dito |
| `api` | *Mga Utility > Mga plugin > API client*: mga HTTP request na ipinapadala at iniimbak gaya ng pag-iimbak ng Bruno, may mga environment at kasaysayan; ini-import ang Postman, OpenAPI at cURL |
| `irc` | *Mga Utility > Mga plugin > IRC client*: IRC gaya ng pakikipag-usap ng mIRC, isang tab para sa bawat channel at pribadong usapan, may mga log at DCC file transfer |
| `projects` | *File > Mga proyekto*: ang puno ng isang folder sa tabi ng editor, ang mga file nito sa mga tab |
| `processes`, `services` | Ang listahan ng mga proseso at ang system monitor; ang mga serbisyo ng system |
| `git`, `vcs` | Log, mga commit at mga branch ng git; mga titik ng katayuan para sa git, Mercurial, Subversion at Jujutsu |

Inililista ng katalogo ang iba pa: mga backup, mga snapshot, mga vault, mga tag, mga larawan, musika, mga tool sa PDF,
isang music player, mga cron job, isang web share, isang assistant at mga laro.

## Ang kahon ng mga plugin

Inililista ng `Mga opsyon > Kontrol ng mga plugin` ang bawat plugin, kasama ang bersyon at katayuan nito:

| Katayuan | Ano ang ibig sabihin |
|---|---|
| Tumatakbo | Nakakarga at gumagana |
| Patay | Naka-disable; hindi ito ikinakarga ng Navigator |
| Nabigo | Nagtaas ito ng error habang ikinakarga o sinisimulan, at iniwan. Sinasabi muna kung bakit sa mga linya sa ilalim ng listahan; ipinapakita ng [`Bakit`](#kapag-nabigo-ang-isang-plugin) ang buong ulat |
| Para sa ibang Navigator | Isinulat ito para sa ibang bersyon ng Navigator, o ng interface nito para sa plugin, at hindi ikinakarga |
| Bukas pagka-restart, Patay pagka-restart, Aalisin pagka-restart, *bersyon* pagka-restart | Isang pagbabagong naghihintay na muling magsimula ang Navigator |

Tungkol sa plugin sa ilalim ng cursor ang mga linya sa ilalim ng listahan: kung bakit ito nabigo o iniwan, kung
nangyari iyon, pagkatapos ang paglalarawan nito, ang kategorya at mga tag nito, pagkatapos kung saan ito nanggaling:
na-install ng Navigator, na-install gamit ang pip, o isang direktoryo sa `plugins/` sa tabi ng `navigator.ini`.

| Button | Ano ang ginagawa nito |
|---|---|
| I-enable, I-disable | Binubuksan o pinapatay ang plugin mula sa susunod na pagsisimula. Isinusulat ito sa `navigator.ini`, sa ilalim ng `[plugins]` |
| Alisin | Inaalis ang plugin na na-install ng Navigator, at nagtatanong kung aalisin din ang mga setting nito, ang mga table nito sa database at ang mga file nito. Ang plugin na na-install gamit ang pip ay inaalis gamit ang pip; ang nasa `plugins/` ay sa pagbura ng direktoryo nito |
| I-install | Nag-i-install ng plugin mula sa file o address (tingnan sa ibaba) |
| Katalogo | Binubuksan ang [katalogo](#ang-katalogo) |
| Setting | Binubuksan ang pahina ng plugin sa `Mga opsyon > Mga Setting`, para sa tumatakbong plugin na mayroon nito |
| Bakit | Para sa plugin na nabigo o iniwan: [kung bakit](#kapag-nabigo-ang-isang-plugin), nang buo |
| I-restart | Muling sinisimulan ang Navigator, pinapanatili ang mga window sa desktop, para magkabisa ang mga pagbabago. Nagtatanong ito tungkol sa mga hindi naka-save na teksto at mga gawain sa background gaya ng sa pag-quit |
| Isara | Isinasara ang kahon. Pinapanatili ang ginawa ng mga button |

## Kapag nabigo ang isang plugin

Nagbubukas ang `Bakit` ng kahon na may dahilan kung bakit nabigo ang plugin at, sa ilalim nito, ang ulat na isinulat ng
Navigator sa `errors.log` (sa tabi ng database nito) nang magtaas ng error ang plugin habang ini-import, nirerehistro o
sinisimulan ito: ang error at ang mga linya ng code na pinagmulan nito, ang huling linya ang mismong error. Inilalagay
ng `Kopyahin` ang dahilan at ang ulat sa clipboard, para ipadala sa nagpapanatili ng plugin. Ang plugin na iniwan bago
tumakbo ang alinman sa code nito (hindi mabasa ang `plugin.toml` nito, o para ito sa ibang Navigator) ay walang ulat:
ang dahilan lang ang mayroon.

Mga karaniwang dahilan:

| Dahilan | Ano ang gagawin |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Kailangan ng plugin ang isang library na hindi naka-install. I-install itong muli mula sa katalogo, na nag-i-install ng kailangan nito, o i-install ang library |
| `... is not an installed package` | Pinangangalanan ng isang entry point ang package na hindi mahanap ng Python: isang plugin na inalis gamit ang pip pero hindi nang buo. I-install muli o alisin ito gamit ang pip |
| `... has the id` | Magkapareho ng id ang dalawang plugin; ikinakarga ang unang nahanap at iniiwan ang isa pa |

## Ang katalogo

Binabasa ng `Katalogo` ang index ng mga plugin, ang listahan ng mga plugin na nabasa na ng mga nagpapanatili ng
Navigator, at ipinapakita ang mga ito sa isang grid na kasinlaki ng pinapayagan ng screen. Mag-type sa `Hanapin` (o
mag-type lang sa grid) para panatilihin ang mga plugin na may bawat salitang na-type sa kanilang pangalan, paglalarawan o
mga tag. Pinapanatili ng `Kategorya` ang mga nasa iisang uri: mga file at drive, mga viewer at dokumento, development,
system, multimedia, productivity, AI, mga laro, o lahat. Ipinapakita ng bawat hilera:

| Column | Ano ang ipinapakita nito |
|---|---|
| Katayuan | *Naka-install*, *Update* (may mas bagong release kaysa sa iyo), *Hindi magagamit* (walang release na angkop sa Navigator, Python o computer na ito), o wala: hindi naka-install |
| Plugin, Pangalan | Ang id ng plugin at ang pangalan nito |
| Kategorya | Kung anong uri ng plugin ito (sa sapat na lapad na screen; kung hindi, ipinapakita ito sa ilalim ng grid) |
| Pinakabago | Ang pinakabago nitong release na angkop sa Navigator, Python at computer na ito |
| Naka-install | Ang bersyong mayroon ka, kung mayroon |
| Paglalarawan | Kung ano ang ginagawa nito (sa sapat na lapad na screen; kung hindi, ipinapakita ito sa ilalim ng grid) |

Iginuguhit ang mga naka-install na plugin sa kulay ng highlight ng listahan, ang mga update nang naka-bold, at ang mga
hindi magagamit nang malabo. I-click ang pamagat ng column para ayusin ayon dito, at muli para baligtarin. Binibilang ng
linya sa itaas ng grid ang mga nakalistang plugin, kung ilan ang naka-install at kung ilan ang may update. Nasa ilalim
ng grid ang paglalarawan ng plugin sa cursor, ang kategorya at mga tag nito, at kung ano ang naka-install mula rito.

Sinasabi ng button sa tabi nito kung ano ang gagawin nito: nag-i-install ang `I-install` ng pinakabagong angkop na
release, pinapalitan ng `Update` ang bersyon mo nito, at `Naka-install` ang nakasulat (at walang ginagawa) kapag nasa
iyo na ang pinakabago. Ganoon din ang ginagawa ng pag-double-click sa isang hilera, o ng Enter dito. Nananatiling bukas
ang katalogo, at nagiging *Naka-install* ang hilera, kaya maaari kang magpatuloy sa susunod na plugin. Ina-update ng
`I-update lahat`, sa itaas, ang bawat plugin na may update, isa-isa sa ilalim ng progress bar; humihinto ang `Kansela`
kapag tapos na ang plugin na ini-install, at sinasabi sa dulo ang plugin na nabigo habang patuloy na naa-update ang iba.
Tumatakbo ang naka-install mula sa susunod na pagsisimula ng Navigator: ang pagsara sa katalogo ay bumabalik sa kahon
ng mga plugin, kung saan ginagawa iyon ng `I-restart`.

Dina-download ang bawat plugin at bawat library na kailangan nito, at sinusuri laban sa checksum na ibinibigay ng index;
tinatanggihan ang file na naiiba. Naka-sign ang index, at sinusuri ng Navigator ang signature kapag naka-install ang
`gpg`. Kapag sinasabi ng linya sa ibaba ng katalogo na hindi verified ang index, hindi ito nasuri ng Navigator, at
umaasa ito sa secure na koneksyon at sa mga checksum.

## Pag-install mula sa file

Humihingi ang `I-install` ng wheel ng plugin (isang `.whl` file), isang `.zip` ng package nito, o isang `https://`
address ng alinman sa dalawa. Walang nagsuri sa plugin na na-install sa ganitong paraan, kaya nagtatanong muna ang
Navigator bago ito i-install.

## Mula sa command line

Ginagawa rin ng utos na `nav plugin` ang mga ito nang hindi binubuksan ang Navigator:

```
nav plugin list                    bawat plugin at ang katayuan nito
nav plugin search WORDS            mga plugin ng katalogo na may mga salitang iyon (--category ID: iisang uri)
nav plugin install NAME            isang plugin mula sa katalogo (NAME==VERSION para sa isang release)
nav plugin install FILE.whl        isang plugin mula sa file o https:// address, pagkatapos magtanong
nav plugin update                  mas bagong release ng mga na-install mula sa katalogo
nav plugin disable NAME            at enable
nav plugin remove NAME             inaalis din ng --purge ang mga setting, table at file nito
nav plugin info NAME               ang sinasabi ng plugin tungkol sa sarili nito, at kung nasaan ito
```

Sinisimulan ng `nav --no-plugins` ang Navigator nang walang anumang plugin, na nakatutulong kapag pinipigilan ng isang
plugin na gumana ang Navigator.

## Kung saan iniimbak ang mga plugin

Iniimbak ng Navigator ang mga plugin na ini-install nito sa `~/.local/share/navigator/plugins/` (sa ilalim ng
`$XDG_DATA_HOME` kapag nakatakda iyon), at ang sariling mga file ng plugin sa `~/.local/share/navigator/plugin-data/`.
Walang plugin na ikinakarga ang Navigator mula sa direktoryong mababago ng ibang user. Nakalista ang mga pahina ng tulong
ng isang plugin sa pahina ng mga nilalaman ng tulong na ito, sa ilalim ng *Mga plugin*.
