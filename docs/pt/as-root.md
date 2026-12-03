# Trabalhar como root

Quando uma operação no seu disco é recusada por falta de permissão, o Navigator pode repeti-la como root. Ele pede a
sua senha através do `sudo`, ou deixa o `pkexec` pedi-la. A senha não é guardada, mas o acesso root fica aberto por
alguns minutos depois da última operação, e se fecha quando o Navigator é encerrado.

## A pergunta Como root

Quando copiar, mover, excluir, renomear, criar um diretório ou um link, alterar atributos, salvar no editor ou ler um
arquivo é recusado, a mensagem oferece *Como root*: ao lado de *Ignorar* e *Cancelar* quando há mais arquivos com que
continuar, como ao copiar ou excluir, e ao lado de *Cancelar* sozinho nos outros casos. Escolha-o, informe a sua
senha, e a operação é repetida como root -- assim como todas as operações seguintes da mesma tarefa, sem perguntar
de novo.

Entrar num diretório que você não pode ler faz a mesma pergunta. Respondida, o painel lista o diretório como root: o
caminho aparece como `root:///path`, e copiar, excluir, visualizar, editar e o resto funcionam ali como em qualquer
outro lugar. Comandos que seriam executados como você e não como root, como *Para o painel* e *Mostrar links
físicos*, ficam esmaecidos ali. Subir para um diretório que você pode ler leva o painel de volta ao disco.

## Acesso root

*Utilitários > Elevar acesso root* pede a senha uma vez e mantém o acesso root aberto: até ele ser fechado, um
diretório que você não pode ler é aberto como root sem perguntar, e o [console](console.md) executa um shell de root
que acompanha o painel. Enquanto ele estiver aberto, *ROOT* aparece na barra de menus ao lado do relógio, e na barra
de teclas quando a barra de menus está oculta ou o console está à vista.

*Utilitários > Fechar acesso root* -- o mesmo item, renomeado enquanto o acesso root está aberto -- ou um clique em
*ROOT* o fecha: os painéis que estavam navegando como root voltam ao disco, e o console volta ao seu próprio shell.

O acesso root também se fecha sozinho depois de ficar um tempo sem uso, e sempre quando o Navigator é encerrado.

## Configurações

Na página [Sistema](settings.md#sistema) das configurações:

- *Acesso root* escolhe como se tornar root: *Auto* usa o `sudo`, ou então o `pkexec`; *sudo* e *pkexec* usam esse;
  *Nunca oferecer* desativa. Com *Nunca oferecer*, ou sem nenhum dos dois programas instalado, nada oferece *Como
  root*.
- *Root aberto quando ocioso* é por quantos minutos o acesso root fica aberto depois da última operação. Com `0`, ele
  se fecha assim que cada operação termina.

Se o Navigator já está sendo executado como root, nada é oferecido: todas as operações já são do root.
