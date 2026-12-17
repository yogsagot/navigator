# Cliente IRC

![A xanela dunha rede IRC: unha lapela para o seu estado, unha para cada canle e cada conversa privada, as liñas dunha canle cos seus membros ao lado, e a liña onde se escribe](shots/irc-channel.svg)

O cliente IRC fala IRC como o fai mIRC: unha xanela para cada rede, cunha lapela para o estado da rede e outra para
cada canle e cada conversa privada (unha *query* en IRC). Os membros dunha canle aparecen ao lado das súas liñas, e o
que se escribe na liña de abaixo dise na lapela visible, ou execútase se é unha `/command`.
*Utilidades > Complementos > Cliente IRC* ten:

| Elemento | Que fai |
|---|---|
| *Conectar...* | Unha rede gardada, ou un servidor escrito (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) co alcume que se vai usar |
| *Redes...* | As redes gardadas: os seus servidores, alcumes, contrasinais e as canles nas que entran |
| *Transferencias* | Os ficheiros recibidos e enviados por DCC, como vai cada un ou como rematou |

Unha rede xa aberta tráese á fronte en lugar de abrirse outra vez. A un servidor escrito sen porto chégase con TLS no
6697; `+` diante dun porto pide TLS nel, e o 6697 e o 7000 sempre o teñen.

## A xanela de IRC

As lapelas están na liña de arriba: primeiro o estado da rede, despois as canles e as conversas privadas na orde en
que se abriron. Unha lapela con algo novo queda marcada; unha canle na que o cliente xa non está móstrase entre
corchetes. A liña baixo as lapelas é o tema da canle, ou, no estado, o servidor e o seu atraso (lag).

| Tecla | Que fai |
|---|---|
| `Enter` | Di o escrito, ou executa a `/command` |
| `Up`, `Down` | O que se escribiu antes nesta lapela |
| `Tab` | Completa a palabra antes do cursor: un alcume (primeiro os que falaron últimos; ao comezo da liña seguido de `: `), unha `#channel` ou unha `/command`. Outro `Tab` ofrece o seguinte |
| `PgUp`, `PgDn` | Despraza as liñas; coa vista desprazada cara arriba, o que chega cóntase abaixo á dereita |
| `Ctrl+End` | Volve á liña máis recente |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | A lapela seguinte, a anterior |
| `Alt+1`...`Alt+9` | A lapela dese número |
| `Ctrl+W` | Pecha a lapela: sáese dunha canle, esquécese unha conversa privada; no estado, péchase a xanela |

Cada lapela conserva o que se deixou a medio escribir nela. O menú *IRC* da xanela ten *Entrar...*, *Conversa
privada...*, *Alcume...*, *Ausente*, *Lista de canles*, as lapelas, *Falar en privado* e *Whois do alcume* para o
alcume baixo o cursor da lista, *Reconectar*, *Desconectar* e *Pechar*; `Enter` sobre un alcume da lista abre unha
conversa privada con el. Pechar unha xanela conectada pregunta primeiro e despois sae da rede coa mensaxe de saída.

Unha liña que non comeza por `/` dise na lapela. Estas ordes son as do propio cliente; calquera outra envíase ao
servidor tal como se escribe (`/knock #channel` é `KNOCK #channel`), e `//text` di o texto, barra incluída.

| Orde | Que fai |
|---|---|
| `/join #channel [key]` | Entra nunha canle (pódese omitir o `#`); varias separadas por comas |
| `/part [#channel] [reason]` | Sae da canle |
| `/msg nick text`, `/query nick [text]` | Di algo en privado; `/query` abre a súa lapela |
| `/me text` | Unha acción: *\* me saúda* |
| `/notice target text`, `/ctcp nick command` | Unha notice, unha consulta CTCP (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Cambia o alcume |
| `/topic [text]` | Mostra ou pon o tema da canle |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Expulsa, veta (un alcume convértese en `nick!*@*`), as dúas cousas |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | Dá ou quita `@` e `+` |
| `/mode [target] modes`, `/invite nick [#channel]` | Modos; un convite |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Quen é alguén; quen está nunha canle; as canles do servidor |
| `/away [text]`, `/back` | Ausente cunha mensaxe, e de volta |
| `/dcc send nick [file]`, `/dcc chat nick` | Un ficheiro enviado, unha conversa ofrecida (véxase *DCC* máis abaixo) |
| `/clear`, `/close` | Baleira a lapela (aquí, non o seu rexistro); pecha a lapela |
| `/quit [reason]` | Sae da rede; a xanela queda |
| `/raw line` | Envía unha liña ao servidor tal como é |

A negra e as cores que envían outros móstranse como as mostra mIRC (a opción *Cores de mIRC* desactívaas). Para
envialas, escriba `%B` para negra, `%C` e un número de cor para cor (`%C4red`), `%I` cursiva, `%U` subliñado, `%R`
inverso, `%O` para rematalas todas, e `%%` para un signo de porcentaxe: `Ctrl+B` e `Ctrl+K` son teclas do propio
Navigator.

Unha liña que nomea o alcume, ou algunha das *Palabras resaltadas*, é un resaltado: píntase como tal, a súa lapela
márcase, soa o timbre do terminal e, mentres o terminal non está á fronte, unha notificación do escritorio avísao.
Unha mensaxe privada conta como un.

## Redes

*Redes...* lista as redes gardadas, en `networks.toml` no directorio de datos do complemento
(`~/.local/share/navigator/plugin-data/irc/`). *Engadir...* e *Editar...* abren unha rede:

- *Servidores*: próbanse por quendas, separados por comas, escritos como os acepta *Conectar...*.
- *Alcume* e *Alcumes alternativos*: o alcume que se toma, e os que se proban cando xa está ocupado (despois, o
  alcume con `_` engadido). Se se deixa baleiro, o alcume é o da opción *Alcume*.
- *Nome de usuario*, *Nome real*: o que mostra `WHOIS`.
- *SASL*: iniciar sesión nos servizos da rede antes de entrar en ningures -- *PLAIN* coa *Conta* (se non, o alcume) e
  o seu contrasinal, ou *EXTERNAL* co *Certificado* de cliente (un ficheiro PEM coa súa chave, que TLS tamén
  presenta).
- Os contrasinais de *Servidor*, *SASL* e *NickServ*: gardados no chaveiro do escritorio, nunca no ficheiro. Sen
  chaveiro non se garda nada, e os contrasinais de SASL e NickServ pídense ao conectar coa rede.
- *Entrar automático*: as canles nas que se entra unha vez conectado, separadas por comas; `#channel key` para unha
  con chave.
- *Ordes*: escritas unha vez conectado, antes de entrar nas canles: `/mode me +x; /msg HostServ ON`, separadas por
  `;`.
- *Identificarse en NickServ*: `IDENTIFY` enviado a NickServ unha vez conectado, para unha rede sen SASL.
- *Conectar ao iniciar*: conéctase cando arranca Navigator (coa opción *Conectar ao iniciar* activada).

Unha conexión que cae vólvese establecer, tras unha espera que medra cada vez, e vólvese entrar nas canles nas que
se estaba. A un servidor calado durante dous minutos pregúntaselle se segue aí; calado dous minutos máis, déixase e
vólvese conectar. O que se envía sae ao ritmo do servidor, de xeito que un pegado longo non se toma por flood.

*Opcións > Gardar escritorio* garda a xanela de cada rede e as súas lapelas: ao cargar o escritorio vólvese conectar
e entrar nas canles.

## Rexistros

As liñas de cada lapela escríbense en `logs/NETWORK/TAB/YYYY-MM-DD.log` no directorio de datos do complemento, como
texto simple, unha por liña -- `12:00:05 <ada> morning all` --, que `F3` mostra. Cando unha lapela se volve abrir, as
súas últimas liñas léense dos seus rexistros, enriba dunha liña *Liñas do rexistro*. *Rexistro por lapela* desactiva
os rexistros.

## DCC

DCC envía ficheiros, e conversas, directamente entre dous clientes, sen o servidor.

- Por un ficheiro ofrecido pregúntase, co seu nome e tamaño. Aceptado, vai ao *Directorio de descargas* -- se non, ao
  directorio de descargas do escritorio, e se non, a `downloads` no directorio de datos do complemento --, cun nome
  propio cando xa hai un con ese nome; cando hai un ficheiro máis curto con ese nome, pídese o resto.
- `/dcc send nick file`, ou *Enviar por IRC DCC...* sobre un ficheiro no menú contextual dun panel, ofrece un
  ficheiro; `/dcc send nick` só pregunta cal, propondo primeiro o ficheiro baixo o cursor do panel.
- `/dcc chat nick`, ou unha conversa ofrecida e aceptada, abre unha lapela chamada `=nick`, onde o que se escribe vai
  directamente ao outro.
- *Transferencias* lista cada transferencia: recibida (`<-`) ou enviada (`->`), canto leva, a que velocidade, ou como
  rematou. `Del` cancela a que está baixo o cursor.

Detrás dun router, o outro cliente ten que poder chegar a este: poña os *Portos DCC* (`5000-5010`) e redirixaos a
este ordenador, e o *Enderezo DCC* ao enderezo que se ve desde fóra.

## Configuración

*Opcións > Configuración xeral > Cliente IRC* ten o *Alcume* e o *Nome real* predeterminados, a *Mensaxe de saída*, as
*Palabras resaltadas* (separadas por comas), como se mostra a hora de cada liña (*Formato da hora*, como `%H:%M`;
baleiro para ningunha), cantas liñas garda cada lapela, e os interruptores: *Cores de mIRC*, *Pitido ao resaltar*,
*Notificar ao resaltar*, *Rexistro por lapela* e *Conectar ao iniciar*; e, de DCC, o *Directorio de descargas*, os
*Portos DCC* e o *Enderezo DCC*.
