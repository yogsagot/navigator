# Root hökmünde işlemek

Diskiňizdäki ädim rugsat ýetmezçiligi sebäpli ret edilende, Navigator ony root hökmünde gaýtadan edip biler. Ol parolyňyzy `sudo` arkaly soraýar, ýa-da `pkexec`-iň soramagyna ýol berýär. Parol saklanmaýar, ýöne root girişi soňky ädimden birnäçe minut açyk galýar we Navigator çykanda ýapylýar.

## Root hökmünde soragy

Göçürmek, süýşürmek, pozmak, adyny üýtgetmek, bukja ýa-da baglanyşyk döretmek, atributlary üýtgetmek, redaktorda ýazmak ýa-da faýly okamak ret edilende, habar *Root hökmünde* hödürleýär: dowam etmeli başga faýllar bar bolanda, göçürmekde ýa-da pozmakda ýaly, *Geçmek* we *Bes et* ýanynda, galan ýagdaýlarda diňe *Bes et* ýanynda. Ony saýlaň, parolyňyzy beriň, ädim root hökmünde gaýtadan edilýär -- şol amalyň soňky ädimleri hem, täzeden soramazdan.

Okamaga rugsat berilmedik bukja girmek hem şol soragy berýär. Jogap berlende, panel bukjany root hökmünde sanawlaýar: onuň ýoly `root:///path` bolup görkezilýär, göçürmek, pozmak, görmek, düzetmek we beýlekiler başga ýerdäki ýaly işleýär. Root däl-de, siziň adyňyzdan işlejek buýruklar, meselem *Panele çykarmak* we *Gaty baglanyşyklary görkezmek*, şol ýerde çalaryp görkezilýär. Okap boljak bukja ýokary çykmak paneli diske gaýtarýar.

## Root girişi

*Gurallar > Root girişini almak* parolyny bir gezek soraýar we root girişini açyk saklaýar: ol ýapylýança, okamaga rugsat berilmedik bukja soramazdan root hökmünde açylýar we [konsol](console.md) panele eýerýän root gabygyny işledýär. Ol açyk wagty, *ROOT* menýu zolagynda sagadyň ýanynda, menýu zolagy gizlin ýa-da konsol görünýän bolsa düwme zolagynda görkezilýär.

*Gurallar > Root girişini ýapmak* -- şol bir element, root girişi açyk wagty adyny üýtgedýär -- ýa-da *ROOT* üstüne basmak ony ýapýar: root hökmünde göz aýlap ýören paneller diske gaýdýar, konsol bolsa öz gabygyňyza gaýdýar.

Root girişi ulanylmandan birnäçe wagt geçenden soň özi hem ýapylýar, Navigator çykanda bolsa hemişe.

## Sazlamalar

Sazlamalaryň [Ulgam](settings.md#ulgam) sahypasynda:

- *Root girişi* root bolmagyň ýoluny saýlaýar: *Awto* `sudo`-ny, ol ýok bolsa `pkexec`-i ulanýar; *sudo* we *pkexec* diňe şony ulanýar; *Teklip etmezlik* ony öçürýär. *Teklip etmezlik* bilen ýa-da iki programma hem gurnalmadyk bolsa, hiç zat *Root hökmünde* hödürlemeýär.
- *Boş wagty root açyk galsyn* root girişiniň soňky ädimden soň näçe minut açyk galýandygy. `0` bilen her amal gutarylan badyna ýapylýar.

Navigator eýýäm root hökmünde işleýän bolsa, hiç zat hödürlenmeýär: her ädim rootuňky.
