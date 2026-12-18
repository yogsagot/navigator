# Kubernetes

Kubernetes spraudnis atver panelī failus, kas atrodas jūsu podu konteineros, tāpat kā Navigator atver Docker
konteinera failus: tos var pārlūkot, skatīt un rediģēt, kā arī kopēt failus turp un atpakaļ ar `F5`. Tas atver arī
čaulu konteinerā. Katram solim tas palaiž `kubectl`, tāpēc `kubectl` jābūt instalētai un iestatītai jūsu klasterim
(`kubectl get pods` darbojas).

## Poda atvēršana

`Rīki > Savienojumi > Kubernetes pods...` (vai *Kubernetes pods...* daļā *Savienojumi* lodziņā `Alt+F1`/`Alt+F2`)
atver savienojumu pārvaldnieku. Zem jūsu saglabātajiem savienojumiem tas uzskaita katru strādājošo konteineru
pašreizējā konteksta podos kā `namespace/pod/container`; izvēlieties vienu un nospiediet *Savienot*. `Ctrl+R` nolasa
sarakstu vēlreiz. *Jauns* patur izvēlēto kā saglabātu savienojumu.

No komandrindas: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path` vai `nav k8s:///default/` pašreizējā konteksta
nosaukumvietai `default`.

## Kas tiek rādīts

Pirmie trīs līmeņi ir klastera:

| Kur | Kas tiek uzskaitīts |
|---|---|
| Sakne | Konteksta nosaukumvietas |
| Nosaukumvieta | Tās podi, katrs ar laiku, kad tas startēja. Pods, kas nestrādā, arī ir uzskaitīts, un, ieejot tajā, tiek pateikts, kāpēc |
| Pods | Tā konteineri |
| Konteiners | Tā faili, sākot no `/` |

Konteinera iekšienē viss darbojas tāpat kā Docker konteinerā: skatīšana, rediģēšana, kopēšana turp un atpakaļ,
direktoriju veidošana, pārdēvēšana, dzēšana, atribūti, saites. Pašas nosaukumvietas, podus un konteinerus no šejienes
mainīt nevar, un failu nevar vienā solī pārvietot no viena konteinera uz citu (tā vietā tas tiek nokopēts un oriģināls
izdzēsts).

Lai konteinera failus varētu nolasīt, tajā vajag čaulu (`sh`) un parastos rīkus (`ls`, `stat`, `cat`). Distroless
konteinerā (attēlā bez čaulas un rīkiem) nav neviena no tiem, un Navigator to pasaka.

## Čaula konteinerā

`Rīki > Attālā čaula > Kubernetes pods...` izvēlas konteineru tajā pašā savienojumu pārvaldniekā un atver tur čaulu
(`kubectl exec -it`) izvēlētajā direktorijā, ar `bash`, ja konteinerā tā ir. Logs aizveras, kad jūs izejat no čaulas;
tas paliek atvērts, ja neizdevās pati `kubectl`, lai varētu izlasīt, kāpēc.

## Konteksti

Konteksts ir adreses resursdators: `k8s://prod/...` izmanto `kubectl` kontekstu `prod`, bet tukšs (`k8s:///...`) –
pašreizējo kontekstu. Konteksta nosaukumu ar koliem vai slīpsvītrām, piemēram, EKS klastera, adresē raksta kodētu.
