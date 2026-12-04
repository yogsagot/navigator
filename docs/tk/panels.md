# Panelller

Faýl dolandyryjysy iki panel görkezýär, olar ýanaşyk durýar we her biri bir bukjanyň faýllaryny sanawlaýar. Olaryň
biri işjeň: kursor çyzgysy onda, buýruklar onuň faýllary bilen işleýär we netijäni goýmak üçin köplenç beýleki
paneliň bukjasyny teklip edýär.

![Panel: ilki bukjalar, soňra ölçegli faýllar we kursoryň astyndaky faýl barada üç setir](shots/panel.svg)

## Aýlanyp ýörmek

| Düwme | Näme edýär |
|---|---|
| `Tab` | Beýleki panele geçýär |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Kursory süýşürýär |
| `Enter` | Bukja ýa-da arhiw içine girýär, programmany işledýär ýa-da faýly açýar |
| `Backspace`, `Ctrl+PgUp` | Ýokarky bukja geçýär |
| `Ctrl+\` | Kök bukja geçýär |
| `Ctrl+R` | Bukjany täzeden okaýar |
| `Alt+Backspace` | Siziň bolan bukjalaryňyzy sanawlaýar |
| `Alt+=` | Şol bir bukjany beýleki panelde görkezýär |
| `Ctrl+U` | Iki paneli çalyşýar |

Harplary ýazsaňyz, olar panelleriň aşagyndaky buýruk setirine düşýär; [buýruk setirine](console.md) serediň.

Bukjada bir zat üýtgände panel ony özi täzeden okaýar.

## Görnüşler

`Ctrl+Y` paneliň üç görnüşini yzly-yzyna çalyşýar:

![Doly görnüşdäki panel: her faýlyň ady, ölçegi, atributlary we senesi sütünlerde](shots/panel-detailed.svg)

- *Ýönekeý*: atlar we ölçegler.
- *Doly*: atlar, ölçeg, atributlar, eýesi we sene sütünlerde. `Alt+K` sütünleri saýlaýar.
- *Sanaw*: diňe atlar, birnäçe sütünde.

Ýönekeý we doly görnüşde `Left` we `Right` uzyn atlary süýşürýär. Doly görnüşde sütüniň başlygyna basylsa, şol
sütün boýunça tertiplenýär, ikinji gezek basylsa, tertip tersine öwrülýär.

`Ctrl+H` gizlin faýllary görkezýär ýa-da gizleýär, `Alt+I` bolsa sanawyň aşagyndaky setirleri görkezýär ýa-da
gizleýär.

## Tertiplemek

`Alt+B` paneliň tertibini saýlaýar: ada, giňeltmä, ölçege, wagta, atributlara, eýesine ýa-da görnüşe görä, her
biri iki ugurda, ýa-da tertipsiz. Bukjalar faýllardan öň sanalýar.

## Faýllary bellemek

Buýruklar bellenen faýllar bilen işleýär, hiç biri bellenmedik bolsa, kursoryň astyndaky faýl bilen.

| Düwme | Näme edýär |
|---|---|
| `Ins`, ýa-da buýruk setiri boş wagty `Space` | Faýly bellemek ýa-da belligini aýyrmak we aşak geçmek |
| `Gray +` | Maska laýyk gelýän faýllary bellemek |
| `Gray -` | Maska laýyk gelýän faýllaryň belligini aýyrmak |
| `Gray *` | Belliklere ters öwürmek |
| `Ctrl+A` | Hemmesini bellemek |

Syçan bilen orta düwme faýly belleýär, ony basyp süýräniňizde geçen faýllaryň hemmesi bellenýär. `Shift` ýa-da `Ctrl`
bilen çep basyş kursordan basylan faýla çenli bellemek edýär.

Sanawyň aşagyndaky setirler näçe faýlyň bellenendigini we olaryň umumy ölçegini aýdýar.

## Çalt gözleg

`Ctrl+S` ada görä gözlegi başlaýar: ilkinji harplary ýazyň, kursor şolar bilen başlanýan ilkinji ada geçýär.
`Ctrl+S` ýene bir gezek indikisine geçýär. `Esc` gözlegi tamamlaýar; başga islendik düwme ony tamamlaýar we öz
adaty işini edýär, şonuň üçin `Enter` tapylan bukjanyň içine göni girýär.

## Bufer arkaly göçürmek

`Ctrl+C` saýlananlary göçürýär, `Ctrl+X` kesýär; başga bukjada `Ctrl+V` faýllary şol ýere goýýar we
[Göçürmek we süýşürmek](file-operations.md#göçürmek-we-süýşürmek) ýaly soraýar. `Esc` faýllary ýatdan çykarýar. Bu
düwmeler buýruk setiri boş wagty panelde işleýär.

## Beýleki tarap

Işjeň bolmadyk tarap paneliň ýerinde başga bir zady görkezip biler:

| Düwme | Näme görkezýär |
|---|---|
| `Ctrl+T` | Bukjalaryň agajyny |
| `Ctrl+Q` | Kursoryň astyndaky faýlyň çalt görnüşini |
| `Ctrl+L` | Bukja, disk we kursoryň astyndaky faýl barada [maglumaty](#maglumat-paneli) |

Şol bir düwme paneli yzyna goýýar. `Ctrl+F1` we `Ctrl+F2` çep we sag tarapy gizleýär, `Ctrl+P` işjeň bolmadyk
tarapy gizleýär, `Alt+Left` we `Alt+Right` bolsa taraplaryň arasyndaky bölüjini süýşürýär.

`Alt+F12` Miller sütünlerine geçýär: ýoldaky her bukja üçin bir dar sütün we kursoryň astyndakynyň öňünden
görnüşi.

![Miller sütünleri: src bukjasy, onuň içindäki navkit bukjasy, kursor widget.py-da we widget.py tekstiniň başy](shots/miller.svg)

## Maglumat paneli

`Ctrl+L` işjeň panel baradaky maglumaty beýleki paneliň ýerinde görkezýär, `Ctrl+L` ýene bir gezek paneli yzyna
goýýar. Ol işjeň paneli siz süýşürdigiňiz ýaly yzarlaýar:

![Maglumat paneli: bukja we onuň jemleri, kursoryň astyndaky faýl onuň görnüşi, ölçegi, wagtlary, atributlary, eýesi we baglanyşyklary bilen, diskiň ölçegi, boş ýeri we belligi, we ýat](shots/info-panel.svg)

- bukjanyň ady, onda näçe faýlyň bardygy we olaryň ölçegi;
- kursoryň astyndaky faýl: görnüşi, ölçegi, wagtlary, atributlary, eýesi, baglanyşyklarynyň sany we inode. Surat,
  ses, wideo, PDF we programma has köp maglumat alýar: pikselde ölçegi, dowamlylygy, akymlary, sahypalary ýa-da
  programmanyň zerur kitaphanalary. Sesiň we wideonyň maglumaty FFmpeg-iň `ffprobe` programmasyny talap edýär;
- bukjanyň ýerleşýän faýl ulgamy: ölçegi, boş ýeri we enjamy ýa-da belligi. Serwerde serwer we birikmäniň nähili
  edilýändigi; arhiwde arhiw;
- kompýuteriň ýady, programmalaryň heniz ulanyp biljek bölegi we Navigator-yň özüniň alýany;
- bukjanyň maglumat faýly, `DirInfo` ýa-da `File_ID.DIZ`, eger bar bolsa.

Sygýandan köp zat bolanda, `Tab` klawiaturany oňa geçirýär, şonda ony peýkamlar, `PgUp` we `PgDn` bilen
süýşürip bolýar; syçanyň tigri hem ony süýşürýär. Sazlamalaryň [Maglumat paneli](settings.md#maglumat-paneli) sahypasy
haýsy setirleriň görkezilýändigini saýlaýar.

## Birnäçe faýl dolandyryjysy

`Ctrl+F3` başga faýl dolandyryjy penjiresini açýar. Penjireleriň arasynda geçmek üçin [Penjireler](windows.md)
sahypasyna serediň.

## Faýl maskalary

Birnäçe dialog penjiresi faýl maskasyny soraýar. Maska `;` bilen aýrylan bir ýa-da birnäçe şablondyr, bunda `*`
islendik tekste, `?` bolsa islendik bir nyşana deň. `-` bilen başlanýan şablon laýyk geleni çykarýar, we ada
laýyk gelen soňky şablon karar berýär: `*;-*.bak` ätiýaçlyklardan başga her bir faýldyr.

## Panel parametrleri

`Alt+S`, ýa-da *Panel > Paneli sazlamak*, işjeň paneliň faýllary nähili sanawlaýandygyny sazlaýar. Her täze panel
üçin şol bir saýlawlar sazlamalaryň [Panel deslapkylary](settings.md#panel-deslapkylary) sahypasynda.

- *Tertiplemek* tertibi saýlaýar: ada, giňeltmä, ölçege, wagta, atributlara, eýesine ýa-da görnüşe görä, ýa-da
  tertipsiz. *Ters tertip* ony tersine öwürýär.
- *Bukjanyň ölçegi* her bukjanyň ölçegini hasaplaýar we görkezýär.
- *Häzirki faýl*, *Saýlanan faýllar*, *Jemler* we *Boş ýer* sanawyň aşagynda görkezilýän setirleri saýlaýar.
- *Faýllary bölmek* faýllary görnüşine görä reňkleýär.
- *Ýerine ýetirilýänler birinji* we *Arhiwler birinji* şol faýllary beýlekilerden öň sanaýar.
- *Faýl maskasy* paneli [maska](#faýl-maskalary) laýyk gelýän faýllar bilen çäklendirýär.

## Süzgüç

`Alt+Del`, ýa-da *Panel > Saýlaw > Giňeldilen süzgüç*, panelde haýsy faýllaryň görkezilýändigini giňeltmesine
görä saýlaýar. Gutuda `*` we bukjada tapylan her giňeltme üçin bir maska sanalýar.

![Süzgüç gutusy: bukjadaky her giňeltme üçin bir maska, olaryň ikisi bellenen](shots/filter.svg)

- `Space` ýa-da `Ins` maskany belleýär we indikisine geçýär. `+` hemmesini, `-` hiç birini belleýär, `*` bolsa
  belliklere ters öwürýär.
- *Görkez* paneli bellenen maskalary görkezdirýär, hiç biri bellenmedik bolsa, kursoryň astyndaky maskany.
- *Gizlemek* paneli olary çykartdyrýar.
- *Ýapmak* gutyny ýapýar. Ol *Görkez* we *Gizlemek*-den soň açyk galýar, şonuň üçin saýlamagy dowam etdirip
  bolýar.

`*` saýlanda ýene hemme zat görkezilýär.

## Faýl gözlemek

`Alt+F7`, ýa-da *Faýl > Gözlemek*, faýllary adyna we mazmunyna görä gözleýär.

![Faýl gözleg gutusy: faýl maskasy, gözlenýän tekst, parametrler we gözleg meýdany](shots/find-file.svg)

- *Faýl maskasy* haýsy atlaryň gözlenýändigini aýdýar. `*` we nokady bolmadyk ýönekeý söz şol sözden başlanýan her
  ady tapýar.
- *Gözlenýän* gözlegi tekst saklaýan faýllar bilen çäklendirýär. Diňe ada görä gözlemek üçin ony boş goýuň.

### Parametrler

- *Giňeldilen gözleg* *Giňeldilen* düwmesi bilen goýlan çäklendirmeleri hem ulanýar.
- *Registre duýgur* tekstde baş we setir harplary tapawutlandyrýar.
- *Rekursiw gözleg* içki bukjalarda hem gözleýär.
- *Doly sözler* has uzyn sözüň bölegi bolan teksti geçýär.
- *Regulýar aňlatma* teksti regulýar aňlatma hökmünde okaýar, setirler boýunça gabat getirýär.

### Gözleg meýdany

- *Bütin disk* panelin ýerleşýän bütin diskinde gözleýär.
- *Häzirki bukja* paneliň bukjasynda gözleýär.
- *Ähli diskler* her disk boýunça gözleýär.

### Netijeler

Tapylan faýllar panelde sanalýar, başlygy *Gözleg:* we maska. Olary başga faýllar ýaly şol ýerde görüp, redaktirläp,
göçürip we pozup bolýar; panelin aşagyndaky setir her biriniň haýsy bukjadadygyny aýdýar. `..` üstünde `Enter`
gözleg başlanan bukja yzyna äkidýär.

### Giňeldilen gözleg

*Giňeldilen* düwmesi *Giňeldilen gözleg* bellenen wagty ulanylýan çäklendirmeleri goýýar:

- *Sene soň* we *Sene öň* faýllary üýtgedilen wagtyna görä çäklendirýär. Seneler ýyl-aý-gün görnüşinde ýazylýar,
  mysal üçin `2026-01-31`.
- *Ölçegi uly* we *Ölçegi kiçi* olary ölçegine görä çäklendirýär.
- *Görnüşi* olary ýerine ýetirilýänler, simwoliki baglanyşyklar, gizlin faýllar, diňe okalýan faýllar ýa-da
  döwük baglanyşyklar bilen çäklendirýär.

*Arassalamak* hemme çäklendirmeleri aýyrýar.

### Faýllarda çalyşmak

`Alt+Shift+F7` şol bir gutyny bir goşmaça setir, *Çalyşýan* bilen açýar. Ol faýllary şol bir usulda tapýar we
her birinde teksti çalyşýar.

## Sanaw faýlyny döretmek

`Alt+L`, ýa-da *Panel > Sanaw faýlyny döretmek*, bellenen faýllaryň atlaryny tekst faýla ýazýar.

![Sanaw faýlyny döretmek gutusy: sanawyň ady, her faýl üçin hereket we iki parametr](shots/make-list.svg)

- *Faýlyň ady* ýazyljak faýldyr. Eger ol eýýäm bar bolsa, ony çalyşmalymy ýa-da soňuna goşmalymy diýip soralýar.
- *Hereket* doldurylsa, sanawy skripte öwürýär: her faýl üçin bir setir, onda faýlyň ady siziň beren tekstiňize
  goýulýar. Her faýl üçin birnäçe setir `;` bilen aýrylýar.
- *Sanaw faýlyna ýollary ýazmak* her faýlyň diňe adyny däl, doly ýolyny ýazýar.
- *Ýollaryň zerurlygyny awtomatik kesgitlemek* ýoly diňe sanaw faýlynyň öz bukjasynda bolmadyk faýl üçin
  ýazýar.

Hereketde bulara her faýlyň adynyň bölekleri degişli:

| Siz ýazýarsyňyz | Ol bolýar |
|---|---|
| `!` | Giňeltmesiz ady |
| `.!` | Nokadyny goşup giňeltme |
| `!\` | Faýlyň bukjasy, `/` bilen gutarýar |
| `!/` | Faýlyň bukjasy, soňky `/` ýok |
| `!!` | Bir `!` |

Bulardan hiç biri ýok hereketiň soňuna faýlyň ady goşulýar: `cp` `cp name` bolýar.

## Topary saýlamak

`Gray +` panelin [faýl maskasyna](#faýl-maskalary) laýyk faýllaryny belleýär, `Gray -` bolsa olaryň belligini
aýyrýar. Olar *Panel* menýusynda *Topary saýlamak* we *Topar saýlawyny aýyrmak* hem bolýar.

![Saýlamak gutusy, faýl maskasy we Maskadan başga parametri bilen](shots/select-group.svg)

*Maskadan başga* maskany tersine öwürýär: ol laýyk gelmeýän faýllar bellenýär ýa-da belligi aýrylýar.

## Sütünleri sazlamak

`Alt+K`, ýa-da *Panel > Sütünleri sazlamak*, doly görnüşiň her adyň ýanynda näme görkezýändigini saýlaýar:
*Ölçeg*, *Atributlar*, *Baglanyşyklar*, *Eýesi* we *Sene*.

![Sütünleri sazlamak gutusy, Ölçeg we Sene bellenen](shots/columns-setup.svg)

- *OK* bellenen sütünleri görkezýär.
- *Gysga* diňe atlary görkezýär.
- *Doly* *Baglanyşyklar*-dan başga her sütüni görkezýär.

Täze panel bilen başlanýan sütünler sazlamalaryň [Sütünler](settings.md#sütünler) sahypasynda.

## Gaýtalananlary gözlemek

*Panel > Gaýtalananlary gözlemek* paneliň bukjasynyň aşagynda şol bir mazmunly faýllary gözleýär we olary gözleg
ýaly panelde sanawlaýar.

![Gaýtalananlary gözlemek gutusy: suratlar üçin faýl maskasy, minimal ölçeg we Içki bukjalarda gözlemek bellenen](shots/find-duplicates.svg)

- *Faýl maskasy* haýsy faýllaryň deňeşdirilýändigini saýlaýar.
- *Minimal ölçeg* has kiçi faýllary çykarýar.
- *Içki bukjalarda gözlemek* aşakdaky bukjalarda hem gözleýär.

Iň köp ýer ýitirýän toparlar ilkinji gelýär, we toparyň faýllary panel nähili tertiplenen bolsa-da bile galýar.
Hiç zat bellenmeýär: islemeýän nusgalaryňyzy belläp, `F8` bilen pozuň. Simwoliki baglanyşyklar geçilýär, we bir
faýlyň iki gaty baglanan ady gaýtalanan hasaplanmaýar.

## Buýrugy panele çykarmak

`Alt+Y`, ýa-da *Panel > Buýrugy panele çykarmak*, paneliň bukjasynda gabyk buýrugyny işledýär we onuň çap eden
faýllaryny, her setirde bir faýl adyny, paneliň sanawy edip görkezýär. Bu «haýsy faýllar?» diýen soraga jogap
berýän buýruklar üçin:

![Buýrugy panele çykarmak gutusy, git ls-files --modified ýazylan](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

`|` bilen başlanýan buýruk setiri şol bir zady gutusyz edýär.

## Bukjalaryň taryhy

`Alt+BkSp`, ýa-da *Panel > Bukjalaryň taryhy*, panelleriň bolan bukjalaryny, iň soňkusy birinji, sanawlaýar.
*Geçmek* kursoryň astyndakyny işjeň panelde açýar, *Ýazgyny pozmak* ony sanawdan aýyrýar.

![Bukjalaryň taryhy gutusy: ýedi bukja, soňky baran birinji, we Geçmek, Ýazgyny pozmak we Bes et düwmeleri](shots/directory-history.svg)

## Bukjany ýada almak

*Panel > Bu bukja üçin ýatda saklamak* paneliň häzir görkezýän tertibini, görnüşini we faýl maskasyny saklaýar we
panel şol bukjada bolanda olary ulanýar. *Onuň içki bukjalary üçin hem* aşakdaky her bukjany şol bir usulda
görkezýär, ýöne olaryň biri özi üçin ýatda saklanan bolsa, ol aýratyn.

*Ýatda saklanan bukjalar sanawy* ýatda saklanan bukjalary görkezýär. `Enter` birine geçýär, `Del` ony ýatdan
çykarýar.
