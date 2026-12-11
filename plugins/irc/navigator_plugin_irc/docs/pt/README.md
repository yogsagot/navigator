# Cliente IRC

![A janela de uma rede IRC: uma aba para o seu status, uma para cada canal e cada conversa privada, as linhas de um canal com os membros ao lado, e a linha onde se digita](shots/irc-channel.svg)

O cliente IRC fala IRC como o mIRC faz: uma janela para cada rede, com uma aba para o status da rede e uma para cada
canal e cada conversa privada (uma *query* no IRC). Os membros de um canal ficam listados ao lado das suas linhas, e
o que se digita na linha de baixo é dito na aba visível, ou executado quando é um `/command`.
*Utilitários > Plugins > Cliente IRC* tem:

| Item | O que faz |
|---|---|
| *Conectar...* | Uma rede guardada, ou um servidor digitado (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) com o apelido a usar |
| *Redes...* | As redes guardadas: seus servidores, apelidos, senhas e os canais em que entram |
| *Transferências* | Os arquivos recebidos e enviados por DCC, quanto falta em cada um ou como terminou |

Uma rede já aberta é trazida para a frente em vez de ser aberta de novo. Um servidor digitado sem porta é alcançado
com TLS na 6697; `+` antes de uma porta pede TLS nela, e a 6697 e a 7000 sempre o têm.

## A janela do IRC

As abas ficam na linha de cima: primeiro o status da rede, depois os canais e as conversas privadas na ordem em que
foram abertos. Uma aba com algo novo fica marcada; um canal em que o cliente já não está aparece entre colchetes. A
linha abaixo das abas é o tópico do canal, ou, no status, o servidor e o seu atraso (lag).

| Tecla | O que faz |
|---|---|
| `Enter` | Dizer o que foi digitado, ou executar o `/command` |
| `Up`, `Down` | O que foi digitado antes nesta aba |
| `Tab` | Completar a palavra antes do cursor: um apelido (os que falaram por último primeiro; no início da linha seguido de `: `), um `#channel` ou um `/command`. `Tab` de novo oferece o seguinte |
| `PgUp`, `PgDn` | Rolar as linhas; com a vista rolada para cima, o que chega é contado no canto inferior direito |
| `Ctrl+End` | Voltar para a linha mais recente |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | A próxima aba, a anterior |
| `Alt+1`...`Alt+9` | A aba com esse número |
| `Ctrl+W` | Fechar a aba: sai-se de um canal, esquece-se uma conversa privada; no status, a janela é fechada |

Cada aba guarda o que ficou digitado pela metade nela. O menu *IRC* da janela tem *Entrar...*, *Conversa privada...*,
*Apelido...*, *Ausente*, *Lista de canais*, as abas, *Conversar em privado* e *Whois do apelido* para o apelido sob o
cursor da lista, *Reconectar*, *Desconectar* e *Fechar*; `Enter` sobre um apelido na lista abre uma conversa privada
com ele. Fechar uma janela conectada pergunta antes e depois sai da rede com a mensagem de saída.

Uma linha que não começa com `/` é dita na aba. Estes comandos são do próprio cliente; qualquer outro é enviado ao
servidor como foi digitado (`/knock #channel` vira `KNOCK #channel`), e `//text` diz o texto, com barra e tudo.

| Comando | O que faz |
|---|---|
| `/join #channel [key]` | Entrar num canal (o `#` pode ser omitido); vários separados por vírgulas |
| `/part [#channel] [reason]` | Sair do canal |
| `/msg nick text`, `/query nick [text]` | Dizer algo em privado; `/query` abre a sua aba |
| `/me text` | Uma ação: *\* me acena* |
| `/notice target text`, `/ctcp nick command` | Uma notice, uma consulta CTCP (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Trocar de apelido |
| `/topic [text]` | Mostrar ou definir o tópico do canal |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Expulsar, banir (um apelido vira `nick!*@*`), os dois |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | Dar ou tirar `@` e `+` |
| `/mode [target] modes`, `/invite nick [#channel]` | Modos; um convite |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Quem é alguém; quem está num canal; os canais do servidor |
| `/away [text]`, `/back` | Ausente com uma mensagem, e de volta |
| `/dcc send nick [file]`, `/dcc chat nick` | Um arquivo enviado, um chat oferecido (veja *DCC* abaixo) |
| `/clear`, `/close` | Esvaziar a aba (aqui, não o seu registro); fechá-la |
| `/quit [reason]` | Sair da rede; a janela fica |
| `/raw line` | Enviar uma linha ao servidor como está |

Negrito e cores enviados por outros são mostrados como o mIRC os mostra (a configuração *Cores do mIRC* os desliga).
Para enviá-los, digite `%B` para negrito, `%C` e um número de cor para cor (`%C4red`), `%I` itálico, `%U` sublinhado,
`%R` inverso, `%O` para encerrar todos, e `%%` para um sinal de porcentagem: `Ctrl+B` e `Ctrl+K` são teclas do
próprio Navigator.

Uma linha que cita o apelido, ou uma das *Palavras em destaque*, é um destaque: é pintada como tal, a sua aba é
marcada, a campainha do terminal toca e, enquanto o terminal não está à frente, uma notificação da área de trabalho o
avisa. Uma mensagem privada conta como um.

## Redes

*Redes...* lista as redes guardadas, em `networks.toml` no diretório de dados do plugin
(`~/.local/share/navigator/plugin-data/irc/`). *Adicionar...* e *Editar...* abrem uma rede:

- *Servidores*: tentados um de cada vez, separados por vírgulas, escritos como *Conectar...* os aceita.
- *Apelido* e *Apelidos alternativos*: o apelido usado, e os tentados quando ele já está em uso (depois, o apelido
  com `_` acrescentado). Deixado vazio, o apelido é o da configuração *Apelido*.
- *Nome de usuário*, *Nome real*: o que o `WHOIS` mostra.
- *SASL*: entrar nos serviços da rede antes de entrar em qualquer canal -- *PLAIN* com a *Conta* (senão o apelido) e
  a sua senha, ou *EXTERNAL* com o *Certificado* do cliente (um arquivo PEM com a sua chave, que o TLS também
  apresenta).
- As senhas de *Servidor*, *SASL* e *NickServ*: guardadas no chaveiro da área de trabalho, nunca no arquivo. Sem
  chaveiro nada é guardado, e as senhas de SASL e NickServ são pedidas ao conectar à rede.
- *Entrar automático*: os canais em que se entra depois de conectar, separados por vírgulas; `#channel key` para um
  com chave.
- *Comandos*: digitados depois de conectar, antes de entrar nos canais: `/mode me +x; /msg HostServ ON`, separados
  por `;`.
- *Identificar-se no NickServ*: `IDENTIFY` enviado ao NickServ depois de conectar, para uma rede sem SASL.
- *Conectar ao iniciar*: conecta quando o Navigator inicia (com a configuração *Conectar ao iniciar* ligada).

Uma conexão que cai é refeita, depois de uma espera que cresce a cada vez, e entra-se de novo nos canais em que se
estava. A um servidor calado por dois minutos pergunta-se se ainda está lá; calado mais dois minutos, ele é deixado e
a conexão é refeita. O que é enviado sai no ritmo do servidor, para que uma colagem longa não seja tomada por flood.

*Opções > Salvar desktop* guarda a janela de cada rede e as suas abas: carregar a área de trabalho conecta de novo e
entra de novo nos canais.

## Registros

As linhas de cada aba são escritas em `logs/NETWORK/TAB/YYYY-MM-DD.log` no diretório de dados do plugin, como texto
simples, uma por linha -- `12:00:05 <ada> morning all` --, que o `F3` mostra. Quando uma aba é aberta de novo, as
suas últimas linhas são lidas de volta dos seus registros, acima de uma linha *Linhas do registro*. *Registro por
aba* desliga os registros.

## DCC

O DCC envia arquivos, e chats, diretamente entre dois clientes, sem o servidor.

- Por um arquivo oferecido pergunta-se, com o seu nome e tamanho. Aceito, ele vai para o *Diretório de downloads* --
  senão para o diretório de downloads da área de trabalho, senão para `downloads` no diretório de dados do plugin --,
  com um nome próprio quando já existe um com esse nome; quando existe um arquivo mais curto com esse nome, pede-se o
  resto dele.
- `/dcc send nick file`, ou *Enviar por IRC DCC...* sobre um arquivo no menu de contexto de um painel, oferece um
  arquivo; `/dcc send nick` sozinho pergunta qual, sugerindo primeiro o arquivo sob o cursor do painel.
- `/dcc chat nick`, ou um chat oferecido e aceito, abre uma aba chamada `=nick`, onde o que se digita vai direto para
  o outro.
- *Transferências* lista cada transferência: recebida (`<-`) ou enviada (`->`), quanto dela, a que velocidade, ou
  como terminou. `Del` cancela a que está sob o cursor.

Atrás de um roteador, o outro cliente precisa conseguir alcançar este: defina as *Portas DCC* (`5000-5010`) e
encaminhe-as para este computador, e o *Endereço DCC* para o endereço que se vê de fora.

## Configurações

*Opções > Configurações > Cliente IRC* tem o *Apelido* e o *Nome real* padrão, a *Mensagem de saída*, as *Palavras
em destaque* (separadas por vírgulas), como a hora de cada linha é mostrada (*Formato da hora*, como `%H:%M`; vazio
para nenhuma), quantas linhas cada aba guarda, e as chaves: *Cores do mIRC*, *Bipe ao destacar*, *Notificar ao
destacar*, *Registro por aba* e *Conectar ao iniciar*; e, do DCC, o *Diretório de downloads*, as *Portas DCC* e o
*Endereço DCC*.
