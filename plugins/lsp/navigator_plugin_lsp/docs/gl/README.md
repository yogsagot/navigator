# Servidores de linguaxe

Un servidor de linguaxe é un programa que entende unha linguaxe -- Python, C, Rust, Go, TypeScript e outras -- e di
que está mal nun texto mentres se escribe. Coa opción *Editor > Opcións > Servidor de linguaxe* activada, o editor
abre o texto no servidor do seu tipo de ficheiro, envíalle o que se escribe e subliña o que o servidor informa. Coa
opción *Números de liña* activada, unha marca xunto ao número amosa a liña: un erro, un aviso ou unha nota.

O servidor tamén coñece os nomes do texto: onde se define cada un, onde se usa e que é.

| Tecla | Que fai |
|---|---|
| `Alt+Down` | Ir ao seguinte problema, e dar a volta ata o primeiro; a súa mensaxe amósase ao pasar |
| `Alt+Up` | Ir ao anterior |
| `F12` | Ir a onde se define o nome que está baixo o cursor, abrindo o seu ficheiro se é outro -- nun proxecto (o complemento *projects*), nunha lapela da xanela do proxecto; se hai varios lugares, ofrécense nunha caixa |
| `Shift+F12` | Todos os lugares onde se usa o nome que está baixo o cursor, nunha caixa; escolla un para ir a el |
| `Ctrl+Alt+Left` | Volver a onde se tomou o último `F12` ou a última referencia; de novo, ao anterior |
| `Ctrl+Shift+I` | O que o servidor di sobre o nome que está baixo o cursor -- o seu tipo, a súa documentación -- xunto a el, ata a seguinte tecla |
| `Ctrl+Space` | Os nomes que poden ir no cursor, nunha caixa debaixo del; escribir reduce a lista, `Enter` pon o escollido no lugar do nome comezado. Se só hai un, entra de seguida |
| `Ctrl+Shift+Space` | A chamada na que está o cursor: os seus parámetros, co que se está escribindo destacado |
| `Ctrl+Alt+L` | Dar formato ao texto como o fai o servidor: sangrías, espazos en branco, quebras de liña. Cun bloque marcado, só as súas liñas, se o servidor pode |
| `Shift+F6` | Renomear o nome que está baixo o cursor: pide o nome novo e despois cámbiao en todos os sitios onde se usa |
| `Alt+Enter` | O que o servidor ofrece facer aquí -- corrixir o problema que está baixo o cursor, ordenar as importacións -- nunha caixa; escolla unha para facelo |

O que isto cambia cámbiase no editor, nunca directamente no disco: un ficheiro ao que chega o cambio e que non está
aberto ábrese nunha xanela propia, co texto cambiado e sen gardar, para que o poida mirar e gardar -- ou desfacelo
alí, un paso por ficheiro. Unha compleción que precisa unha importación tráea tamén, no mesmo paso de desfacer.

Unha parte vén por si soa mentres se escribe: despois dun `.` ábrese a caixa de nomes, e despois dun `(` os
parámetros da chamada amósanse xunto ao cursor e pasan dun a outro ao teclear as comas -- que
caracteres fan isto depende do servidor.

Todo está en *Editor > Servidor de linguaxe* e, cun clic dereito no texto, en *Ferramentas do servidor de linguaxe*,
con *Problemas* (`Ctrl+Alt+P`), que lista todos os problemas nunha caixa para escoller un. Deter o rato sobre unha
palabra subliñada amosa tamén a súa mensaxe. `Ctrl+Shift+I` e `Ctrl+Shift+Space` só chegan a Navigator nun terminal
que fale o protocolo de teclado de kitty; noutros, use o menú.

A opción está desactivada nun editor novo; *Servidor de linguaxe* en *Opcións > Configuración xeral > Servidor de linguaxe*
actívaa para todos. Que servidor se executa para cada ficheiro dícoo `lsp.ini`, xunto a `navigator.ini`, que se abre
con *Opcións > Editar ficheiro de servidores de linguaxe*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Cada sección é unha [máscara de ficheiros](../panels.md#máscaras-de-ficheiros); a primeira que coincide co ficheiro escolle o
  servidor.
- `command` é a liña de ordes do servidor. Baleira, ou `none`, significa que non hai servidor para eses ficheiros.
- `language` é o nome da linguaxe como o coñecen os servidores.
- `roots` nomea os ficheiros ou cartafoles que marcan o cartafol superior dun proxecto, buscados desde o cartafol do
  ficheiro cara arriba. Iníciase un servidor por proxecto, compartido por todos os ficheiros del, e detense un minuto
  despois de pechar o seu último ficheiro.

O ficheiro lista os servidores habituais: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` e `jdtls`. Non forman parte de Navigator: instale os que queira. Se un
non está instalado, dícese unha soa vez, cando un ficheiro o pide por primeira vez. Só se abren nun servidor os
ficheiros do disco; un ficheiro dunha unidade remota ou dun arquivo edítase como antes.
