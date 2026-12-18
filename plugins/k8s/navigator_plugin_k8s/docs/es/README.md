# Kubernetes

El complemento Kubernetes abre en un panel los archivos de los contenedores de sus pods, igual que Navigator abre los de un contenedor Docker: puede explorarlos, verlos y editarlos, y copiar archivos hacia dentro y hacia fuera con `F5`. También abre un shell en un contenedor. Ejecuta `kubectl` en cada paso, así que `kubectl` debe estar instalado y configurado para su clúster (`kubectl get pods` funciona).

## Abrir un pod

`Utilidades > Conexión > Pod de Kubernetes...` (o *Pod de Kubernetes...* bajo *Conexión* en el cuadro de `Alt+F1`/`Alt+F2`) abre un gestor de conexiones. Debajo de sus conexiones guardadas muestra cada contenedor en ejecución de los pods del contexto actual, como `namespace/pod/container`; elija uno y pulse *Conectar*. `Ctrl+R` vuelve a leer la lista. *Nueva* guarda el elegido como conexión guardada.

Desde la línea de órdenes: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path`, o `nav k8s:///default/` para el espacio de nombres `default` del contexto actual.

## Qué se muestra

Los tres primeros niveles son del clúster:

| Dónde | Qué se lista |
|---|---|
| La raíz | Los espacios de nombres del contexto |
| Un espacio de nombres | Sus pods, cada uno con cuándo se inició. Un pod que no está en ejecución aparece en la lista, y al entrar en él se indica por qué |
| Un pod | Sus contenedores |
| Un contenedor | Sus archivos, desde `/` |

Dentro de un contenedor todo funciona como en un contenedor Docker: ver, editar, copiar hacia dentro y hacia fuera, crear directorios, renombrar, borrar, los atributos y los enlaces. Los espacios de nombres, los pods y los contenedores en sí no se pueden cambiar desde aquí, y un archivo no se puede mover de un contenedor a otro en un solo paso (en su lugar se copia y se borra el original).

Un contenedor necesita un shell (`sh`) y las herramientas habituales (`ls`, `stat`, `cat`) para que se puedan leer sus archivos. Un contenedor distroless (sin distribución, solo con la propia aplicación) no tiene ninguno de ellos, y Navigator lo indica.

## Un shell en un contenedor

`Utilidades > Shell remoto > Pod de Kubernetes...` elige un contenedor en el mismo gestor de conexiones y abre allí un shell (`kubectl exec -it`), en el directorio elegido, con `bash` cuando el contenedor lo tiene. La ventana se cierra cuando sale del shell; permanece abierta cuando el propio `kubectl` ha fallado, para que pueda leer por qué.

## Contextos

El contexto es el host de la dirección: `k8s://prod/...` usa el contexto `prod` de `kubectl`, y uno vacío (`k8s:///...`) el contexto actual. Un nombre de contexto con dos puntos o barras, como el de un clúster de EKS, se escribe codificado en la dirección.
