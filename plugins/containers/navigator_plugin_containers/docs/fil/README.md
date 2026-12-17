# Mga container at Android

Binubuksan ng Containers and Android plugin sa isang panel ang mga file sa loob ng tumatakbong Docker o Podman container, o sa isang Android phone o tablet: i-browse, tingnan at i-edit ang mga ito, at kopyahin ang mga file papasok at palabas gamit ang `F5`. Nagbubukas din ito ng shell doon. Bawat hakbang ay nagpapatakbo ng command: `docker exec`, `podman exec` o `adb shell`, kaya dapat naka-install ang command. Naka-grey ang entry na kulang ang command, at sinasabi ng tooltip nito kung ano ang dapat i-install.

## Pagbubukas ng container o device

Ang `Mga Utility > Link > Docker container...`, *Podman container...* o *Android device (adb)...* (nasa ilalim din ng *Link* sa kahon ng `Alt+F1`/`Alt+F2`) ay nagbubukas ng link manager gaya ng sa ibang mga protocol. Sa ibaba ng iyong mga naka-save na link, inililista nito kung ano ang naroon ngayon: ang mga tumatakbong container kasama ang kanilang mga image, o ang mga nakakabit na device kasama ang kanilang mga model. Pumili ng isa at pindutin ang *Kumonekta*. Binabasa muli ng `Ctrl+R` ang listahan, at iniingatan ng *Bago* ang napili bilang naka-save na link.

| Linya | Ano ito |
|---|---|
| *Container* | Ang pangalan o ID ng container |
| *User* | Kung sinong user ang gagamitin sa loob ng container (`exec -u`). Kapag walang laman, ang sariling user ng container |
| *Serial* | Ang serial ng device, gaya ng paglista nito ng `adb devices`. May kasama ring port ang device na nasa network |
| *Direktoryo* | Kung saan nagsisimula ang panel. Kapag walang laman, ang working directory ng container, o `/sdcard` sa device |

Mula sa command line: `nav docker://web/srv`, `nav podman://box/` o `nav adb://R58M123ABC/sdcard/DCIM`.

Dapat naka-on ang USB debugging ng device at pinapayagan para sa computer na ito. Ang device na hindi pa ito pinapayagan ay nakalista bilang *unauthorized*; payagan ito sa device, saka subukang muli.

## Ano ang gumagana

Gumagana ang lahat ng pagtingin, pag-edit, pagkopya papasok at palabas, paggawa ng mga direktoryo, pagpapalit ng pangalan, pagbura, mga attribute at mga link, gaya ng sa isang server. Kailangan ng container ng shell (`sh`) at ng mga karaniwang tool (`ls`, `stat`, `cat`) para mabasa ang mga file nito; hindi mabubuksan ang container na binuo nang wala ang mga ito, at sinasabi ito ng Navigator. Kapag huminto ang container habang ipinapakita ito, isinasara ang koneksyon, at bumabalik ang panel sa disk.

## Isang shell doon

Ang `Mga Utility > Remote shell > Docker container...`, *Podman container...* o *Android device (adb)...* ay pumipili ng lugar sa parehong link manager at nagbubukas doon ng shell sa isang window: `docker exec -it` gamit ang login shell ng user, o `adb shell`, sa napiling direktoryo. Nagsasara ang window kapag natapos ang shell, at nananatili ito kapag ang command mismo ang pumalya, para mabasa mo kung bakit.
