# Sudoku

Preencha a grade de modo que cada linha, cada coluna e cada bloco 3 × 3 tenha os algarismos de 1 a 9, uma vez cada. Escolha `≡ > Jogos > Sudoku`. Cada sudoku é gerado na hora e tem exatamente uma solução.

## Jogar

| Tecla | O que faz |
|---|---|
| Setas | Movem o cursor (passando de uma borda, dá a volta para o outro lado) |
| `1`–`9` | Põe o algarismo; o mesmo algarismo de novo o apaga |
| `Del`, `Backspace`, `0` | Limpa a célula |
| `Ins`, `P` | Modo lápis ligado ou desligado: os algarismos passam a fazer notas |
| `Alt+1`–`Alt+9` | Uma nota, em qualquer modo |
| `F3` | Dica |
| `F6` | Verificar |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Desfazer / Refazer |
| `F2` | Novo sudoku |
| `F4` | Melhores tempos |
| `F5` | Configurar |
| `Esc` | Fecha a janela |

Um clique escolhe uma célula. Os algarismos do próprio sudoku ficam em negrito e não podem ser mudados. Um algarismo que conflita com outro na sua linha, coluna ou bloco aparece em vermelho, e todas as células com o algarismo do cursor ficam marcadas.

**Notas**: algarismos pequenos numa célula (aparecem até três; a linha abaixo da grade lista todas as da célula do cursor). Pôr um algarismo o tira das notas ao redor.

**Dica** preenche uma célula e diz por quê: o único algarismo que cabe nela, ou o único lugar que resta para um algarismo na sua linha, coluna ou bloco. **Verificar** marca as células preenchidas errado, até o seu próximo lance.

## Voltar a um sudoku

Feche a janela, ou saia do Navigator, com um sudoku inacabado, e ele volta como você o deixou (notas, tempo e tudo) na próxima vez que você abrir o Sudoku. `F2` começa um novo em vez disso.

## Melhores tempos

Os dez melhores tempos são guardados para cada dificuldade. Um sudoku resolvido com dica não entra no ranking.

## Configurar

| Dificuldade | O que resolvê-lo exige |
|---|---|
| Fácil | Só células onde um único algarismo cabe; pelo menos 36 algarismos dados |
| Médio | Também algarismos com um só lugar restante numa linha, coluna ou bloco |
| Difícil | Mais do que isso: pares, cadeias ou testar um algarismo |

OK faz um sudoku novo. A dificuldade fica guardada em `navigator.ini` como `difficulty` em `[plugin_sudoku]`.
