# Assistant

Hinihiling ng assistant plugin kay Claude, ang AI model ng Anthropic, na ipaliwanag ang mga file, sumulat ng shell command para sa inilalarawan mo, at sumulat ng mga commit message. Nagpapadala lamang ito ng anuman kapag pinili mo ang isa sa mga command nito, at sinasabi nito kung ano ang ipinapadala bago ang unang request ng isang session.

Kailangan mo ng Anthropic API key, mula sa Claude Console (`console.anthropic.com`). Itakda ito sa `Mga opsyon > Mga Setting > Assistant` gamit ang *API key...*, o sa environment variable na `ANTHROPIC_API_KEY`. Kung naka-log in ang command-line tool ng Anthropic (`ant auth login`), iyon ang ginagamit kapag walang nakatakdang key. Sinisingil ang mga request sa account ng key.

## Mga command

| Command | Saan | Ano ang ginagawa |
|---|---|---|
| *Ipaliwanag ang file na ito* | `Mga Utility > Mga plugin > Assistant`, ang right-click menu ng isang file (sa ilalim ng *Mga Plugin*) | Ipinapadala ang file sa ilalim ng cursor at binubuksan ang paliwanag ni Claude sa viewer: kung ano ang file, kung paano ito binuo, kung ano ang namumukod dito |
| *Ibuod ang file na ito* | Pareho | Ang diwa ng file sa ilang pangungusap at ang mga pangunahing punto nito |
| *Command mula sa paglalarawan...* | `Mga Utility > Mga plugin > Assistant` | Itinatanong kung ano ang dapat gawin ng command, at inilalagay ang command na isinulat ni Claude sa command line, kasama ang isang tala na nagsasabi kung ano ang ginagawa nito. **Hindi ito pinapatakbo**: basahin ito, baguhin kung kailangan, at ikaw mismo ang pumindot ng `Enter` |
| *Magmungkahi ng mensahe (Assistant)...* | Ang Commit window ng git plugin, menu na `Git` | Ipinapadala ang naka-stage (`git diff --cached`) at inilalagay ang mensaheng isinulat ni Claude sa linya ng mensahe. I-edit ito bago ka mag-commit |

Ang mga sagot ng *Ipaliwanag* at *Ibuod* ay mga Markdown page, na itinatago sa cache directory ng Navigator, kaya mabubuksan mo muli ang mga ito mula sa `History ng View ng File`.

## Ano ang ipinapadala

- *Ipaliwanag* at *Ibuod*: ang pangalan ng file at ang teksto nito. Kapag mas malaki ang file kaysa sa limitasyon sa mga setting (256 KiB sa simula), tinatanong ka: maaari mong ipadala ang unang bahagi nito o wala. Hindi ipinapadala ang mga binary file.
- *Command mula sa paglalarawan*: ang itinype mo, ang path ng direktoryo ng aktibong panel, ang pangalan ng iyong shell at ng iyong operating system. Walang pangalan ng file at walang nilalaman ng file.
- *Magmungkahi ng mensahe*: ang mga naka-stage na pagbabago, hanggang sa parehong limitasyon.

Nagtatanong muna ang unang request ng bawat session ng Navigator bago magpadala, at sinasabi kung ano ang ipinapadala at ang model. Walang ipinapadala kapag nagsisimula ang Navigator, kapag inililista ang isang direktoryo, o kapag nagbubukas ka ng file sa viewer.

Kapag tumanggi ang model na sumagot, sinasabihan ka. Sa Opus at Sonnet, dala ng request ang server-side fallback ng Anthropic: kung tumanggi ang isang model dahil sa kaligtasan, ibang model na pinili ng Anthropic ang sasagot sa halip nito, sa loob ng parehong request.

## Mga Setting

`Mga opsyon > Mga Setting > Assistant`:

| Setting | Ano ang ginagawa |
|---|---|
| *Modelo* | Claude Opus 5.5 (ang pinakamahusay, sa simula), Sonnet 5.5 (mas mabilis, kalahati ng presyo) o Haiku 5.5 (ang pinakamabilis at pinakamura) |
| *Effort* | Kung gaano kalaki ang pag-iisip ng model bago sumagot. *Katamtaman* sa simula; mas mabagal at mas mahal ang *Mataas*, mas mabilis ang *Mababa* |
| *Pinakamalaking pansin ng file* | Ang limitasyon, sa KiB, na lampas dito ay tinatanong ka tungkol sa file |
| *Magtanong bago ang unang request ng session* | Kapag naka-off, walang itinatanong maliban kung masyadong malaki ang isang file |
| *API key...* | Itinatakda ang key, na itinatago sa keyring ng desktop kapag may tsek ang *I-save sa keyring*, kung hindi ay sa `navigator.ini` bilang plain text. Inaalis ito ng walang lamang key. Sinasabi ng linya sa tabi nito kung saan galing ang key na ginagamit |
