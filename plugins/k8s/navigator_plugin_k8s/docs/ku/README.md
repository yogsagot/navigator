# Kubernetes

Pêveka Kubernetes pelên di hundirê konteynerên podên te de di panelekê de vedike, bi heman awayî ku Navigator yên
konteynereke Docker vedike: tu dikarî li wan bigerî, wan bibînî û biguherînî, û bi `F5` pelan bikişînî hundir û
derxî. Ew di konteynerekê de şêlekê jî vedike. Ew ji bo her gavê `kubectl` dimeşîne, ji ber vê yekê divê `kubectl`
sazkirî û ji bo cluster-a te hatibe mîhengkirin (`kubectl get pods` dixebite).

## Vekirina podekê

`Amûr > Girêdan > Poda Kubernetes...` (an *Poda Kubernetes...* di beşa *Girêdan* a qutiya `Alt+F1`/`Alt+F2` de)
rêvebirê girêdanan vedike. Di bin girêdanên te yên tomarkirî de ew her konteynera ku di podên context-a niha de
dixebite wekî `namespace/pod/container` lîste dike; yekê hilbijêre û *Girêde* bitikîne. `Ctrl+R` lîsteyê dîsa
dixwîne. *Nû* ya hilbijartî wekî girêdaneke tomarkirî dihêle.

Ji rêza fermanê: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path`, an ji bo namespace-a `default` a context-a niha
`nav k8s:///default/`.

## Çi tê nîşandan

Sê astên pêşîn yên cluster-ê ne:

| Li ku | Çi tê lîstekirin |
|---|---|
| Kok | Namespace-ên context-ê |
| Namespace | Podên wê, her yek bi dema ku dest pê kir. Podeke ku naxebite jî tê lîstekirin, û ketina nav wê dibêje çima |
| Pod | Konteynerên wê |
| Konteyner | Pelên wê, ji `/` ve |

Di hundirê konteynerekê de her tişt wekî di konteynereke Docker de dixebite: dîtin, guhertin, kopîkirin bo hundir û
derve, çêkirina peldankan, navguhertin, jêbirin, taybetmendî, girêdan. Namespace, pod û konteyner bi xwe ji vir nayên
guhertin, û pelek bi yek gavê ji konteynerekê nayê birin konteynereke din (li şûna wê ew tê kopîkirin û ya resen tê
jêbirin).

Ji bo ku pelên konteynerekê werin xwendin, divê şêlek (`sh`) û amûrên asayî (`ls`, `stat`, `cat`) tê de hebin.
Konteynereke distroless (wêneyek bê şêl û bê amûr) ji wan tu yek tune, û Navigator vê dibêje.

## Şêlek di konteynerekê de

`Amûr > Şêla dûr > Poda Kubernetes...` di heman rêvebirê girêdanan de konteynerekê hildibijêre û li wir şêlekê
vedike (`kubectl exec -it`), di peldanka hilbijartî de, bi `bash` heke di konteynerê de hebe. Pace dema ku tu ji
şêlê derkevî tê girtin; heke `kubectl` bi xwe têk biçe vekirî dimîne, da ku tu bikarî bixwînî çima.

## Context

Context hosta navnîşanê ye: `k8s://prod/...` context-a `prod` ya `kubectl` bi kar tîne, û ya vala (`k8s:///...`)
context-a niha. Navê context-ekê bi dubendik an xêzikên xwar, wekî yê cluster-eke EKS, di navnîşanê de kodkirî tê
nivîsandin.
