# Conexões

Como colocar um painel num servidor e como as conexões que você usa são guardadas. O que é cada tipo de lugar, e as
outras maneiras de chegar a um, está em [Lugares além do disco](drives.md).

## O gerenciador de conexões

Cada item de *Utilitários > Conexão*, como *SSH (SFTP)* (`Alt+F11`), abre as conexões guardadas para esse protocolo
à esquerda e as linhas de uma conexão à direita.

![A caixa de conexão SSH: três conexões salvas à esquerda, e o nome, o servidor, o usuário, a porta e o diretório da primeira à direita](shots/link-manager.svg)

- A caixa abre com as linhas vazias. Preencha-as e pressione *Conectar* para uma conexão que não é guardada.
- Escolha uma conexão em *Salvas* para colocá-la nas linhas. Um clique duplo conecta a ela.
- *Nova* cria uma conexão guardada, com um nome que você pode sobrescrever. *Salvar* guarda o que você alterou; uma
  conexão alterada é marcada com `*`, e sair dela pergunta se deve salvar. *Excluir* remove a conexão.
- *Conectar* leva o painel ativo para lá. A partir de *Utilitários > Shell remoto*, abre em vez disso um shell numa
  janela.

As linhas são as de [uma conexão](#uma-conexão). Cada uma lembra o que continha antes; `Down` numa linha abre o
histórico dela.

O gerenciador SSH tem mais três:

- *Opções do ssh* são passadas ao `ssh` quando um shell remoto é aberto.
- *Encaminhar* define os [encaminhamentos de porta](#encaminhamentos-de-porta) da conexão.
- *Copiar chave* coloca uma das suas chaves públicas no servidor, para que as conexões seguintes não precisem de
  senha.

O *Configurar* do gerenciador do rclone executa `rclone config` para configurar remotos.

## Uma conexão

![A caixa de conexão SSH preenchida: servidor, usuário, porta, diretório e nome, e Manter na lista de conexões](shots/connect.svg)

| Linha | O que é |
|---|---|
| *Servidor* | O nome ou endereço do servidor. Para SSH, um nome `Host` de `~/.ssh/config` funciona, e o que o arquivo diz preenche um usuário e uma porta deixados vazios |
| *Usuário* | O usuário com que conectar |
| *Porta* | A porta, quando não é a usual do protocolo |
| *Diretório* | Onde o painel começa no servidor |
| *Nome* | O nome com que a conexão é guardada |

As linhas diferem um pouco entre os protocolos: uma conexão FTP tem *Criptografar com TLS*, que a torna FTPS, e um
lugar GVfs/KIO tem só um *Nome* e um *URI*.

*Manter na lista de conexões* salva a conexão com o seu nome, para conectar de novo num só passo.

## Senhas e frases-senha

A senha de um servidor, ou a frase-senha de uma chave privada, é pedida quando a conexão precisa de uma. *Salvar no
chaveiro* a guarda no chaveiro da área de trabalho, para que não seja pedida de novo. Só aparece onde há um chaveiro
para guardá-la.

## Uma chave de host desconhecida

Na primeira vez que você se conecta a um servidor SSH, a chave de host dele não está em `~/.ssh/known_hosts`, e você
é consultado se deve continuar, como o `ssh` pergunta.

![A pergunta Servidor SSH desconhecido: o servidor, o tipo e a impressão digital da chave, e os botões Aceitar, Salvar e Cancelar](shots/host-key.svg)

- *Aceitar* confia na chave só para esta conexão.
- *Salvar* também a grava em `~/.ssh/known_hosts`, para que você não seja consultado de novo.
- *Cancelar* não conecta.

Antes de aceitar, compare a impressão digital mostrada com uma que você recebeu do administrador do servidor.

## Encaminhamentos de porta

*Encaminhar* no gerenciador SSH lista os encaminhamentos de porta de uma conexão. *Adicionar*, *Editar* e *Excluir*
alteram a lista, que é guardada com a conexão quando você a salva.

![A caixa Encaminhamentos de porta: dois encaminhamentos locais, um remoto e um dinâmico SOCKS, com Adicionar, Editar e Excluir](shots/port-forwards.svg)

| Tipo | O que faz |
|---|---|
| *Local (-L)* | Uma porta nesta máquina leva ao destino, alcançado a partir do servidor |
| *Remoto (-R)* | Uma porta no servidor leva ao destino, alcançado a partir desta máquina |
| *Dinâmico, SOCKS (-D)* | Uma porta nesta máquina é um proxy SOCKS através do servidor |

*Endereço de escuta* e *Porta de escuta* são a ponta que espera as conexões, e *Servidor de destino* e *Porta de
destino*, para onde elas são enviadas. Um encaminhamento dinâmico não tem destino.

## Conexões salvas

*Utilitários > Conexões salvas* lista numa só caixa as conexões guardadas de todos os protocolos. *Conectar* abre a
que está sob o cursor, *Editar* a altera, *Adicionar* cria uma nova e *Excluir* a remove. As alterações são
guardadas quando você sai com *OK*.

![A caixa Conexões salvas: cinco conexões por SFTP, FTP, SMB e S3, cada uma com nome, protocolo e servidor](shots/saved-links.svg)

*Utilitários > Desconectar*, `Alt+H`, fecha uma conexão; um painel que a mostrava volta ao disco.
