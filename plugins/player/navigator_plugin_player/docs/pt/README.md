# Player

O plugin player toca música em segundo plano enquanto você trabalha: selecione músicas ou diretórios inteiros num
painel e toque-os, e uma pequena janela mostra a fila. Ele usa o [mpv](https://mpv.io), que precisa estar instalado
(pacote `mpv`); sem ele os comandos ficam acinzentados e dizem isso.

## Reprodução

`Utilitários > Plugins > Fila de reprodução`, ou o menu de clique direito (em *Plugins*) de um arquivo de som ou de
um diretório:

| Comando | O que faz |
|---|---|
| *Tocar seleção* | Toca os arquivos selecionados (ou o que está sob o cursor) agora, no lugar do que estava na fila |
| *Adicionar à fila* | Adiciona-os depois do que está na fila; toca-os se nada estiver tocando |
| *Mostrar player* | Abre a janela da fila |
| *Parar* | Para a reprodução e esvazia a fila |

Um diretório é tocado inteiro, com tudo o que há nele. Listas de reprodução (`.m3u`, `.pls`, `.cue`) são tocadas
como a lista que são.

## O player

A janela mostra o que está tocando, em que ponto está, o volume e a fila (`▶` marca a faixa que está tocando).
Fechá-la deixa a música tocando; *Mostrar player* a abre de novo. Suas teclas:

| Tecla | O que faz |
|---|---|
| `Space` | Pausa, ou volta a tocar |
| `Enter` | Toca a faixa sob o cursor |
| `Ctrl+Right` / `Ctrl+Left` | Próxima faixa / faixa anterior |
| `Right` / `Left` | Avança / volta (5 segundos) |
| `Gray +` / `Gray -` | Aumenta / diminui o volume |
| `Ins` | Adiciona a seleção do painel à fila |
| `Del` | Remove da fila a faixa sob o cursor |

As mesmas estão no menu *Player* da janela e podem ser reatribuídas em `Opções > Configuração > Atalhos de teclado`.

## Quando o Navigator sai

A música para. Com `stop_on_exit` desligado ela continua tocando, e o próximo Navigator retoma a mesma fila.

## Configurações

Em `navigator.ini`, em `[plugin_player]`:

| Configuração | O que faz |
|---|---|
| `enter_plays` | `Enter` num arquivo de som o toca, no lugar do que diz o `extensions.ini` (desligado de início) |
| `stop_on_exit` | A música para quando o Navigator sai (ligado de início) |
| `mpv_options` | Com o que o mpv é iniciado (`--no-video` de início: só som) |
| `seek_seconds` | Quanto `Left` e `Right` avançam ou voltam (5) |
