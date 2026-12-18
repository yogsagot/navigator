# Paciência Klondike

O jogo de paciência para um jogador. Escolha `≡ > Jogos > Paciência Klondike`.

## As regras

O baralho é distribuído em sete colunas, com a última carta de cada uma virada para cima; o resto é o monte, no canto superior esquerdo. Leve todas as 52 cartas para as quatro bases, no canto superior direito: cada uma começa com um Ás e sobe em um só naipe até o Rei.

- Nas colunas, uma carta vai sobre outra um valor acima e da outra cor (um 7 vermelho sobre um 8 preto). Uma sequência montada assim se move junta.
- Uma coluna vazia só aceita um Rei (com o que estiver montado sobre ele).
- Quando as cartas viradas para cima de uma coluna são retiradas, a carta debaixo delas é virada.
- O monte distribui para o descarte ao lado, uma carta por vez ou três (veja Configurar); só a carta de cima do descarte pode ser jogada. Quando o monte acaba, ele recolhe o descarte e distribui de novo.

## Jogar

Com o mouse: clique em uma carta para pegá-la, junto com as cartas sobre ela; clique em uma pilha para colocá-las ali. Clicar no monte compra. Um clique duplo manda a carta para a sua base.

| Tecla | O que faz |
|---|---|
| `Left`, `Right` | Move o cursor de pilha em pilha |
| `1`–`7` | Vai para essa coluna |
| `Up`, `Down` | Em uma coluna, a carta a pegar (e com ela as que estão abaixo dela) |
| `Enter` | Pega, ou coloca na pilha do cursor |
| `Esc` | Devolve o que você pegou (sem nada pego: fecha a janela) |
| `Space` | Compra do monte |
| `F`, `Ins` | Manda a carta do cursor para a sua base |
| `Ctrl+Z`, `Alt+Backspace` | Desfazer |
| `F3` | Jogar o resto: quando todas as cartas estiverem viradas para cima, tudo o que sobrou sobe sozinho |
| `F2` | Nova partida |
| `F4` | Resultados |
| `F5` | Configurar |

O que você pegou aparece em amarelo. As cartas viradas para baixo de uma coluna são dobradas em uma só carta com o número delas. Os movimentos e o tempo aparecem acima da mesa; o relógio começa com o seu primeiro movimento e para enquanto você está em outra janela.

## Recorde

Para cada forma de compra: as partidas jogadas e ganhas, a vitória mais rápida e a vitória com menos movimentos. Uma partida conta como jogada assim que você faz um movimento nela.

## Configurar

*Compra*: *Uma carta por vez* ou *Três cartas por vez (mais difícil)*. OK distribui de novo. Fica guardado em `navigator.ini` como `draw` em `[plugin_klondike]`.
