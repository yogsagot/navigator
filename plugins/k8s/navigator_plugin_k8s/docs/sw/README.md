# Kubernetes

Programu-jalizi ya Kubernetes hufungua faili zilizo ndani ya kontena za pod zako kwenye paneli, kama Navigator
inavyofungua za kontena la Docker: zivinjari, zionyeshe na uzihariri, na unakili faili kuingia na kutoka kwa `F5`.
Pia hufungua ganda ndani ya kontena. Huendesha `kubectl` kwa kila hatua, kwa hivyo `kubectl` lazima iwe imesakinishwa
na kusanidiwa kwa klasta yako (`kubectl get pods` hufanya kazi).

## Kufungua pod

`Vifaa > Kiungo > Pod ya Kubernetes...` (au *Pod ya Kubernetes...* chini ya *Kiungo* katika orodha ya
`Alt+F1`/`Alt+F2`) hufungua kidhibiti cha viungo. Chini ya viungo vyako vilivyohifadhiwa huorodhesha kila kontena
linaloendeshwa katika pod za context ya sasa, kama `namespace/pod/container`; chagua moja na bonyeza *Unganisha*.
`Ctrl+R` husoma orodha tena. *Mpya* huhifadhi lililochaguliwa kama kiungo kilichohifadhiwa.

Kutoka kwenye mstari wa amri: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path`, au `nav k8s:///default/` kwa
namespace `default` ya context ya sasa.

## Kinachoonyeshwa

Ngazi tatu za kwanza ni za klasta:

| Wapi | Kinachoorodheshwa |
|---|---|
| Mzizi | Namespace za context |
| Namespace | Pod zake, kila moja na wakati ilipoanza. Pod isiyoendeshwa huorodheshwa, na kuingia ndani yake husema kwa nini |
| Pod | Kontena zake |
| Kontena | Faili zake, kuanzia `/` |

Ndani ya kontena kila kitu hufanya kazi kama katika kontena la Docker: kuonyesha, kuhariri, kunakili kuingia na
kutoka, kuunda folda, kubadilisha majina, kufuta, sifa, viungo. Namespace, pod na kontena zenyewe haziwezi
kubadilishwa kutoka hapa, na faili haliwezi kuhamishwa kutoka kontena moja hadi jingine kwa hatua moja (badala yake
hunakiliwa na la asili kufutwa).

Kontena linahitaji ganda (`sh`) na zana za kawaida (`ls`, `stat`, `cat`) ili faili zake zisomwe. Kontena la
distroless (lililojengwa bila distribusheni) halina chochote kati ya hivyo, na Navigator husema hivyo.

## Ganda ndani ya kontena

`Vifaa > Ganda la mbali > Pod ya Kubernetes...` huchagua kontena katika kidhibiti hicho hicho cha viungo na kufungua
ganda humo (`kubectl exec -it`), katika folda iliyochaguliwa, kwa `bash` kontena likiwa nalo. Dirisha hufungwa
unapoondoka kwenye ganda; hubaki wazi `kubectl` yenyewe ikishindwa, ili uweze kusoma sababu.

## Context

Context ni mwenyeji (host) wa anwani: `k8s://prod/...` hutumia context `prod` ya `kubectl`, na tupu (`k8s:///...`)
hutumia context ya sasa. Jina la context lenye nukta mbili au mikwaju, kama la klasta ya EKS, huandikwa likiwa
limesimbwa katika anwani.
