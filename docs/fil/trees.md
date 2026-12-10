# Mga puno ng direktoryo

Ang puno ay nagpapakita ng mga direktoryo na may mga direktoryo sa loob ng mga ito na nakaindent sa ilalim.

| Key | Ano ang ginagawa nito |
|---|---|
| `Up`, `Down` | Ilipat ang cursor |
| `Right` | Buksan ang direktoryo at pumasok dito |
| `Left` | Pumunta sa direktoryong kinaroroonan nito |
| `+`, `-` o `Space` | Buksan o isara ang direktoryo |
| `*` | Buksan ang bawat direktoryo |
| `Enter` | Piliin ang direktoryo |
| `Ctrl+S` | Maghanap: i-type ang simula ng pangalan; ang `/` ay nagpapatuloy sa loob ng direktoryong natagpuan |

Ipinapakita ng puno ang mga nakatagong direktoryo kapag ipinapakita rin ng panel (`Ctrl+H`).

## Ang puno sa tabi ng panel

Inilalagay ng `Ctrl+T` ang puno sa lugar ng panel na hindi aktibo. Sinusundan nito ang aktibong panel, at sinusundan ito ng panel: ang pagpapahinga ng cursor sa isang direktoryo sa puno ay nagpapakita ng direktoryong iyon sa panel. Kapag walang tsek ang *Kusang palitan ang direktoryo* sa pahinang [File panel](settings.md#file-panel) ng mga setting, ang `Enter` lamang ang gumagawa nito.

![Ang puno ng direktoryo sa lugar ng panel, na may path ng direktoryo at ang bilang ng mga file nito sa ilalim](shots/tree-panel.svg)

## Palitan ang direktoryo

Binubuksan ng `Alt+T` ang puno sa isang box para piliin ang direktoryo ng aktibong panel. Gumagawa ang *MkDir* ng direktoryo sa ilalim ng cursor, at binabasa muli ng *Basahin muli* ang puno.

![Ang box na Choose Directory: ang puno sa kaliwa na nasa src ang cursor, at ang mga button nito sa kanan](shots/change-directory.svg)

## Ang window ng puno

![Ang window na Directory Tree: ang mga direktoryo ng proyekto, nakabukas ang src at nasa ilalim ng cursor, at ang bilang ng mga file dito at ang laki ng mga ito sa ibaba](shots/tree-window.svg)

Binubuksan ng *Disk > Puno ng direktoryo* ang puno sa sarili nitong window sa desktop, na nananatiling bukas habang nagtatrabaho ka sa iba. Ang `Enter` sa isang direktoryo ay ipinapadala roon ang aktibong panel ng aktibong file manager. Ang window ay may sariling menu na *Puno*, na may *Basahin muli* (`Ctrl+R`), *Mabilis na paghahanap* (`Ctrl+S`) at *Isara*; isinasara rin ito ng `Esc`.
