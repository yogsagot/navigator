# Kubernetes

O complemento Kubernetes abre nun panel os ficheiros que hai dentro dos contedores dos seus pods, do mesmo xeito que
Navigator abre os dun contedor Docker: explóreos, visualíceos e edíteos, e copie ficheiros cara a dentro e cara a fóra
con `F5`. Tamén abre un shell nun contedor. Executa `kubectl` para cada paso, así que `kubectl` ten que estar instalado
e configurado para o seu clúster (`kubectl get pods` funciona).

## Abrir un pod

`Utilidades > Ligazón > Pod de Kubernetes...` (ou *Pod de Kubernetes...* baixo *Ligazón* na lista de
`Alt+F1`/`Alt+F2`) abre un xestor de ligazóns. Debaixo das súas ligazóns gardadas lista cada contedor en execución
nos pods do contexto actual, como `namespace/pod/container`; escolla un e prema *Conectar*. `Ctrl+R` le a lista de
novo. *Nova* garda o escollido como ligazón gardada.

Desde a liña de ordes: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path`, ou `nav k8s:///default/` para o espazo de
nomes `default` do contexto actual.

## Que se mostra

Os tres primeiros niveis son os do clúster:

| Onde | Que se lista |
|---|---|
| A raíz | Os espazos de nomes do contexto |
| Un espazo de nomes | Os seus pods, cada un con cando se iniciou. Un pod que non está en execución aparece na lista, e ao entrar nel dise por que |
| Un pod | Os seus contedores |
| Un contedor | Os seus ficheiros, desde `/` |

Dentro dun contedor todo funciona como nun contedor Docker: ver, editar, copiar cara a dentro e cara a fóra, crear
directorios, renomear, eliminar, os atributos e as ligazóns. Os propios espazos de nomes, pods e contedores non se
poden cambiar desde aquí, e un ficheiro non se pode mover dun contedor a outro nun só paso (cópiase e elimínase o
orixinal no seu lugar).

Un contedor necesita un shell (`sh`) e as ferramentas habituais (`ls`, `stat`, `cat`) para que se poidan ler os seus
ficheiros. Un contedor distroless (sen distribución) non ten ningún deles, e Navigator dío.

## Un shell nun contedor

`Utilidades > Shell remoto > Pod de Kubernetes...` escolle un contedor no mesmo xestor de ligazóns e abre alí un
shell (`kubectl exec -it`), no directorio escollido, con `bash` cando o contedor o ten. A xanela péchase cando sae do
shell; queda aberta cando fallou o propio `kubectl`, para que poida ler por que.

## Contextos

O contexto é o servidor do enderezo: `k8s://prod/...` usa o contexto `prod` de `kubectl`, e un baleiro
(`k8s:///...`) o contexto actual. Un nome de contexto con dous puntos ou barras, como o dun clúster de EKS, escríbese
codificado no enderezo.
