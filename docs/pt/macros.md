# Macros

O Navigator tem dois tipos de macro: teclas que você grava e reproduz em qualquer lugar, e macros escritas em um
arquivo para o editor.

## Macros de teclas

Uma macro de teclas é uma gravação do que você digita. Há nove, numeradas de 1 a 9, e elas são mantidas de uma sessão
para a seguinte.

| Tecla | O que faz |
|---|---|
| `Ctrl+J` `R` `1` a `9` | Começa a gravar nessa macro |
| `Ctrl+J` `R` e qualquer dígito, durante a gravação | Para a gravação |
| `Ctrl+J` `1` a `9` | Reproduz essa macro |

Pressione as teclas uma depois da outra: `Ctrl+J`, depois `R`, depois o dígito. Enquanto uma macro está sendo
gravada, `>MACRO<` aparece ao lado do relógio.

Tudo o que você digita é gravado, e também o que você cola, em qualquer janela ou caixa de diálogo. A gravação não
pode ser iniciada nem parada enquanto uma caixa de diálogo está aberta, então abra a caixa depois de começar e feche-a
antes de parar.

Enquanto um programa está em execução no console ou em uma janela de comando, `Ctrl+J` vai para o programa.

## Macros do editor

Uma macro do editor é uma lista de comandos do editor com um nome. `Ctrl+J` `0` no [editor](editor.md) lista as
macros do arquivo em edição e reproduz a que você escolher.

As macros ficam em `macros.ini`, que *Opções > Configuração > Editar macros* abre. Uma seção indica os arquivos aos
quais as suas macros se destinam, com máscaras separadas por `;`. A seção `[*]` vale para todos os arquivos.

```ini
[*]
MACRO Date and time
  InsertDate
  PRINT ' '
  InsertTime
ENDMACRO

[*.c;*.h]
MACRO Block
  PRINT '{'^M'}'
  MoveUp
ENDMACRO
```

Cada linha de uma macro é uma destas:

| Linha | O que faz |
|---|---|
| `PRINT 'text', n` | Digita o texto `n` vezes; `n` pode ser omitido |
| `GOTOXY x, y` | Move o cursor para a coluna `x` da linha `y`, ambas contadas a partir de 0 |
| `GOTOX x`, `GOTOY y` | Move só para a coluna, ou só para a linha |
| `MARK n`, `GOTO n` | Define o marcador `n`, de 1 a 9, ou vai até ele |
| `Command, n` | Executa um comando do editor `n` vezes |

Em `PRINT`, o texto é escrito entre aspas simples, e `''` dentro delas é uma aspa. Fora das aspas, `^M` é um caractere
de controle, aqui `Enter`, e `#13` é um caractere dado pelo seu código.

Um comando é escrito pelo nome que o DOS Navigator lhe dá, como `WordLeft`, `MoveUp` ou `DelChar`, ou pelo seu nome em
`keybindings.ini`, como `word_left`. Um nome desconhecido é ignorado, e você é avisado de qual foi.

Uma linha que começa com `;` é um comentário.
