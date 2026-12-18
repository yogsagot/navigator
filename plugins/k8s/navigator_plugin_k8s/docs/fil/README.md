# Kubernetes

Binubuksan ng Kubernetes plugin sa isang panel ang mga file sa loob ng mga container ng iyong mga pod, gaya ng pagbubukas ng Navigator sa mga file ng isang Docker container: i-browse, tingnan at i-edit ang mga ito, at kopyahin ang mga file papasok at palabas gamit ang `F5`. Nagbubukas din ito ng shell sa isang container. Pinapatakbo nito ang `kubectl` sa bawat hakbang, kaya dapat naka-install ang `kubectl` at naka-set up para sa iyong cluster (gumagana ang `kubectl get pods`).

## Pagbubukas ng pod

Ang `Mga Utility > Link > Kubernetes pod...` (o *Kubernetes pod...* sa ilalim ng *Link* sa kahon ng `Alt+F1`/`Alt+F2`) ay nagbubukas ng link manager. Sa ibaba ng iyong mga naka-save na link, inililista nito ang bawat tumatakbong container sa mga pod ng kasalukuyang context, bilang `namespace/pod/container`; pumili ng isa at pindutin ang *Kumonekta*. Binabasa muli ng `Ctrl+R` ang listahan. Iniingatan ng *Bago* ang napili bilang naka-save na link.

Mula sa command line: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path`, o `nav k8s:///default/` para sa namespace na `default` ng kasalukuyang context.

## Ano ang ipinapakita

Sa cluster ang unang tatlong antas:

| Saan | Ano ang nakalista |
|---|---|
| Ang root | Ang mga namespace ng context |
| Isang namespace | Ang mga pod nito, bawat isa kasama kung kailan ito nagsimula. Nakalista rin ang pod na hindi tumatakbo, at sinasabi kung bakit kapag pinasok ito |
| Isang pod | Ang mga container nito |
| Isang container | Ang mga file nito, mula sa `/` |

Sa loob ng container, gumagana ang lahat gaya ng sa isang Docker container: pagtingin, pag-edit, pagkopya papasok at palabas, paggawa ng mga direktoryo, pagpapalit ng pangalan, pagbura, mga attribute, mga link. Hindi mababago mula rito ang mga namespace, pod at container mismo, at hindi maililipat ang isang file mula sa isang container papunta sa iba sa iisang hakbang (sa halip, kinokopya ito at binubura ang orihinal).

Kailangan ng container ng shell (`sh`) at ng mga karaniwang tool (`ls`, `stat`, `cat`) para mabasa ang mga file nito. Wala ni isa sa mga ito ang distroless na container (walang distribution, ang application lang mismo), at sinasabi ito ng Navigator.

## Isang shell sa container

Ang `Mga Utility > Remote shell > Kubernetes pod...` ay pumipili ng container sa parehong link manager at nagbubukas doon ng shell (`kubectl exec -it`), sa napiling direktoryo, gamit ang `bash` kapag mayroon nito ang container. Nagsasara ang window kapag umalis ka sa shell; nananatili itong bukas kapag ang `kubectl` mismo ang pumalya, para mabasa mo kung bakit.

## Mga context

Ang context ay ang host ng address: ginagamit ng `k8s://prod/...` ang context na `prod` ng `kubectl`, at ng walang laman (`k8s:///...`) ang kasalukuyang context. Ang pangalan ng context na may mga colon o slash, gaya ng sa isang EKS cluster, ay isinusulat nang naka-encode sa address.
