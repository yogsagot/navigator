# Kubernetes

Shtojca Kubernetes hap në një panel skedarët brenda kontejnerëve të pod-eve tuaja, ashtu si Navigator hap skedarët e
një kontejneri Docker: mund t'i shfletoni, t'i shfaqni dhe t'i redaktoni, dhe me `F5` të kopjoni skedarë brenda e
jashtë. Ajo hap edhe një guaskë në një kontejner. Çdo hap e kryen me `kubectl`, ndaj `kubectl` duhet të jetë i
instaluar dhe i konfiguruar për grupimin tuaj (cluster) (`kubectl get pods` funksionon).

## Hapja e një pod-i

`Mjetet > Lidhje > Pod Kubernetes...` (ose *Pod Kubernetes...* nën *Lidhja* në listën `Alt+F1`/`Alt+F2`) hap një
menaxher lidhjesh. Poshtë lidhjeve tuaja të ruajtura ai liston çdo kontejner që po punon në pod-et e kontekstit
aktual, si `namespace/pod/container`; zgjidhni njërin dhe shtypni *Lidhu*. `Ctrl+R` e lexon listën përsëri. *E re*
e mban kontejnerin e zgjedhur si lidhje të ruajtur.

Nga rreshti i komandave: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path`, ose `nav k8s:///default/` për hapësirën e
emrave `default` të kontekstit aktual.

## Çfarë shfaqet

Tri nivelet e para janë të grupimit:

| Ku | Çfarë listohet |
|---|---|
| Rrënja | Hapësirat e emrave të kontekstit |
| Një hapësirë emrash | Pod-et e saj, secili me kohën kur nisi. Një pod që nuk po punon listohet, dhe kur hyni në të thuhet pse |
| Një pod | Kontejnerët e tij |
| Një kontejner | Skedarët e tij, nga `/` |

Brenda një kontejneri gjithçka funksionon si në një kontejner Docker: shfaqja, redaktimi, kopjimi brenda e jashtë,
krijimi i dosjeve, riemërtimi, fshirja, atributet, lidhjet. Vetë hapësirat e emrave, pod-et dhe kontejnerët nuk mund
të ndryshohen nga këtu, dhe një skedar nuk mund të zhvendoset nga një kontejner në një tjetër me një hap (në vend të
kësaj kopjohet dhe origjinali fshihet).

Një kontejner ka nevojë për një guaskë (`sh`) dhe mjetet e zakonshme (`ls`, `stat`, `cat`) që skedarët e tij të
lexohen. Një kontejner distroless (i ndërtuar pa shpërndarje) nuk i ka, dhe Navigator e thotë këtë.

## Një guaskë në një kontejner

`Mjetet > Guaskë e largët > Pod Kubernetes...` zgjedh një kontejner në të njëjtin menaxher lidhjesh dhe hap atje një
guaskë (`kubectl exec -it`), në dosjen e zgjedhur, me `bash` kur kontejneri e ka. Dritarja mbyllet kur dilni nga
guaska; mbetet e hapur kur dështoi vetë `kubectl`, që të mund të lexoni pse.

## Kontekstet

Konteksti është hosti i adresës: `k8s://prod/...` përdor kontekstin `prod` të `kubectl`, dhe një i zbrazët
(`k8s:///...`) kontekstin aktual. Një emër konteksti me dy pika ose me vija të pjerrëta, si ai i një grupimi EKS,
shkruhet i koduar në adresë.
