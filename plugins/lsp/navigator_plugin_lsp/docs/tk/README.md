# Dil serwerleri

Dil serweri, bir dili -- Python, C, Rust, Go, TypeScript we beýlekileri -- düşünýän we tekst ýazylýan wagty onda nämäniň
ýalňyşdygyny aýdýan programmadyr. *Redaktor > Parametrler > Dil serweri* açyk bolsa redaktor teksti faýlynyň görnüşi üçin
serwerde açýar, ýazýanlaryňyzy oňa iberýär we serweriň habar berenini aşagyndan çyzýar. *Setir belgileri* açyk bolsa sanyň
ýanyndaky bellik setiri görkezýär: ýalňyşlyk, duýduryş ýa-da bellik.

Serwer tekstdäki atlary hem bilýär: her biriniň nirede kesgitlenendigini, nirede ulanylýandygyny we nämedigini.

| Düwme | Näme edýär |
|---|---|
| `Alt+Down` | Indiki meselä geçýär, soňundan birinjä aýlanýar; habary geçip barýarka görkezilýär |
| `Alt+Up` | Öňki meselä geçýär |
| `F12` | Kursordaky adyň kesgitlenen ýerine geçýär, başga faýlda bolsa şol faýly açýar -- taslamada (*projects* plagini) taslamanyň penjiresiniň sahypasynda; birnäçe ýer bolsa dialogda hödürlenýär |
| `Shift+F12` | Kursordaky adyň ulanylýan her ýerini dialogda görkezýär; birini saýlaň, şoňa geçersiňiz |
| `Ctrl+Alt+Left` | Soňky `F12` ýa-da salgylanma alnan ýere gaýdýar; ýene bir gezek basyp öňkä gaýdýar |
| `Ctrl+Shift+I` | Kursordaky ad barada serweriň aýdýanlaryny -- onuň görnüşini, resminamasyny -- ýanynda, indiki düwmä çenli görkezýär |
| `Ctrl+Space` | Kursoryň ýerinde bolup biljek atlary onuň aşagyndaky dialogda görkezýär; ýazmak sanawy daraldýar, `Enter` saýlanany başlanan adyň ýerine goýýar. Ýekeje at bolsa, derrew goýulýar |
| `Ctrl+Shift+Space` | Kursoryň içindäki çagyryş: onuň parametrleri, ýazylýany bölünip görkezilýär |
| `Ctrl+Alt+L` | Teksti serweriň edişi ýaly ýerleşdirýär: çekmeler, boşluklar, setir bölünişikleri. Blok bellenen bolsa, serwer edip bilse, diňe onuň setirlerini |
| `Shift+F6` | Kursordaky ady atlandyrýar: täze ady soraýar, soň ulanylýan ýeriniň hemmesinde üýtgedýär |
| `Alt+Enter` | Serweriň şu ýerde etmegi hödürleýän zatlaryny -- kursoryň astyndaky meseläni düzetmek, import-lary tertipleşdirmek -- dialogda görkezýär; birini saýlaň, ol ýerine ýetirilýär |

Bularyň üýtgedýän zady redaktorda üýtgedilýär, hiç haçan göni diskde däl: üýtgeşmäniň degýän, açyk däl faýly öz
penjiresinde açylýar, tekst üýtgedilýär we ýazylman galýar, şonuň üçin oňa seredip ýazyp ýa-da ol ýerde yzyna alyp
bilersiňiz, her faýl üçin bir ädim. Import gerek bolan doldurma ony hem şol bir yzyna alyş ädiminde getirýär.

Käbiri ýazýan wagtyňyz özbaşdak bolýar: `.`-dan soň atlaryň dialogy açylýar, `(`-den soň çagyryşyň parametrleri
kursoryň ýanynda görkezilýär we ýazýan wagtyňyz birinden beýlekisine eýerýär -- haýsy nyşanlaryň muny edýändigi
serweriň saýlawydyr.

Olaryň hemmesi *Redaktor > Dil serweri* menýusynda we tekstde sag basyşda *Dil serweriniň gurallary*-nda bar,
*Meseleler...* (`Ctrl+Alt+P`) bilen bilelikde, ol her meseläni dialogda sanaýar we birini saýlamaga mümkinçilik berýär.
Çyzylan sözüň üstünde syçany saklamak hem onuň habaryny görkezýär. `Ctrl+Shift+I` we `Ctrl+Shift+Space` Navigator-a
diňe kitty keyboard protocol-yny bilýän terminalda ýetýär; başga ýerde menýuny ulanyň.

Täze redaktor üçin parametr öçürilen; *Parametrler > Sazlamalar > Dil serweri* içindäki *Dil serweri* ony
hemmesi üçin açýar. Haýsy faýl üçin haýsy serweriň işleýändigi `navigator.ini`-niň ýanyndaky `lsp.ini`-dir, ony
*Parametrler > Dil serwerleri faýlyny düzetmek* açýar:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Her bölüm bir [faýl maskasydyr](../panels.md#faýl-maskalary); faýla gabat gelýän ilkinji bölüm serweri saýlaýar.
- `command` serweriň buýruk setiridir. Boş ýa-da `none` şol faýllar üçin serweriň ýokdugyny aňladýar.
- `language` serwerleriň bilýän dil adydyr.
- `roots` taslamanyň ýokarky bukjasyny belleýän faýllaryň ýa-da bukjalaryň atlaryny berýär, faýlyň bukjasyndan ýokary
  gözlenýär. Serwer her taslama üçin bir gezek başladylýar we onuň içindäki hemme faýl tarapyndan paýlaşylýar, soňky
  faýly ýapylandan bir minut soň duruzylýar.

Faýlda adaty serwerler sanalýar: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` we `jdtls`. Olar Navigator-yň bölegi däl: isleýänleriňizi guruň.
Gurlan däl serweri, faýl ony ilkinji gezek soranda, bir gezek aýdylýar. Diňe diskdäki faýllar serwerde açylýar; uzakdaky
diskdäki ýa-da arhiwdäki faýl öňküsi ýaly düzedilýär.
