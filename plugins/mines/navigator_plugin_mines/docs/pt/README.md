# Campo minado

O jogo do campo minado: alguns quadrados do campo escondem minas. Abra todos os quadrados que não são minas; um quadrado que você abre mostra quantas minas encostam nele. Abra uma mina e o jogo está perdido. Escolha `≡ > Jogos > Campo minado`.

## Jogar

O seu primeiro quadrado nunca é uma mina, e abre uma área de onde começar. Um quadrado sem minas ao redor abre também os vizinhos. Marque com uma bandeira um quadrado de que você tem certeza; o contador acima do campo mostra as minas restantes, menos as suas bandeiras.

| Mouse | O que faz |
|---|---|
| Botão esquerdo | Abre o quadrado. Num número aberto cujas bandeiras já estão todas colocadas, abre todos os outros quadrados ao redor dele |
| Botão direito | Põe uma bandeira no quadrado; de novo, um ponto de interrogação (veja Configurar); de novo, nada |
| Botão do meio | Abre ao redor de um número aberto, como o botão esquerdo faz sobre ele |

| Tecla | O que faz |
|---|---|
| Setas, `Home`, `End`, `PgUp`, `PgDn` | Movem o cursor |
| `Space`, `Enter` | Abre o quadrado, ou ao redor de um número aberto |
| `F`, `Ins` | Bandeira, ponto de interrogação, nada |
| `F2` | Um jogo novo |
| `F4` | Os melhores tempos |
| `F5` | Configurar |
| `Esc` | Fecha a janela |

O relógio começa com o primeiro quadrado e para enquanto você está em outra janela.

## Melhores tempos

Os dez melhores tempos são guardados para cada campo. Um tempo bom o suficiente para a lista pede o seu nome.

## Configurar

| Opção | O que faz |
|---|---|
| Campo | Iniciante (9 × 9, 10 minas), Intermediário (16 × 16, 40 minas), Especialista (30 × 16, 99 minas) ou Personalizado |
| Largura, Altura, Minas | O campo personalizado: de 5 a 30 de largura, de 5 a 16 de altura, pelo menos uma mina e um quadrado livre |
| Pontos de interrogação | O segundo clique direito numa bandeira faz um ponto de interrogação; desligado, ele retira a bandeira |

OK começa um jogo novo. Eles ficam guardados em `navigator.ini` em `[plugin_mines]`.
