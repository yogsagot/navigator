# Kubernetes

Kubernetes spraudnis attaisa panelī failus, kas ir jiusu podu konteinerūs, tai pat kai Navigator attaisa Docker
konteinera failus: jūs var puorlyukuot, apsavērt i redigēt, i kopēt failus turp i atpakaļ ar `F5`. Tys attaisa ari
čaulu konteinerī. Kotram sūlim tys palaiž `kubectl`, tod `kubectl` ir juobyun instalātai i īstateitai jiusu klasterim
(`kubectl get pods` dorbojās).

## Poda attaiseišona

`Reiki > Savīnuojumi > Kubernetes pods...` (voi *Kubernetes pods...* daļā *Savīnuojumi* lūgā `Alt+F1`/`Alt+F2`)
attaisa savīnuojumu puorvaldnīku. Zam jiusu saglobuotajim savīnuojumim jis puorskaita kotru struoduojūšu konteineru
itūšaļtejuo konteksta podūs kai `namespace/pod/container`; izavielejit vīnu i spīdit *Savīnuot*. `Ctrl+R` vēļreiz
nūlasa sarokstu. *Jauns* patur izavielātū kai saglobuotu savīnuojumu.

Nu komandrindys: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path` voi `nav k8s:///default/` itūšaļtejuo konteksta
nūsaukumvītai `default`.

## Kas teik rōdeits

Pyrmī treis leimeni ir klastera:

| Kur | Kas teik puorskaiteits |
|---|---|
| Sakne | Konteksta nūsaukumvītys |
| Nūsaukumvīta | Juos podi, kotrs ar laiku, kod tys startēja. Pods, kurs nastruoduoj, ari ir puorskaiteits, i, īejūt tymā, teik pasaceits, kuo deļ |
| Pods | Juo konteineri |
| Konteiners | Juo faili, nu `/` |

Konteinera vydā vyss dorbojās tai pat kai Docker konteinerī: apsavieršona, redigēšona, kopēšona turp i atpakaļ,
direktoreju taiseišona, puorsaukšona, dzēšona, atributi, saitis. Pošys nūsaukumvītys, podus i konteinerus nu šejīnis
maineit navar, i failu navar vīnā sūlī puorvītuot nu vīna konteinera iz cytu (tuo vītā tys teik nūkopēts i originals
izdzēsts).

Kab konteinera failus varātu nūlaseit, tymā vajag čaulys (`sh`) i parostūs reiku (`ls`, `stat`, `cat`). Distroless
konteinerī (attālā bez čaulys i reiku) nav nivīna nu tūs, i Navigator tū pasaka.

## Čaula konteinerī

`Reiki > Attuoluo čaula > Kubernetes pods...` izavielej konteineru tymā pošā savīnuojumu puorvaldnīkā i attaisa tur
čaulu (`kubectl exec -it`) izavielātajā direktorejā, ar `bash`, jo konteinerī tuo ir. Lūgs aiztaisuos, kod jius
izejat nu čaulys; tys palik attaiseits, jo naizadeve pate `kubectl`, kab varātu izlaseit, kuo deļ.

## Konteksti

Konteksts ir adresa resursdators: `k8s://prod/...` izmontoj `kubectl` kontekstu `prod`, a tukšs (`k8s:///...`) –
itūšaļtejū kontekstu. Konteksta vuordu ar kolim voi šķeibsvītrom, pīmāram, EKS klastera, adresē raksta kodātu.
