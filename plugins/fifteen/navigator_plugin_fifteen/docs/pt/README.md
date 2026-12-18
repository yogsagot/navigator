# Jogo do quinze

O quebra-cabeça de peças deslizantes: peças numeradas num quadrado com um espaço vazio, que têm de ser deslizadas de
volta à ordem, com o 1 no canto superior esquerdo e o espaço vazio no canto inferior direito. Escolha
`≡ > Jogos > Quinze`.

## Jogar

- Uma tecla de seta desliza para o espaço vazio a peça que está ao lado dele: `Left` move para a esquerda a peça à
  direita do espaço vazio.
- Um clique em qualquer peça na linha ou coluna do espaço vazio desliza essa peça e as peças entre ela e o espaço
  vazio, uma casa cada.
- Uma peça que já está no seu lugar é desenhada noutra cor.

Os movimentos e o tempo são mostrados acima do tabuleiro. O relógio começa com o primeiro movimento e para enquanto
está noutra janela. Todo embaralhamento tem solução.

| Tecla | O que faz |
|---|---|
| `F2` | Um jogo novo |
| `F4` | As melhores pontuações |
| `F5` | Configurar |
| `Esc` | Fecha a janela |

Os mesmos estão no menu *Jogo* da janela e no seu menu do botão direito.

## Melhores pontuações

São guardados os dez melhores jogos para cada tamanho de tabuleiro: os de menos movimentos primeiro, com o tempo ao
lado. Um jogo bom o suficiente para a lista pede o seu nome.

## Configurar

O tamanho do tabuleiro: 3 × 3 (oito peças), 4 × 4 (o clássico quinze), 5 × 5 ou 6 × 6. OK começa um jogo novo nele. É
guardado em `navigator.ini` como `size` em `[plugin_fifteen]`.
