# Macros

Navigator ten dous tipos de macro: teclas que se graban e se reproducen en calquera parte, e macros escritas nun
ficheiro para o editor.

## Macros de teclas

Unha macro de teclas é a gravación do que se teclea. Hai nove, numeradas do 1 ao 9, e consérvanse dunha sesión á
seguinte.

| Tecla | Que fai |
|---|---|
| `Ctrl+J` `R` `1` a `9` | Comeza a gravar nesa macro |
| `Ctrl+J` `R` e calquera díxito, durante a gravación | Detén a gravación |
| `Ctrl+J` `1` a `9` | Reproduce esa macro |

Prema as teclas unha tras outra: `Ctrl+J`, despois `R`, despois o díxito. Mentres se grava unha macro, `>MACRO<`
aparece xunto ao reloxo.

Grábase todo o que se teclea, e tamén o que se pega, en calquera xanela ou caixa de diálogo. Non se pode comezar nin
deter a gravación mentres hai unha caixa de diálogo aberta; por iso, abra a caixa despois de comezar e péchea antes
de deter.

Mentres un programa se executa na consola ou nunha xanela de ordes, `Ctrl+J` vai para o programa.

## Macros do editor

Unha macro do editor é unha lista de ordes do editor cun nome. `Ctrl+J` `0` no [editor](editor.md) lista as macros
do ficheiro que se está editando e reproduce a que se escolla.

As macros están en `macros.ini`, que se abre con *Opcións > Configuración > Editar ficheiro de macros*. Unha sección
nomea os ficheiros para os que son as súas macros, con máscaras separadas por `;`. A sección `[*]` vale para todos
os ficheiros.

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

Cada liña dunha macro é unha destas:

| Liña | Que fai |
|---|---|
| `PRINT 'text', n` | Teclea o texto, `n` veces; `n` pode omitirse |
| `GOTOXY x, y` | Move o cursor á columna `x` da liña `y`, ambas contadas desde 0 |
| `GOTOX x`, `GOTOY y` | Move só á columna, ou só á liña |
| `MARK n`, `GOTO n` | Fixa o marcador `n`, do 1 ao 9, ou vai a el |
| `Command, n` | Executa unha orde do editor, `n` veces |

En `PRINT`, o texto escríbese entre comiñas simples, e `''` dentro delas é unha comiña. Fóra das comiñas, `^M` é un
carácter de control, aquí `Enter`, e `#13` é un carácter dado polo seu código.

Unha orde escríbese co nome que lle dá DOS Navigator, como `WordLeft`, `MoveUp` ou `DelChar`, ou co seu nome en
`keybindings.ini`, como `word_left`. Un nome descoñecido sáltase, e dicíselle cal foi.

Unha liña que comeza por `;` é un comentario.
