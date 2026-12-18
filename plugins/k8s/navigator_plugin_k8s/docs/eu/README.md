# Kubernetes

Kubernetes osagarriak zure pod-en edukiontzien barruko fitxategiak panel batean irekitzen ditu, Navigator-ek Docker edukiontzi batekoak irekitzen dituen bezala: arakatu, ikusi eta editatu ditzakezu, eta fitxategiak barrura eta kanpora kopiatu `F5` teklarekin. Shell bat ere irekitzen du edukiontzi batean. Urrats bakoitzean `kubectl` exekutatzen du; beraz, `kubectl` instalatuta eta zure klusterrerako konfiguratuta egon behar da (`kubectl get pods` komandoak funtzionatzen du).

## Pod bat irekitzea

`Tresnak > Esteka > Kubernetes pod-a...` aukerak (edo `Alt+F1`/`Alt+F2` zerrendako *Esteka* zatiko *Kubernetes pod-a...* aukerak) esteka-kudeatzaile bat irekitzen du. Gordetako esteken azpian uneko testuinguruko pod-etan exekutatzen ari den edukiontzi bakoitza zerrendatzen du, `namespace/pod/container` gisa; aukeratu bat eta sakatu *Konektatu*. `Ctrl+R` teklak zerrenda berriro irakurtzen du. *Berria* aukerak aukeratutakoa gordetako esteka gisa gordetzen du.

Komando-lerrotik: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path`, edo `nav k8s:///default/` uneko testuinguruko `default` izen-espaziorako.

## Zer erakusten den

Lehen hiru mailak klusterrarenak dira:

| Non | Zer zerrendatzen den |
|---|---|
| Erroa | Testuinguruko izen-espazioak |
| Izen-espazio bat | Bere pod-ak, bakoitza noiz abiatu zen adierazita. Exekutatzen ari ez den pod-a ere zerrendatzen da, eta bertan sartzean zergatik esaten da |
| Pod bat | Bere edukiontziak |
| Edukiontzi bat | Bere fitxategiak, `/` karpetatik |

Edukiontzi baten barruan dena Docker edukiontzi batean bezala dabil: ikustea, editatzea, barrura eta kanpora kopiatzea, karpetak sortzea, izena aldatzea, ezabatzea, atributuak, estekak. Izen-espazioak, pod-ak eta edukiontziak beraiek ezin dira hemendik aldatu, eta fitxategi bat ezin da urrats bakarrean edukiontzi batetik bestera eraman (horren ordez, kopiatu egiten da eta jatorrizkoa ezabatu).

Edukiontzi batek shell bat (`sh`) eta ohiko tresnak (`ls`, `stat`, `cat`) behar ditu bere fitxategiak irakurtzeko. Distroless edukiontzi batek (banaketarik gabea, aplikazioa bakarrik duena) ez du horietako bat ere, eta Navigator-ek hala esaten du.

## Shell bat edukiontzi batean

`Tresnak > Urruneko shell-a > Kubernetes pod-a...` aukerak edukiontzi bat aukeratzen du esteka-kudeatzaile berean, eta shell bat irekitzen du han (`kubectl exec -it`), aukeratutako karpetan, `bash` erabiliz edukiontziak badu. Leihoa shelletik irteten zarenean ixten da; irekita geratzen da `kubectl` berak huts egin badu, zergatik irakurri ahal izateko.

## Testuinguruak

Testuingurua helbidearen ostalaria da: `k8s://prod/...` helbideak `kubectl`-en `prod` testuingurua erabiltzen du, eta hutsik dagoenak (`k8s:///...`) uneko testuingurua. Bi puntu edo barra dituen testuinguru-izena, EKS kluster batena adibidez, kodetuta idazten da helbidean.
