# Reversi

Um jogo de tabuleiro para dois lados, as pretas e as brancas. Jogue contra o computador, ou contra outra pessoa no mesmo teclado. Escolha `≡ > Jogos > Reversi`.

## As regras

Cada jogada põe uma peça da sua cor numa casa vazia de modo que ela prenda uma linha reta (horizontal, vertical ou diagonal) de peças do outro lado entre ela e outra peça sua. Toda peça presa é virada para a sua cor. As pretas começam. Um lado sem jogada passa; quando nenhum dos lados pode jogar, o jogo termina e vence o lado com mais peças.

## Jogar

As casas onde você pode jogar são marcadas com um pontinho.

| Tecla | O que faz |
|---|---|
| Setas | Movem o cursor |
| `Enter`, `Space` | Joga na casa do cursor |
| `Ctrl+Z`, `Alt+Backspace` | Desfazer: contra o computador, volta até a sua última jogada |
| `F2` | Um jogo novo |
| `F4` | O seu placar contra o computador |
| `F5` | Configurar |
| `Esc` | Fecha a janela |

Um clique numa casa joga ali. As peças de cada lado são contadas acima do tabuleiro. Abaixo dele a janela diz de quem é a vez, em que casa o computador jogou, quando um lado passa e quem venceu. A última jogada do computador aparece sobre uma cor diferente.

## Recorde

Os jogos que você ganhou, perdeu e empatou contra o computador são guardados para cada nível.

## Configurar

| Opção | O que faz |
|---|---|
| Adversário | O computador, ou Outra pessoa (vocês se revezam no teclado) |
| Nível | Fácil (olha uma jogada à frente, e nem sempre acerta), Normal (três jogadas à frente), Forte (pensa até um segundo por jogada, tão à frente quanto consegue) |
| Você joga com | Pretas, que começam, ou Brancas |

OK começa um jogo novo. Eles ficam guardados em `navigator.ini` em `[plugin_reversi]`.
