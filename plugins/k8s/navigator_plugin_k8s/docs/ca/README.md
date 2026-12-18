# Kubernetes

El connector Kubernetes obre en un plafó els fitxers de dins dels contenidors dels vostres pods, de la mateixa manera
que Navigator obre els d'un contenidor Docker: podeu navegar-hi, visualitzar-los i editar-los, i copiar-hi fitxers cap
a dins i cap a fora amb `F5`. També obre un intèrpret en un contenidor. Executa `kubectl` per a cada pas, de manera que
`kubectl` ha d'estar instal·lat i configurat per al vostre clúster (`kubectl get pods` funciona).

## Obrir un pod

`Utilitats > Enllaç > Pod de Kubernetes...` (o *Pod de Kubernetes...* sota *Enllaç* a la llista
d'`Alt+F1`/`Alt+F2`) obre un gestor d'enllaços. Sota els enllaços desats, llista cada contenidor en execució dels pods
del context actual, com a `namespace/pod/container`; trieu-ne un i premeu *Connecta*. `Ctrl+R` torna a llegir la
llista. *Nou* conserva el triat com a enllaç desat.

Des de la línia d'ordres: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path`, o `nav k8s:///default/` per a l'espai de
noms `default` del context actual.

## Què es mostra

Els tres primers nivells són els del clúster:

| On | Què s'hi llista |
|---|---|
| L'arrel | Els espais de noms del context |
| Un espai de noms | Els seus pods, cadascun amb quan es va iniciar. Un pod que no s'està executant també s'hi llista, i en entrar-hi es diu per què |
| Un pod | Els seus contenidors |
| Un contenidor | Els seus fitxers, des de `/` |

Dins d'un contenidor tot funciona com en un contenidor Docker: visualitzar, editar, copiar cap a dins i cap a fora,
crear directoris, canviar el nom, suprimir, els atributs, els enllaços. Els espais de noms, els pods i els contenidors
mateixos no es poden canviar des d'aquí, i un fitxer no es pot moure d'un contenidor a un altre en un sol pas (en lloc
d'això, es copia i se suprimeix l'original).

Un contenidor necessita un intèrpret (`sh`) i les eines habituals (`ls`, `stat`, `cat`) perquè se'n puguin llegir els
fitxers. Un contenidor distroless (construït sense distribució) no en té cap, i Navigator ho diu.

## Un intèrpret en un contenidor

`Utilitats > Intèrpret remot > Pod de Kubernetes...` tria un contenidor al mateix gestor d'enllaços i hi obre un
intèrpret (`kubectl exec -it`), al directori triat, amb `bash` quan el contenidor en té. La finestra es tanca quan
sortiu de l'intèrpret; es queda oberta quan ha fallat el mateix `kubectl`, perquè pugueu llegir-ne el motiu.

## Contextos

El context és l'amfitrió de l'adreça: `k8s://prod/...` fa servir el context `prod` de `kubectl`, i un de buit
(`k8s:///...`), el context actual. Un nom de context amb dos punts o barres, com el d'un clúster d'EKS, s'escriu
codificat a l'adreça.
