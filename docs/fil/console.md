# Ang command line at ang console

Sa ilalim ng mga panel ay may command line, at sa likod ng mga window ay may console: isang terminal kung saan tumatakbo ang iyong shell.

## Ang command line

Anumang i-type mo habang hawak ng isang panel ang keyboard ay napupunta sa command line. Pinapatakbo ito ng `Enter` sa shell, sa
direktoryo ng aktibong panel, at lumalabas ang output sa console.

![Ang command line na may 'cat s' na tinype at ang listahan ng dalawang pangalang kumukumpleto rito](shots/completion.svg)

| Key | Ano ang ginagawa nito |
|---|---|
| `Enter` | Patakbuhin ang utos |
| `Ctrl+Enter` | Ilagay sa linya ang pangalan ng file sa ilalim ng cursor |
| `Ctrl+E`, `Ctrl+X` | Ibalik ang nakaraan at ang susunod na utos |
| `Tab` | Kumpletuhin ang salitang tina-type, kapag may teksto ang linya |
| `Esc` | Burahin ang linya |

Habang may teksto ang linya, ine-edit ito ng `Left`, `Right`, `Home` at `End`. Pinapatakbo ng `Enter` sa isang programa sa panel ang programang iyon.

Pagkatapos ng utos, binabasa muli ng mga panel ang kanilang mga direktoryo, at sinusundan ng aktibong panel ang shell kung
nagpalit ng direktoryo ang utos.

## Ang console

Itinatago ng `Ctrl+O` ang mga window at ipinapakita ang console; ibinabalik ng `Ctrl+O` muli ang mga ito. Habang nakatago ang mga window,
ang mga key ay napupunta sa shell, o sa programang tumatakbo rito.

![Ang console: dalawang utos na tinype sa prompt ng shell, ls -l at git status --short, kasama ang output nila, at ang command line sa ibaba](shots/console.svg)

Ang `Shift+PgUp` at `Shift+PgDn` ay nagsa-scroll pabalik sa ipinakita na ng console, at ang `Shift+Up` at `Shift+Down`
ay nagsa-scroll nang isang linya.

Habang may programang tumatakbo sa console, natatanggap nito ang bawat key, kasama ang `F1` at `F10`; lumabas muna sa programa
sa sarili nitong paraan.

## Utos sa isang window

Maaaring tumakbo ang isang utos sa sarili nitong window, sa tabi ng mga panel, sa halip na sa console. Simulan ang command line
sa `&`, o pindutin ang `Shift+Enter` sa halip na `Enter`.

![Isang remote shell sa window na may pamagat na ssh backup@files.example.org: ang pagbati ng server at isang utos na df kasama ang output nito](shots/command-window.svg)

Natatanggap ng programa sa window ang bawat key maliban sa mga naglalabas ng ibang window sa harap. Kapag natapos ito, iniingatan
ng window ang output nito at sinasabi ng pamagat nito kung paano ito natapos; isinasara ito ng `Esc` o `Enter`. Ang pagsara sa window habang
tumatakbo ang programa ay tumatapos sa programa.

Binubuksan ng *Mga utility > Remote shell* ang isang shell sa isang server, sa isang container o sa isang device sa ganoong window.

## Magpatakbo ng utos

Humihingi ang *File > Magpatakbo ng OS Command* ng utos sa isang linyang kapareho ng history ng command line.

- Pinapatakbo ito ng *Sa isang window* sa sarili nitong window, hindi sa console.
- Binubuksan ng *Naka-zoom* ang window na iyon sa buong desktop.
- Pinananatili ng *Modal* ang keyboard sa window na iyon hanggang isara ito.

## Kasaysayan ng mga utos

Inililista ng `Alt+F8`, o *Mga utility > History ng mga Utos*, ang mga utos na tinype mo, ang pinakabago sa dulo.

![Ang kahon ng Kasaysayan ng mga utos: anim na utos, ang una ay may markang iniingatan, at ang mga button na Takbo, Itapon, I-edit, Burahin at Kansela](shots/command-history.svg)

- Pinapatakbo ng *Takbo*, o `Enter`, ang utos sa ilalim ng cursor.
- Inilalagay ito ng *Itapon* sa command line nang hindi pinapatakbo.
- Binabago ito ng *I-edit* sa isang kahon; ang binagong utos ang nagiging pinakabago.
- Inaalis ito ng *Burahin*, o `Del`, sa history.

Ang pag-type sa listahan ay napupunta sa linyang *Filter* sa itaas nito, at ipinapakita ng listahan ang mga utos na naglalaman ng teksto lamang, sa anumang laki ng titik; nililinis ito ng `Esc`, at gayundin ng *X* sa tabi nito.

Hinahanap ng *Mga utility > Fuzzy history search*, `Alt+Shift+F8`, ang mga utos na tinype dito at sa shell gamit ang `fzf`.

## Mga history ng file

Inililista ng `Alt+PgDn` ang mga file na tiningnan dati at ng `Alt+PgUp` ang mga file na na-edit dati; ang mga ito ay ang *History ng View ng File* at
*History ng Edit ng File* sa menu na *Mga Utility*. Binubuksan muli ng *Buksan* ang file sa ilalim ng cursor, at inaalis ito ng *Burahin ang tala*
sa listahan.
