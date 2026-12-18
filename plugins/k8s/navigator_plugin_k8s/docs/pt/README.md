# Kubernetes

O plugin Kubernetes abre num painel os arquivos dentro dos contêineres dos seus pods, do mesmo modo que o Navigator abre os de um contêiner Docker: navegue por eles, veja-os e edite-os, e copie arquivos para dentro e para fora com `F5`. Ele também abre um shell num contêiner. Ele executa o `kubectl` em cada passo, então o `kubectl` precisa estar instalado e configurado para o seu cluster (`kubectl get pods` funciona).

## Abrir um pod

`Utilitários > Conexão > Pod do Kubernetes...` (ou *Pod do Kubernetes...* em *Conexão* na lista de `Alt+F1`/`Alt+F2`) abre um gerenciador de conexões. Abaixo das suas conexões salvas, ele lista cada contêiner em execução nos pods do contexto atual, como `namespace/pod/container`; escolha um e *Conectar*. `Ctrl+R` lê a lista de novo. *Nova* guarda o escolhido como conexão salva.

Da linha de comando: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path`, ou `nav k8s:///default/` para o namespace `default` do contexto atual.

## O que é mostrado

Os três primeiros níveis são os do cluster:

| Onde | O que é listado |
|---|---|
| A raiz | Os namespaces do contexto |
| Um namespace | Os seus pods, cada um com quando foi iniciado. Um pod que não está em execução também é listado, e entrar nele diz por quê |
| Um pod | Os seus contêineres |
| Um contêiner | Os seus arquivos, a partir de `/` |

Dentro de um contêiner tudo funciona como num contêiner Docker: ver, editar, copiar para dentro e para fora, criar diretórios, renomear, excluir, atributos, links. Os próprios namespaces, pods e contêineres não podem ser alterados daqui, e um arquivo não pode ser movido de um contêiner para outro num só passo (em vez disso, ele é copiado e o original excluído).

Um contêiner precisa de um shell (`sh`) e das ferramentas habituais (`ls`, `stat`, `cat`) para que os seus arquivos sejam lidos. Um contêiner distroless (só o programa, sem distribuição) não tem nenhum deles, e o Navigator diz isso.

## Um shell num contêiner

`Utilitários > Shell remoto > Pod do Kubernetes...` escolhe um contêiner no mesmo gerenciador de conexões e abre um shell lá (`kubectl exec -it`), no diretório escolhido, com `bash` quando o contêiner o tem. A janela fecha quando você sai do shell; ela fica aberta quando o próprio `kubectl` falhou, para que você possa ler por quê.

## Contextos

O contexto é o host do endereço: `k8s://prod/...` usa o contexto `prod` do `kubectl`, e um vazio (`k8s:///...`) o contexto atual. Um nome de contexto com dois-pontos ou barras, como o de um cluster EKS, é escrito codificado no endereço.
