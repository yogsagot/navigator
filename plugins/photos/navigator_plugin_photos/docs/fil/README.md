# Mga larawan

Ipinapakita ng photos plugin sa mga panel ang sinasabi ng EXIF ng isang larawan, pinapalitan ang pangalan ng mga larawan ayon sa kung kailan kinunan ang mga ito, at binabago ang maraming larawan nang sabay-sabay. Kailangan nito ang Pillow, ang library ng Python para sa mga larawan (`pip install Pillow`); kung wala ito, naka-gray ang mga command at sinasabi nila iyon.

## Sa mga panel

May tatlong column ang box na *Ayos ng mga Column* (`Alt+K`) para sa detalyadong view, naka-off sa simula:

| Column | Ano ang ipinapakita nito |
|---|---|
| *Kinunan* | Kung kailan kinunan ang larawan, gaya ng itinala ng camera |
| *Camera* | Ang gumawa at modelo ng camera |
| *Pixel* | Ang lapad at taas nito, ayon sa kung paano ito nakikita (ang larawang itinala ng camera bilang nakaikot ay ipinapakitang nakaikot) |

May *ayon sa petsa ng pagkuha* ang `Alt+B` (ayos ng pagkakasunod): ang mga larawan mula sa pinakaluma, pagkatapos ang mga file na hindi nagsasabi kung kailan sila kinunan.

Binabasa lang ang mga larawan habang nakikita ang isa sa mga column na ito, o habang nakaayos ayon sa petsa ng pagkuha ang panel, kaya walang gastos ang plugin sa isang direktoryo kung saan hindi mo ginagamit ang mga ito. Binabasa ang mga larawang JPEG, TIFF, PNG, WebP at (gamit ang mga plugin ng Pillow para sa mga ito) HEIC at AVIF.

## Pagpapalit ng pangalan ayon sa petsa ng pagkuha

Markahan ang mga larawan at piliin ang `Mga Utility > Mga plugin > Mga larawan (EXIF) > Palitan ang pangalan ayon sa petsa ng pagkuha...`, o ang parehong entry sa right-click menu ng isang larawan (sa ilalim ng *Mga Plugin*). Binubuksan nito ang kahon ng maramihang pagpapalit ng pangalan (`Alt+A`) na ang petsa ng pagkuha ng bawat larawan ang oras nito at ang mask ng pangalan ay `[Y]-[M]-[D]_[h][m][s]`, kaya nagiging `2026-07-14_183302.jpg` ang `IMG_4021.jpg`. Naroon ang lahat ng ginagawa ng kahon: baguhin ang mask (`[Y][M][D]_[C:3]`, `[N]_[Y]`...), tingnan ang bawat bagong pangalan bago palitan ang pangalan ng anuman, at i-undo ang pagpapalit ng pangalan gamit ang `Ctrl+Z`. Ang larawang hindi nagsasabi kung kailan ito kinunan ay gumagamit ng oras ng file nito.

Hindi itinatabi bilang sariling mask ng kahon ang mask na sinimulan mo rito: magsisimula ang susunod na `Alt+A` sa huling ginamit mo roon.

## Pagbabago ng mga larawan

Markahan ang mga larawan at piliin ang `Mga Utility > Mga plugin > Mga larawan (EXIF) > Baguhin ang mga larawan...`:

| Pagpipilian | Ano ang ginagawa nito |
|---|---|
| *Ituwid* | Iniikot ang bawat larawan ayon sa kung paano itinala ng camera na hawak ito, kaya tuwid itong nakikita saanman |
| *Paliitin* | Pinapaliit ang larawang ang pinakamahabang gilid ay lampas sa ibinigay na bilang ng pixel; iniiwang gaya ng dati ang mas maliit |
| *Alisin ang metadata* | Inaalis ang EXIF (camera, mga setting, ang lugar kung saan ito kinunan) at ang color profile. Gawin ito bago magbahagi ng mga larawan |
| *Panatilihin ang mga oras ng file* | Pinapanatili ng mga bagong file ang mga oras ng pagbabago ng mga orihinal |
| *Format ng file* | Nagse-save bilang JPEG, PNG, WebP o TIFF, o ang bawat isa sa sarili nitong format |
| *Kalidad* | Para sa JPEG at WebP: halos hindi maibukod ang 95 sa orihinal; mas mababa, mas maliit ang file |
| *Isulat* | Sa ibabaw ng mga orihinal, o bilang mga bagong file na may idinagdag na suffix sa pangalan (`photo_edited.jpg`) |

Bahagyang bumababa ang kalidad ng isang JPEG tuwing ise-save ito muli, anuman ang piliin. Ang pag-convert sa ibang format ay nagsusulat ng bagong file (`photo.png`) at iniiwan ang orihinal. Isinusulat ang bawat larawan nang buo o hindi talaga: ang pumalya ay nakalista sa dulo, at tinatapos ang iba.
