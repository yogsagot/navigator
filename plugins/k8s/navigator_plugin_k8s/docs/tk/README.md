# Kubernetes

Kubernetes plagini pod-laryňyzyň konteýnerleriniň içindäki faýllary Navigator-yň Docker konteýneriniňkini açyşy
ýaly panelde açýar: olary gözden geçiriň, görüň we redaktirläň, `F5` bilen faýllary içine we daşyna göçüriň. Ol
konteýnerde gabyk hem açýar. Her ädim üçin ol `kubectl` işledýär, şonuň üçin `kubectl` gurnalan we klasteriňiz üçin
sazlanan bolmaly (`kubectl get pods` işlemeli).

## Pod-y açmak

`Gurallar > Baglanyşyk > Kubernetes pod...` (ýa-da `Alt+F1`/`Alt+F2` penjiresinde *Baglanyşyk* bölüminiň aşagyndaky
*Kubernetes pod...*) baglanyşyk dolandyryjysyny açýar. Saklanan baglanyşyklaryňyzyň aşagynda ol häzirki kontekstiň
pod-larynda işleýän ähli konteýnerleri `namespace/pod/container` görnüşinde sanawlaýar; birini saýlaň we *Birikmek*
düwmesine basyň. `Ctrl+R` sanawy täzeden okaýar. *Täze* saýlananyny saklanan baglanyşyk edip goýýar.

Buýruk setirinden: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path` ýa-da häzirki kontekstiň `default` at giňişligi
üçin `nav k8s:///default/`.

## Näme görkezilýär

Ilkinji üç dereje klasteriňki:

| Nirede | Näme sanawlanýar |
|---|---|
| Kök | Kontekstiň at giňişlikleri |
| At giňişligi | Onuň pod-lary, her biri haçan başlandygy bilen. Işlemeýän pod hem sanawlanýar, oňa girilende sebäbi aýdylýar |
| Pod | Onuň konteýnerleri |
| Konteýner | Onuň faýllary, `/`-dan başlap |

Konteýneriň içinde hemme zat Docker konteýnerindäki ýaly işleýär: görmek, redaktirlemek, içine we daşyna göçürmek,
bukja döretmek, adyny üýtgetmek, pozmak, atributlar, baglanyşyklar. At giňişliklerini, pod-lary we konteýnerleriň
özlerini bu ýerden üýtgedip bolmaýar, faýly bir konteýnerden beýlekisine bir ädimde göçürip bolmaýar (onuň ýerine ol
göçürilýär we asyl nusgasy pozulýar).

Faýllaryny okamak üçin konteýnerde gabyk (`sh`) we adaty gurallar (`ls`, `stat`, `cat`) bolmaly. Distroless konteýnerde
(diňe programmanyň özi bolan, distributiwsiz şekil) olaryň hiç biri ýok, Navigator muny aýdýar.

## Konteýnerde gabyk

`Gurallar > Uzak gabyk > Kubernetes pod...` şol bir baglanyşyk dolandyryjysynda konteýner saýlaýar we şol ýerde
saýlanan bukjada gabyk açýar (`kubectl exec -it`), konteýnerde `bash` bar bolsa, şony ulanýar. Gabykdan çykanyňyzda
penjire ýapylýar; `kubectl`-yň özi şowsuz bolanda bolsa sebäbini okap bilmegiňiz üçin açyk galýar.

## Kontekstler

Kontekst salgynyň hostudyr: `k8s://prod/...` `kubectl`-yň `prod` kontekstini ulanýar, boş kontekst (`k8s:///...`)
bolsa häzirki konteksti. Iki nokatly ýa-da ýapgyt çyzykly kontekst ady, meselem EKS klasteriniňki, salgyda kodlanyp
ýazylýar.
