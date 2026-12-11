# Mga language server

Ang language server ay isang programang nakakaintindi ng isang wika -- Python, C, Rust, Go, TypeScript at iba pa -- at
nagsasabi kung ano ang mali sa isang teksto habang isinusulat ito. Kapag naka-on ang *Editor > Mga opsyon > Language
server*, binubuksan ng editor ang teksto sa server para sa uri ng file nito, ipinapadala rito ang tina-type mo, at
nilalagyan ng salungguhit ang iniuulat ng server. Kapag naka-on ang *Mga numero ng linya*, ipinapakita ng marka sa tabi
ng numero ang linya: isang error, babala, o tala.

Alam din ng server ang mga pangalan sa teksto: kung saan tinukoy ang bawat isa, saan ito ginagamit, at ano ito.

| Key | Ano ang ginagawa nito |
|---|---|
| `Alt+Down` | Pumunta sa susunod na problema, paikot hanggang sa una; lumalabas ang mensahe nito habang dumaraan |
| `Alt+Up` | Pumunta sa nauna |
| `F12` | Pumunta sa kung saan tinukoy ang pangalang nasa cursor, at buksan ang file nito kung ibang file -- sa isang proyekto (ang plugin na *projects*), sa tab ng window ng proyekto; maraming lugar ang iaalok sa isang box |
| `Shift+F12` | Bawat lugar na ginagamit ang pangalang nasa cursor, sa isang box; pumili ng isa para pumunta rito |
| `Ctrl+Alt+Left` | Bumalik sa pinagmulan ng huling `F12` o reference; ulitin para sa nauna pa |
| `Ctrl+Shift+I` | Ang sinasabi ng server tungkol sa pangalang nasa cursor -- ang uri nito, ang dokumentasyon nito -- sa tabi nito, hanggang sa susunod na key |
| `Ctrl+Space` | Ang mga pangalang maaaring ilagay sa cursor, sa isang box sa ilalim nito; ang pagta-type ay nagpapaliit ng listahan, inilalagay ng `Enter` ang napili sa halip na ang pangalang sinimulan. Ang kaisa-isa ay direktang ipinapasok |
| `Ctrl+Shift+Space` | Ang tawag na kinaroroonan ng cursor: ang mga parameter nito, na nakahiwalay ang tina-type |
| `Ctrl+Alt+L` | I-ayos ang teksto gaya ng ginagawa ng server: mga indent, mga blangko, mga putol ng linya. Kapag may markadong block, ang mga linya lamang nito, kung kaya ng server |
| `Shift+F6` | Palitan ang pangalan ng pangalang nasa cursor: hihingin ang bagong pangalan, saka babaguhin saanman ito ginagamit |
| `Alt+Enter` | Ang iniaalok ng server na gawin dito -- ayusin ang problemang nasa cursor, ayusin ang mga import -- sa isang box; pumili ng isa para gawin ito |

Ang binabago ng mga ito ay binabago sa editor, hindi kailanman direkta sa disk: ang file na naaabot ng pagbabago at hindi
bukas ay bubuksan sa sarili nitong window, nabago ang teksto at hindi na-save, para matingnan at ma-save mo ito -- o ma-undo
doon, isang hakbang bawat file. Ang completion na nangangailangan ng import ay dala rin ito, sa parehong hakbang ng undo.

Ang ilan ay kusang dumarating habang nagta-type ka: pagkatapos ng `.` bumubukas ang box ng mga pangalan, at pagkatapos ng
`(` lumalabas ang mga parameter ng tawag sa tabi ng cursor at sumusunod sa iyo mula isa hanggang sa susunod habang
nagta-type ka ng mga kuwit -- ang server ang pumipili kung aling mga character ang gumagawa nito.

Lahat ng ito ay nasa *Editor > Language server* at, sa right click sa teksto, sa *Mga tool ng language server*, kasama ang
*Mga problema...* (`Ctrl+Alt+P`), na naglilista ng bawat problema sa isang box na mapipili. Ang pagpapahinga ng mouse sa
salitang may salungguhit ay nagpapakita rin ng mensahe nito. Ang `Ctrl+Shift+I` at `Ctrl+Shift+Space` ay umaabot lamang
sa Navigator sa terminal na gumagamit ng kitty keyboard protocol; sa iba, gamitin ang menu.

Naka-off ang opsyon para sa bagong editor; ang *Language server* sa *Mga opsyon > Mga Setting > Language server* ay nag-o-on
nito para sa bawat isa. Kung aling server ang tatakbo para sa aling file ay nasa `lsp.ini`, sa tabi ng `navigator.ini`,
na binubuksan ng *Mga opsyon > I-edit ang language servers file*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Ang bawat seksyon ay isang [file mask](../panels.md#mga-mask-ng-file); ang unang tumutugma sa file ang pumipili ng server.
- Ang `command` ay ang command line ng server. Ang walang laman, o `none`, ay nangangahulugang walang server para sa mga
  file na iyon.
- Ang `language` ay ang pangalan ng wika ayon sa pagkakakilala ng mga server.
- Pinangangalanan ng `roots` ang mga file o folder na nagmamarka ng pinakaitaas na folder ng isang proyekto, hinahanap mula
  sa folder ng file pataas. Isang beses sinisimulan ang server para sa bawat proyekto at ibinabahagi ng bawat file dito,
  at inihihinto isang minuto matapos maisara ang huling file nito.

Inililista ng file ang mga karaniwang server: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` at `jdtls`. Hindi sila bahagi ng Navigator: i-install ang mga gusto mo.
Ang hindi naka-install ay sinasabi nang isang beses, kapag unang humiling ang isang file nito. Mga file lamang sa disk ang
binubuksan sa server; ang file sa remote drive o sa archive ay ine-edit gaya ng dati.
