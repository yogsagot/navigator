# Pêvek

Pêvek kodek e ku kesekî ji bilî nivîskarên Navigator nivîsiye, û Navigator dema ku dest pê dike wê bar dike. Pêvekek dikare fermanan, tomarên menuyê, paceyan, mîhengan, stûnên panelê, girêdan û formatên arşîvê lê zêde bike, an jî karekî red bike (wek mînak, pêvekek dikare nehêle ku hin pel werin jêbirin). Pêvek ne beşek ji DOS Navigator in, ku tu pêvekên wê tune bûn.

**Pêvek bi mafên te dixebite**: ew dikare her tiştê ku tu dikarî bixwînî û biguherînî bixwîne û biguherîne. Pêvekan ji katalogê saz bike, ku kesekî pêvekên wê xwendine, an ji kesên ku tu bawerî bi wan dikî.

Her guherînek di pêvekan de dema ku Navigator cara din dest pê dike derbas dibe. Navigator tu carî dema ku dixebite pêvekekê bar nake an jê dernaxe.

## Pêvek li ku derê li menuyan zêde dikin

Pêvek menuyên Navigator dirêj nakin. Lîstik di `≡ > Lîstik` de ye, ku gava pêvekeke lîstikê tê sazkirin cihê *Lîstik* digire, û lîstika Navigator bi xwe ya yekem e. Tiştê ku pêvekek li menuyeke din zêde dike di binmenuya *Pêvek* a wê menuyê de ye (`Amûr > Pêvek`, `Dîsk > Pêvek`), wekî ku tiştê ku li menuya klîka rastê zêde dike di binmenuya *Pêvek* a wê menuyê de ye. Her yek tenê dema ku pêvekekê tiştek tê de danîbe xuya dibe.

Taybetmendiyek ku berî ku bibe yek ji [pêvekên Navigator bi xwe](#pêvekên-navigator-bi-xwe) beşek ji Navigator bû, cihê xwe yê berê diparêze: *Pel > Proje*, *Pel > Kodkirin > Şîfrekirin*, *Edîtor > Vebijark > Pêşdîtina parvekirî*, *Edîtor > Pêşkêşkarê zimên*, *Dîsk > Mezinahiya peldankan*, û tomarên *Amûr > Girêdan* û *Amûr > Şêla dûr*.

## Pêvekên Navigator bi xwe

Nivîskarên Navigator van pêvekan jî dinivîsin, lê ew ne beşek ji pakêtên Navigator in: yekê ji [katalogê](#katalog) an bi `nav plugin install ID` saz bike. Piştî sazkirinê, rêbera wê di dawiya naveroka Alîkariyê de di bin *Pêvek* de tê lîstekirin.

| Pêvek | Çi lê zêde dike |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | Serverên FTP û FTPS, parvekirinên Windows û Samba, Amazon S3 û depoyên lihevhatî, û her cihê dûr ê rclone heye |
| `containers`, `k8s` | Konteynerên Docker û Podman, amûrên Android bi adb, pod-ên Kubernetes |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument û yên din, ku `F3` wekî rûpel nîşan dide |
| `encryption` | *Pel > Kodkirin > Şîfrekirin*, bi GnuPG an age |
| `dirsizes` | *Dîsk > Mezinahiya peldankan*: çi cih di bin peldankekê de digire |
| `preview` | *Edîtor > Vebijark > Pêşdîtina parvekirî*: Nivîsa Markdown an HTML amadekirî li kêleka xwe nîşan bide |
| `lsp` | *Edîtor > Pêşkêşkarê zimên*: Nivîsê li ser pêşkêşkarê zimên ê ku lsp.ini jê re dide nasîn veke |
| `api` | *Amûr > Pêvek > Klîentê API*: Daxwazên HTTP ku têne şandin û wek Bruno têne parastin, bi jîngeh û dîrokê; îthalkirina Postman, OpenAPI û cURL |
| `irc` | *Amûr > Pêvek > Klîentê IRC*: IRC wek ku mIRC diaxive, rûpelek ji bo her kanal û axaftina taybet, bi tomar û veguhastina pelan bi DCC |
| `projects` | *Pel > Proje*: dara peldankekê li tenişta edîtorê, pelên wê di taban de |
| `processes`, `services` | Lîsteya pêvajoyan û çavdêriya pergalê; xizmetên pergalê |
| `git`, `vcs` | Qeyd, commit û şaxên git; tîpên rewşê ji bo git, Mercurial, Subversion û Jujutsu |

Katalog yên mayî lîste dike: paşvekişandin, wêneyên rewşê (snapshot), kasa, etîket, wêne, muzîk, amûrên PDF, lêdereke muzîkê, karên cron, parvekirineke webê, alîkarek û lîstik.

## Qutiya Pêvekan

`Vebijark > Pêvek` her pêvekê bi guhertoya wê û rewşa wê lîste dike:

| Rewş | Wateya wê |
|---|---|
| Dixebite | Barkirî ye û dixebite |
| Girtî | Neçalak e; Navigator wê bar nake |
| Bi ser neket | Dema barkirin an destpêkirinê çewtiyek derxist, û hate derxistin. Rêzên di bin lîsteyê de pêşî sedemê dibêjin; [`Çima`](#dema-ku-pêvekek-bi-ser-nakeve) raporê tevahî nîşan dide |
| Ne ji bo vî Navigatorî | Ji bo guhertoyeke din a Navigator, an a navrûya wê ya pêvekan, hatiye nivîsandin, û nayê barkirin |
| Bi vekirina nû çalak, Bi vekirina nû girtî, Bi vekirina nû jê diçe, *guherto* bi vekirina nû | Guherînek ku li benda destpêkirina nû ya Navigator e |

Rêzên di bin lîsteyê de li ser pêveka di bin kursorê de ne: heke bi ser neket an hate derxistin, çima, paşê danasîna wê, kategorî û etîketên wê, paşê ji ku tê: Navigator saz kiriye, bi pip hatiye sazkirin, an peldankek e di `plugins/` de li tenişta `navigator.ini`.

| Bişkojk | Çi dike |
|---|---|
| Çalak bike, Neçalak bike | Pêvekê ji destpêkirina din ve vedike an digire. Ev di `navigator.ini` de, di bin `[plugins]` de, tê nivîsandin |
| Rake | Pêvekeke ku Navigator saz kiriye radike, û dipirse ka mîhengên wê, tabloyên wê yên di danegehê de û pelên wê jî werin rakirin. Pêvekeke ku bi pip hatiye sazkirin bi pip tê rakirin; ya di `plugins/` de bi jêbirina peldanka wê |
| Saz bike | Pêvekekê ji pelekî an navnîşanekê saz dike (li jêr binêre) |
| Katalog | [Katalogê](#katalog) vedike |
| Mîheng | Rûpela pêvekê ya di `Vebijark > Mîheng` de vedike, ji bo pêvekeke ku dixebite û rûpeleke wê heye |
| Çima | Ji bo pêvekeke ku bi ser neket an hate derxistin: [sedem](#dema-ku-pêvekek-bi-ser-nakeve), bi tevahî |
| Ji nû ve veke | Navigator ji nû ve dide destpêkirin, paceyên li ser sermaseyê diparêze, da ku guherîn derbas bibin. Wekî derketinê, li ser nivîsên netomarkirî û karên li paşxanê dipirse |
| Bigire | Qutiyê digire. Tiştê ku bişkojkan kirine dimîne |

## Dema ku pêvekek bi ser nakeve

`Çima` qutiyekê vedike ku sedema bi ser neketina pêvekê tê de ye û, di bin wê de, rapora ku Navigator di `errors.log` de (li tenişta danegeha xwe) nivîsandiye dema ku pêvekê di dema îthalkirin, qeydkirin an destpêkirinê de çewtiyek derxist: çewtî û rêzên kodê yên ku jê hatiye, rêza dawî bi xwe çewtî ye. `Kopî bike` sedem û raporê dixe panoyê, da ku ji kesê ku pêvekê diparêze re were şandin. Pêvekeke ku berî ku tu kodeke wê bixebite hate derxistin (`plugin.toml` a wê nehat xwendin, an ji bo Navigatorekî din e) rapora wê tune: tenê sedem heye.

Sedemên berbelav:

| Sedem | Çi bikî |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Pêvek pirtûkxaneyeke ku nehatiye sazkirin hewce dike. Wê ji katalogê ji nû ve saz bike, ku tiştên ku hewce dike saz dike, an pirtûkxaneyê saz bike |
| `... is not an installed package` | Xaleke têketinê navê pakêteke ku Python nabîne dide: pêvekeke ku bi pip hatiye rakirin lê ne bi tevahî. Wê ji nû ve saz bike an bi pip rake |
| `... has the id` | Du pêvekan heman nasname heye; ya yekem a ku tê dîtin tê barkirin û ya din tê derxistin |

## Katalog

`Katalog` pêrista pêvekan dixwîne, lîsteya pêvekên ku parêzvanên Navigator xwendine, û wan di torê de bi qasî ku ekran destûr dide mezin nîşan dide. Di `Bibîne` de binivîse (an jî rasterast di torê de binivîse) da ku tenê pêvekên ku her peyva nivîsandî di nav, danasîn an etîketên wan de heye bimînin. `Kategorî` yên ji cureyekî dihêle: Pel û ajokar, Nîşander û belge, Pêşxistin, Pergal, Multîmedya, Berhemdarî, ZD, Lîstik, an hemû. Her rêz nîşan dide:

| Stûn | Çi nîşan dide |
|---|---|
| Rewş | *Sazkirî*, *Nû bike* (weşanek ji ya te nûtir derketiye), *Ne berdest* (tu weşan li vî Navigatorî, Python an komputerê nayê), an tiştek: nehatiye sazkirin |
| Pêvek, Nav | Nasnameya pêvekê û navê wê |
| Kategorî | Ew çi cure pêvek e (li ser ekraneke têra xwe fireh; wekî din di bin torê de tê nîşandan) |
| Ya herî nû | Weşana wê ya herî nû ku li vî Navigatorî, Python û komputerê tê |
| Sazkirî | Guhertoya ku te heye, heke hebe |
| Danasîn | Çi dike (li ser ekraneke têra xwe fireh; wekî din di bin torê de tê nîşandan) |

Pêvekên sazkirî bi rengê ronîkirinê yê lîsteyê têne xêzkirin, nûkirin stûr, û yên ne berdest kêmreng. Li sernavê stûnekê bitikîne da ku li gorî wê were rêzkirin, û dîsa da ku rêz berevajî bibe. Rêza li ser torê pêvekên lîstekirî dijmêre, çend jê sazkirî ne û çend nûkirineke wan heye. Di bin torê de danasîna pêveka li ber kursorê, kategorî û etîketên wê, û çi jê sazkirî ye heye.

Bişkojka li tenişta wê dibêje ka ew ê çi bike: `Saz bike` weşana herî nû ya guncav saz dike, `Nû bike` guhertoya te pê diguherîne, û gava ya herî nû li ba te be `Sazkirî` li ser dinivîse (û tiştekî nake). Du-klîka li ser rêzekê, an `Enter` li ser wê, heman tiştî dike. Katalog vekirî dimîne, rêza wê dibe *Sazkirî*, da ku tu karibî bi pêveka din re bidomînî. `Hemûyan nû bike`, li jor, her pêveka ku nûkirineke wê heye yek li dû yekê di bin darikê pêşveçûnê de nû dike; `Betal` dema ku pêveka tê sazkirin xilas dibe disekine, û pêvekeke ku bi ser nakeve di dawiyê de tê gotin dema ku yên mayî hîn nû dibin. Tiştê ku hatiye sazkirin ji destpêkirina din a Navigator dixebite: girtina katalogê vedigere qutiya Pêvekan, li wir `Ji nû ve veke` vê dike.

Her pêvek û her pirtûkxaneya ku hewce dike tê daxistin û li hember checksuma ku pêrist dide tê kontrolkirin; pelekî cuda tê redkirin. Pêrist îmzekirî ye, û Navigator dema ku `gpg` sazkirî be îmzeyê kontrol dike. Dema ku rêza li binê katalogê dibêje ku pêrist nehatiye piştrastkirin, Navigator nikaribû wê kontrol bike, û xwe dispêre girêdana ewle û checksuman.

## Sazkirin ji pelekî

`Saz bike` wheel a pêvekekê (pelekî `.whl`), `.zip` a pakêta wê, an navnîşaneke `https://` a yek ji wan dixwaze. Kesî pêvekeke ku bi vî awayî tê sazkirin venekoliye, ji ber vê yekê Navigator berî sazkirinê dipirse.

## Ji rêza fermanê

Fermana `nav plugin` heman tiştî bêyî vekirina Navigator dike:

```
nav plugin list                    her pêvek û rewşa wê
nav plugin search WORDS            pêvekên katalogê bi wan peyvan (--category ID: ji cureyekî)
nav plugin install NAME            pêvekek ji katalogê (NAME==VERSION ji bo weşanekê)
nav plugin install FILE.whl        pêvekek ji pelekî an navnîşaneke https://, piştî pirsê
nav plugin update                  weşanên nûtir ên tiştê ku katalogê saz kiriye
nav plugin disable NAME            û enable
nav plugin remove NAME             --purge mîheng, tablo û pelên wê jî radike
nav plugin info NAME               pêvek li ser xwe çi dibêje, û li ku ye
```

`nav --no-plugins` Navigator bêyî tu pêvekê dide destpêkirin, ku dema pêvekek nahêle Navigator bixebite alîkar e.

## Pêvek li ku têne parastin

Navigator pêvekên ku saz dike di `~/.local/share/navigator/plugins/` de diparêze (di bin `$XDG_DATA_HOME` de dema ku ew hatibe danîn), û pelên pêvekekê yên xwe di `~/.local/share/navigator/plugin-data/` de. Navigator tu pêvekê ji peldankeke ku bikarhênerekî din dikare biguherîne bar nake. Rûpelên alîkariyê yên pêvekekê li ser rûpela naverokê ya vê alîkariyê, di bin *Pêvek* de, têne lîstekirin.
