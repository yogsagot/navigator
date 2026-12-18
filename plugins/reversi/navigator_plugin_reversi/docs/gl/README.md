# Reversi

Un xogo de taboleiro para dous bandos, as negras e as brancas. Xogue contra o ordenador, ou contra outra persoa no
mesmo teclado. Escolla `≡ > Xogos > Reversi`.

## As regras

Cada xogada pon unha ficha da súa cor nunha casa baleira de modo que encerre unha liña recta (horizontal, vertical ou
diagonal) de fichas do outro bando entre ela e outra ficha súa. Cada ficha encerrada dáse a volta e pasa á súa cor.
Saen as negras. Un bando sen xogada posible pasa; cando ningún dos dous pode xogar, a partida remata e gaña o bando
con máis fichas.

## Xogar

As casas onde pode xogar están marcadas cun punto pequeno.

| Tecla | Que fai |
|---|---|
| Frechas | Moven o cursor |
| `Enter`, `Space` | Xoga na casa do cursor |
| `Ctrl+Z`, `Alt+Backspace` | Desfacer: contra o ordenador, ata a súa última xogada |
| `F2` | Un xogo novo |
| `F4` | O seu balance contra o ordenador |
| `F5` | Configurar |
| `Esc` | Pecha a xanela |

Un clic nunha casa xoga nela. As fichas de cada bando cóntanse enriba do taboleiro. Debaixo del, a xanela indica a
quen lle toca xogar, en que casa xogou o ordenador, cando un bando pasa e quen gañou. A última xogada do ordenador
móstrase sobre outra cor.

## Récord

As partidas que gañou, perdeu e empatou contra o ordenador gárdanse para cada nivel.

## Configurar

| Opción | Que fai |
|---|---|
| Rival | O ordenador, ou outra persoa (xogan por quendas no teclado) |
| Nivel | Fácil (mira unha xogada adiante, e non sempre acerta), Normal (tres xogadas adiante), Forte (pensa ata un segundo por xogada, tan adiante como chegue) |
| Xoga con | Negras, que saen primeiro, ou Brancas |

Aceptar comeza un xogo novo. Gárdanse en `navigator.ini` en `[plugin_reversi]`.
