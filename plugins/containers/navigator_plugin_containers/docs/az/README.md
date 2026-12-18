# Konteynerlər və Android

Konteynerlər və Android plagini işləyən Docker və ya Podman konteynerinin içindəki, yaxud Android telefon və ya
planşetindəki faylları paneldə açır: onlara baxın, onları göstərin və redaktə edin, `F5` ilə faylları içəri və
çölə köçürün. O, orada shell də açır. Hər addım bir əmr işə salır: `docker exec`, `podman exec` və ya `adb shell`,
ona görə də əmr quraşdırılmış olmalıdır. Əmri olmayan bənd boz olur, onun ipucu isə nəyi quraşdırmaq lazım olduğunu
deyir.

## Konteynerin və ya cihazın açılması

`Utilitlər > Bağlantı > Docker konteyneri...`, *Podman konteyneri...* və ya *Android cihazı (adb)...* (həmçinin
`Alt+F1`/`Alt+F2` qutusunda *Bağlantı* altında) digər protokollarınkı kimi bağlantı meneceri açır. Saxlanmış
bağlantılarınızın altında o, hazırda orada olanları göstərir: işləyən konteynerləri imicləri ilə, yaxud qoşulmuş
cihazları modelləri ilə. Birini seçin və *Qoşul* düyməsini basın. `Ctrl+R` siyahını yenidən oxuyur, *Yeni* isə
seçiləni saxlanmış bağlantı kimi saxlayır.

| Sətir | Nədir |
|---|---|
| *Konteyner* | Konteynerin adı və ya ID-si |
| *İstifadəçi* | Konteynerin içində kimin adından işə salınacağı (`exec -u`). Boş olanda konteynerin öz istifadəçisidir |
| *Seriya №* | Cihazın seriya nömrəsi, `adb devices` onu necə göstərirsə. Şəbəkədəki cihazın portu da olur |
| *Qovluq* | Panelin başladığı yer. Boş olanda konteynerin iş qovluğu, cihazda isə `/sdcard` olur |

Əmr sətrindən: `nav docker://web/srv`, `nav podman://box/` və ya `nav adb://R58M123ABC/sdcard/DCIM`.

Cihazda USB sazlaması açıq olmalı və bu kompüter üçün icazə verilməlidir. Hələ icazə verməmiş cihaz *unauthorized*
kimi göstərilir; cihazda icazə verin, sonra yenidən cəhd edin.

## Nə işləyir

Baxış, redaktə, içəri və çölə köçürmə, qovluq yaratma, adını dəyişmə, silmə, atributlar və keçidlər serverdə olduğu
kimi hamısı işləyir. Konteynerin fayllarının oxunması üçün onda shell (`sh`) və adi alətlər (`ls`, `stat`, `cat`)
olmalıdır; onlarsız qurulmuş konteyner açıla bilməz və Navigator bunu deyir. Göstərildiyi vaxt dayanan konteyner
bağlantını bağlayır və panel diskə qayıdır.

## Orada shell

`Utilitlər > Uzaq shell > Docker konteyneri...`, *Podman konteyneri...* və ya *Android cihazı (adb)...* həmin bağlantı
menecerində bir yer seçir və orada pəncərədə shell açır: istifadəçinin giriş shell-i ilə `docker exec -it`, yaxud
`adb shell`, seçilmiş qovluqda. Pəncərə shell bitəndə bağlanır, əmrin özü uğursuz olanda isə qalır ki, səbəbini
oxuya biləsiniz.
