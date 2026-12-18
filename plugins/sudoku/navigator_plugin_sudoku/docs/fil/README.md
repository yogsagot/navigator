# Sudoku

Punan ang grid para may mga digit na 1 hanggang 9 ang bawat row, bawat column at bawat 3 × 3 na box, tig-iisang beses
ang bawat isa. Piliin ang `≡ > Mga laro > Sudoku`. Bagong gawa ang bawat puzzle at iisa lang ang solusyon nito.

## Paglalaro

| Key | Ano ang ginagawa nito |
|---|---|
| Mga arrow | Inililipat ang cursor (paglampas sa gilid, lumilitaw ito sa kabilang panig) |
| `1`–`9` | Inilalagay ang digit; binubura ito ng parehong digit kapag inulit |
| `Del`, `Backspace`, `0` | Binubura ang laman ng cell |
| `Ins`, `P` | Ino-on o ino-off ang Lapis: nagiging mga tala ang mga digit |
| `Alt+1`–`Alt+9` | Isang tala, sa alinmang mode |
| `F3` | Isang pahiwatig |
| `F6` | Suriin |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | I-undo / I-redo |
| `F2` | Isang bagong puzzle |
| `F4` | Ang pinakamabilis na oras |
| `F5` | Ayusin |
| `Esc` | Isara ang window |

Pumipili ng cell ang isang click. Naka-bold ang sariling mga digit ng puzzle at hindi mababago. Ipinapakitang pula ang
digit na sumasalungat sa isa pa sa row, column o box nito, at minamarkahan ang bawat cell na may digit na nasa cursor.

**Mga tala**: maliliit na digit sa isang cell (hanggang tatlo ang ipinapakita; inililista ng linya sa ilalim ng grid
ang lahat ng tala ng cell na nasa cursor). Kapag naglagay ka ng digit, inaalis ito sa mga tala sa paligid nito.

Pinupunan ng **Pahiwatig** ang isang cell at sinasabi kung bakit: ang tanging digit na kasya roon, o ang tanging
natitirang lugar ng isang digit sa row, column o box nito. Minamarkahan ng **Suriin** ang mga cell na mali ang
inilagay, hanggang sa susunod mong galaw.

## Pagbalik sa isang puzzle

Isara ang window, o umalis sa Navigator, habang hindi pa tapos ang puzzle, at babalik ito gaya ng iniwan mo (mga tala,
oras at lahat) sa susunod na buksan mo ang Sudoku. Magsisimula naman ng bago ang `F2`.

## Pinakamabilis

Itinatago ang sampung pinakamabilis na oras para sa bawat hirap. Hindi isinasama sa ranggo ang puzzle na nalutas gamit
ang pahiwatig.

## Ayusin

| Hirap | Ano ang kailangan para malutas ito |
|---|---|
| Madali | Mga cell lang na iisang digit ang kasya; hindi bababa sa 36 na digit ang ibinigay |
| Katamtaman | Pati mga digit na iisang lugar na lang ang natitira sa isang row, column o box |
| Mahirap | Higit pa riyan: mga pares, chain, o pagsubok ng isang digit |

Gumagawa ang OK ng bagong puzzle. Itinatago ito sa `navigator.ini` bilang `difficulty` sa ilalim ng `[plugin_sudoku]`.
