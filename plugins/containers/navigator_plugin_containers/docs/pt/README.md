# Contêineres e Android

O plugin Contêineres e Android abre num painel os arquivos dentro de um contêiner Docker ou Podman em execução, ou num telefone ou tablet Android: navegue por eles, veja-os e edite-os, e copie arquivos para dentro e para fora com `F5`. Ele também abre um shell lá. Cada passo executa um comando: `docker exec`, `podman exec` ou `adb shell`, então o comando precisa estar instalado. Uma entrada cujo comando falta fica acinzentada, e a sua dica diz o que instalar.

## Abrir um contêiner ou um dispositivo

`Utilitários > Conexão > Contêiner Docker...`, *Contêiner Podman...* ou *Dispositivo Android (adb)...* (também em *Conexão* na lista de `Alt+F1`/`Alt+F2`) abre um gerenciador de conexões como o dos outros protocolos. Abaixo das suas conexões salvas, ele lista o que existe agora: os contêineres em execução com as suas imagens, ou os dispositivos conectados com os seus modelos. Escolha um e *Conectar*. `Ctrl+R` lê a lista de novo, e *Nova* guarda o escolhido como conexão salva.

| Linha | O que é |
|---|---|
| *Contêiner* | O nome ou ID do contêiner |
| *Usuário* | Como quem executar dentro do contêiner (`exec -u`). Vazio é o próprio usuário do contêiner |
| *Nº de série* | O número de série do dispositivo, como `adb devices` o lista. Um dispositivo na rede tem também a sua porta |
| *Diretório* | Onde o painel começa. Vazio é o diretório de trabalho do contêiner, ou `/sdcard` num dispositivo |

Da linha de comando: `nav docker://web/srv`, `nav podman://box/` ou `nav adb://R58M123ABC/sdcard/DCIM`.

O dispositivo precisa ter a depuração USB ativada e permitida para este computador. Um dispositivo que ainda não a permitiu aparece como *unauthorized*; permita no dispositivo e tente de novo.

## O que funciona

Ver, editar, copiar para dentro e para fora, criar diretórios, renomear, excluir, atributos e links, tudo funciona como num servidor. Um contêiner precisa de um shell (`sh`) e das ferramentas habituais (`ls`, `stat`, `cat`) para que os seus arquivos sejam lidos; um contêiner construído sem elas não pode ser aberto, e o Navigator diz isso. Um contêiner que para enquanto é mostrado fecha a conexão, e o painel volta ao disco.

## Um shell lá

`Utilitários > Shell remoto > Contêiner Docker...`, *Contêiner Podman...* ou *Dispositivo Android (adb)...* escolhe um lugar no mesmo gerenciador de conexões e abre um shell lá numa janela: `docker exec -it` com o shell de login do usuário, ou `adb shell`, no diretório escolhido. A janela fecha quando o shell termina, e fica quando o próprio comando falhou, para que você possa ler por quê.
