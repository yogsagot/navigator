# Solitario Klondike

O xogo de paciencia para un só xogador. Escolla `≡ > Xogos > Solitario Klondike`.

## As regras

A baralla repártese en sete columnas, coa última carta de cada unha cara arriba; o resto é o monte, arriba á
esquerda. Hai que levar as 52 cartas ás catro bases, arriba á dereita: cada unha comeza cun Ás e sobe nun mesmo pau
ata o Rei.

- Nas columnas, unha carta vai sobre outra dun valor máis alto e da outra cor (un 7 vermello sobre un 8 negro). Unha
  escaleira formada así móvese xunta.
- Unha columna baleira só admite un Rei (co que estea construído sobre el).
- Cando se levan as cartas cara arriba dunha columna, a carta que había debaixo vólvese cara arriba.
- O monte reparte ao descarte que ten ao seu carón, unha carta cada vez ou tres (vexa Configurar); só se pode xogar a
  carta de enriba do descarte. Cando o monte queda baleiro, recolle o descarte e volve repartir.

## Xogar

Co rato: faga clic nunha carta para collela, xunto coas cartas que ten enriba; faga clic nun montón para deixalas
alí. Un clic no monte rouba. Un dobre clic manda unha carta á súa base.

| Tecla | Que fai |
|---|---|
| `Left`, `Right` | Move o cursor dun montón a outro |
| `1`–`7` | Vai a esa columna |
| `Up`, `Down` | Nunha columna, a carta que se vai coller (e con ela as que ten debaixo) |
| `Enter` | Colle, ou deixa no montón do cursor |
| `Esc` | Devolve o que se colleu (se non hai nada collido: pecha a xanela) |
| `Space` | Rouba do monte |
| `F`, `Ins` | Manda a carta do cursor á súa base |
| `Ctrl+Z`, `Alt+Backspace` | Desfacer |
| `F3` | Poñer o resto: cando todas as cartas están cara arriba, todo o que queda sobe por si só |
| `F2` | Nova partida |
| `F4` | O récord |
| `F5` | Configurar |

O que se colleu móstrase en amarelo. As cartas cara abaixo dunha columna pléganse nunha soa carta co seu número
enriba. Os movementos e o tempo móstranse enriba da mesa; o reloxo arranca co seu primeiro movemento e detense
mentres vostede estea noutra xanela.

## Récord

Para cada forma de roubar: as partidas xogadas e gañadas, a vitoria máis rápida e a vitoria con menos movementos.
Unha partida conta como xogada en canto fai nela un movemento.

## Configurar

Roubar unha carta cada vez, ou tres (máis difícil). Aceptar reparte de novo. Gárdase en `navigator.ini` como `draw`
en `[plugin_klondike]`.
