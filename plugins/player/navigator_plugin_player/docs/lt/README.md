# Grotuvas

Grotuvo papildinys groja muziką fone, kol dirbate: pažymėkite skydelyje dainas arba ištisus katalogus ir paleiskite
juos, o nedidelis langas rodo eilę. Jis naudoja [mpv](https://mpv.io), kuris turi būti įdiegtas (paketas `mpv`); be jo
komandos yra pilkos ir pasako kodėl.

## Grojimas

`Įrankiai > Papildiniai > Grojimo eilė` arba garso failo ar katalogo kontekstinis meniu (skyriuje *Papildiniai*):

| Komanda | Ką daro |
|---|---|
| *Groti pasirinktus* | Iš karto groja pažymėtus failus (arba tą, ant kurio yra žymeklis) vietoj to, kas buvo eilėje |
| *Pridėti į eilę* | Prideda juos po to, kas jau eilėje; paleidžia juos, jei niekas negroja |
| *Rodyti grotuvą* | Atveria eilės langą |
| *Stabdyti* | Sustabdo grojimą ir ištuština eilę |

Katalogas grojamas visas, su viskuo, kas jame yra. Grojaraščiai (`.m3u`, `.pls`, `.cue`) grojami taip, kaip jie
sudaryti.

## Grotuvo langas

Langas rodo, kas groja, kiek jau sugrota, garsumą ir eilę (`▶` žymi grojamą takelį). Uždarius langą, muzika groja
toliau; *Rodyti grotuvą* jį vėl atveria. Jo klavišai:

| Klavišas | Ką daro |
|---|---|
| `Space` | Pristabdo arba vėl paleidžia |
| `Enter` | Groja takelį, ant kurio yra žymeklis |
| `Ctrl+Right` / `Ctrl+Left` | Kitas / ankstesnis takelis |
| `Right` / `Left` | Persuka pirmyn / atgal (5 sekundes) |
| `Gray +` / `Gray -` | Garsiau / tyliau |
| `Ins` | Prideda skydelio žymėjimą į eilę |
| `Del` | Pašalina iš eilės takelį, ant kurio yra žymeklis |

Tos pačios komandos yra lango meniu *Grotuvas*, o jų klavišus galima pakeisti
`Parinktys > Konfigūracija > Klavišų priskyrimai`.

## Kai Navigator baigia darbą

Muzika sustoja. Kai `stop_on_exit` išjungtas, ji groja toliau, o kitas paleistas Navigator perima tą pačią eilę.

## Nustatymai

Faile `navigator.ini`, skyriuje `[plugin_player]`:

| Nustatymas | Ką daro |
|---|---|
| `enter_plays` | `Enter` ant garso failo jį groja, užuot dariusi tai, ką nurodo `extensions.ini` (iš pradžių išjungtas) |
| `stop_on_exit` | Muzika sustoja, kai Navigator baigia darbą (iš pradžių įjungtas) |
| `mpv_options` | Su kuo paleidžiamas mpv (iš pradžių `--no-video`: tik garsas) |
| `seek_seconds` | Kiek persuka `Left` ir `Right` (5) |
