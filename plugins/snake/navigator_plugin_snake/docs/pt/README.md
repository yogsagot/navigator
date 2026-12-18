# Cobrinha

Conduza uma cobra pelo campo até a comida. Cada mordida a deixa um quadrado mais comprida e pontua; bater na parede ou nela mesma termina o jogo. Escolha `≡ > Jogos > Cobrinha`.

## Jogar

O jogo espera a primeira seta. Depois a cobra segue na direção para onde foi virada por último:

| Tecla | O que faz |
|---|---|
| Setas | Viram. Duas viradas rápidas são guardadas as duas, então um retorno em U apertado funciona; virar direto para trás é ignorado |
| `Space`, `F3` | Pausa, ou continua (uma seta também continua) |
| `F2` | Novo jogo |
| `F4` | Melhores pontuações |
| `F5` | Configurar |
| `Esc` | Fecha a janela |

O jogo pausa sozinho sempre que você passa para outra janela. Os pontos, o tamanho da cobra, a velocidade e a melhor pontuação até agora aparecem acima do campo. Preencha o campo inteiro e você vence.

## Pontuação

Uma mordida vale a velocidade (de 1 a 9), o dobro com paredes: jogos mais rápidos e mais difíceis pontuam mais.

## Melhores pontuações

Os dez melhores jogos ficam guardados, com paredes e sem paredes em separado. Um jogo bom o suficiente para a lista pede o seu nome.

## Configurar

| Opção | O que faz |
|---|---|
| Velocidade | De 1 (mais lenta) a 9 |
| Paredes | Com elas, a borda do campo termina o jogo. Sem elas, a cobra sai do outro lado (e pontua a metade) |

OK começa um jogo novo. Os dois ficam guardados em `navigator.ini` em `[plugin_snake]` (`speed`, `walls`).
