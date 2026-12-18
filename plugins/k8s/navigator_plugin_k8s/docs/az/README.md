# Kubernetes

Kubernetes plagini pod-larınızın konteynerlərinin içindəki faylları paneldə açır, Navigator-un Docker konteynerinin
fayllarını açdığı kimi: onlara baxın, onları göstərin və redaktə edin, `F5` ilə faylları içəri və çölə köçürün. O,
konteynerdə shell də açır. Hər addım üçün `kubectl` işə salınır, ona görə də `kubectl` quraşdırılmış və klasteriniz
üçün tənzimlənmiş olmalıdır (`kubectl get pods` işləməlidir).

## Pod-un açılması

`Utilitlər > Bağlantı > Kubernetes pod-u...` (və ya `Alt+F1`/`Alt+F2` qutusunda *Bağlantı* altında *Kubernetes
pod-u...*) bağlantı meneceri açır. Saxlanmış bağlantılarınızın altında o, cari context-in pod-larındakı hər işləyən
konteyneri `namespace/pod/container` şəklində göstərir; birini seçin və *Qoşul* düyməsini basın. `Ctrl+R` siyahını
yenidən oxuyur. *Yeni* seçiləni saxlanmış bağlantı kimi saxlayır.

Əmr sətrindən: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path`, yaxud cari context-in `default` namespace-i üçün
`nav k8s:///default/`.

## Nə göstərilir

İlk üç səviyyə klasterə aiddir:

| Harada | Nə göstərilir |
|---|---|
| Kök | Context-in namespace-ləri |
| Namespace | Onun pod-ları, hər biri başladığı vaxtla. İşləməyən pod da göstərilir, ona daxil olanda səbəbi deyilir |
| Pod | Onun konteynerləri |
| Konteyner | Onun faylları, `/` qovluğundan |

Konteynerin içində hər şey Docker konteynerində olduğu kimi işləyir: baxış, redaktə, içəri və çölə köçürmə, qovluq
yaratma, adını dəyişmə, silmə, atributlar, keçidlər. Namespace-lərin, pod-ların və konteynerlərin özləri buradan
dəyişdirilə bilməz, faylı da bir konteynerdən digərinə bir addımda köçürmək olmaz (əvəzində o, kopyalanır və orijinal
silinir).

Konteynerin fayllarının oxunması üçün onda shell (`sh`) və adi alətlər (`ls`, `stat`, `cat`) olmalıdır. Distroless
konteynerdə (əməliyyat sistemi paylanması olmadan qurulmuş) bunların heç biri yoxdur və Navigator bunu deyir.

## Konteynerdə shell

`Utilitlər > Uzaq shell > Kubernetes pod-u...` həmin bağlantı menecerində konteyner seçir və orada shell açır
(`kubectl exec -it`), seçilmiş qovluqda, konteynerdə `bash` varsa onunla. Pəncərə shell-dən çıxanda bağlanır,
`kubectl`-in özü uğursuz olanda isə açıq qalır ki, səbəbini oxuya biləsiniz.

## Context-lər

Context ünvanın hostudur: `k8s://prod/...` `kubectl`-in `prod` context-ini istifadə edir, boş host isə
(`k8s:///...`) cari context-i. İki nöqtə və ya slash olan context adı, məsələn EKS klasterininki, ünvanda kodlaşdırılmış
şəkildə yazılır.
