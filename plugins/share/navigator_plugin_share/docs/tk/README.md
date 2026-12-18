# Web paýlaşma

Web paýlaşma plagini faýllary şol bir tordaky telefona, planşete ýa-da başga bir kompýutere kabelsiz, bulutsyz we programmalarsyz iberýär: Navigator faýllary wagtlaýyn web sahypasynda hödürleýär, beýleki enjam bolsa QR koduny skanirläp, ony açýar.

## Paýlaşmak

Faýllary (we bukjalary) saýlaň we `Gurallar > Plaginler > Web paýlaşma...` ýa-da sag düwme menýusynda (*Plaginler* bölüminde) *Torda paýlaşmak...* saýlaň. Şulary görkezýän penjire açylýar:

- QR kody: sahypany açmak üçin ony telefonyň kamerasy bilen skanirläň;
- başga bir kompýuteriň brauzerine ýazmak üçin salgy (*Salgyny göçürmek* ony bufere goýýar);
- bir zadyň näçe gezek ýüklenip alnandygy, sözbaşyda we salgynyň ýanynda.

Sahypa paýlaşylanlary sanawlaýar: her faýly ýüklemek üçin, her bukjany onuň içindäkileriň zip-i hökmünde, birden köp zat bolanda bolsa hemmesini bir zip hökmünde. Paýlaşmany tamamlamak üçin penjiräni ýapyň ýa-da *Duruzmak* düwmesine basyň; Navigator ýapylanda hem paýlaşma tamamlanýar. Paýlaşma dowam edýärkä, Navigator-da işlemegi dowam etdirip bilersiňiz.

## Howpsuzlyk barada näme bilmeli

- Salgyda tötänleýin kod bar. Bu kody bilmeýän — ýa-da nädogry kod bilen gelen — enjam *not found* jogabyny alýar we oňa hiç haçan başga zat hödürlenmeýär: diňe siziň saýlanlaryňyz, kompýuteriň beýleki faýllary hiç haçan. Paýlaşylan bukjanyň içindäki we ondan daşaryk alyp çykýan baglanyşyk onuň zip-ine goşulmaýar.
- Paýlaşma diňe ýerli torda bolýar we diňe onuň penjiresi açyk durka dowam edýär.
- Sahypa HTTPS däl, ýönekeý HTTP: şol bir torda salgyny gören islendik adam faýllary alyp biler. Ony özüňiz ynanýan torda ulanyň (öýde, kafeniň Wi-Fi-synda däl).
- Bu kompýuterdäki brandmauer beýleki enjamlary goýbermezligi mümkin: salgyda görkezilen porta rugsat beriň ýa-da hemişelik port belläň (aşakda) we oňa rugsat beriň.

## Faýllary kabul etmek

`allow_upload` açyk bolsa, sahypada *Send files here* (Faýllary şu ýere iberiň) hem bolýar: telefondan iberilen faýllar paneliň bukjasyna öz atlary bilen düşýär (at eýýäm bar bolsa, oňa san goşulýar), olaryň her biri çäkden uly bolup bilmeýär. Başda öçürilen.

## Sazlamalar

`navigator.ini` içinde, `[plugin_share]` bölüminde:

| Sazlama | Näme edýär |
|---|---|
| `allow_upload` | Sahypa özüne iberilen faýllary kabul edýär (başda öçürilen) |
| `max_upload_mib` | Iberip bolýan iň uly faýl, MiB-de (2048) |
| `address` | Paýlaşylýan salgy; boş bolsa, bu kompýuteriň ýerli tordaky salgysy |
| `port` | Port; 0 (başda) bolsa, islendik boş port |

QR kody üçin `segno` Python bukjasy gerek; ol bolmasa penjire diňe salgyny görkezýär.
