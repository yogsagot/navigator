# Copiar e colar no Navigator

Copiar e colar dentro de um programa de terminal é menos simples do que parece. O Navigator não tem uma janela
própria, por isso não pode falar diretamente com a área de transferência da sua área de trabalho como faz um editor
gráfico. Ele tem duas maneiras de alcançá-la:

- **Uma pequena ferramenta de área de transferência** instalada no seu computador (`xclip` ou `xsel` no X11,
  `wl-clipboard` no Wayland). O Navigator entrega o texto à ferramenta, e a ferramenta o coloca na área de
  transferência. Esta é a maneira confiável.
- **O seu terminal.** O Navigator pode pedir ao terminal que coloque texto na área de transferência ou que o leia de
  volta. Alguns terminais fazem isso, alguns perguntam antes a você, e alguns ignoram o pedido por completo.

Além disso, os terminais reservam algumas teclas para si, de modo que uma tecla que copia em um terminal pode nunca
chegar ao Navigator em outro. Este guia explica o que funciona onde e como configurar tudo para que simplesmente
funcione.

## Início rápido

1. **Instale uma ferramenta de área de transferência.** Descubra que tipo de sessão de área de trabalho você está
   usando:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Depois instale a ferramenta correspondente:

   | Sessão    | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   O `xsel` funciona tão bem quanto o `xclip`; você só precisa de um deles.

2. **No editor, use Ctrl+C, Ctrl+X e Ctrl+V.** Elas funcionam em todos os terminais testados até agora.

3. **Se você usa o Ghostty**, acrescente estas linhas a `~/.config/ghostty/config` (ou `config.ghostty`) e reinicie o
   Ghostty:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

É tudo de que a maioria das pessoas precisa. O resto deste guia são os detalhes por trás disso. Está executando o
Navigator em um servidor via ssh? Veja [Em um servidor remoto via ssh](#em-um-servidor-remoto-via-ssh).

## Teclas

As teclas dependem de onde você está no Navigator.

### No editor (F4)

| Para                                       | Pressione                           |
|--------------------------------------------|-------------------------------------|
| Copiar                                     | **Ctrl+C**, Ctrl+Ins ou Ctrl+Alt+C  |
| Recortar                                   | **Ctrl+X**, Shift+Del ou Ctrl+Alt+X |
| Colar                                      | **Ctrl+V**, Shift+Ins ou Ctrl+Alt+V |
| Apagar o bloco marcado sem copiá-lo        | Ctrl+Del                            |

As quatro também estão no topo do menu **Editor** (na barra de menus enquanto um editor está ativo).

Copiar e Recortar atuam sobre o bloco marcado. Para marcar um bloco, mantenha Shift pressionada enquanto move o
cursor, ou arraste com o mouse.

Há três conjuntos de teclas porque nenhum conjunto sozinho funciona em todo lugar:

- **Ctrl+Ins / Shift+Del / Shift+Ins** são as teclas originais do DOS Navigator. Alguns terminais reservam Ctrl+Ins e
  Shift+Ins para si (veja [Notas sobre terminais](#notas-sobre-terminais)).
- **Ctrl+C / Ctrl+X / Ctrl+V** são as teclas que todos os outros programas usam.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** são um conjunto reserva, caso o seu terminal ou a sua área de trabalho
  tome os outros dois.

> **Vindo do DOS Navigator?** O editor dele usava Ctrl+C, Ctrl+X e Ctrl+V para Page Down, cursor para baixo e a
> alternância entre inserção e sobrescrita (teclas do WordStar). O Navigator as usa para a área de transferência.
> PgDn, Down e Ins continuam fazendo essas tarefas. As outras teclas do WordStar (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S e
> assim por diante) também não vêm atribuídas por padrão; carregue `keybindings_wordstar.ini` em
> Opções > Configuração > Atalhos de teclado > Carregar para tê-las de volta, ou `keybindings_dn151.ini` para ter
> também os Ctrl+C/X/V do DN.

### Nas linhas de entrada das caixas de diálogo e na linha de comando

| Para     | Pressione                                                                                            |
|----------|------------------------------------------------------------------------------------------------------|
| Copiar   | Ctrl+Ins: copia a seleção, ou a linha inteira se nada estiver selecionado. Ctrl+C copia uma seleção. |
| Recortar | Shift+Del                                                                                            |
| Colar    | Shift+Ins ou Ctrl+V                                                                                  |

Para selecionar texto em uma linha, mantenha Shift pressionada e mova o cursor, ou arraste com o mouse.

Na linha de comando abaixo dos painéis, **Ctrl+E e Ctrl+X voltam e avançam pelo histórico de comandos**, por isso
Ctrl+X não recorta ali.

### No console (Ctrl+O)

Selecione texto arrastando com o mouse, ou dê um clique duplo em uma palavra. Depois:

| Para   | Pressione                                                                     |
|--------|-------------------------------------------------------------------------------|
| Copiar | Ctrl+Ins, ou Ctrl+C quando nenhum programa está em execução                   |
| Colar  | A tecla de colar do próprio terminal (geralmente Ctrl+Shift+V), ou um clique do meio |

Quando um programa está em execução no console, Ctrl+C vai para esse programa (geralmente para interrompê-lo), como
seria de esperar. O texto que você cola também vai para o programa em execução.

### Outras maneiras de copiar

- **Calculadora**: o botão *Copiar* (Clássica) e *Calculadora > Copiar* (em todas as faces) colocam o resultado na área
  de transferência.
- **Captura de tela** (Alt+Shift+Ins): mova e redimensione a área com as setas e Shift+setas, depois pressione
  Enter para copiar essa parte da tela como texto -- ou desenhe a área arrastando com o mouse, e ela é copiada quando
  você solta o botão. Esc ou um clique direito sai sem copiar.
- **Soma de coluna** (Alt+Ins no editor, com os blocos verticais ligados): soma os números da coluna marcada e coloca o
  total na área de transferência.

## O mouse e a seleção primária

No Linux há, na verdade, duas áreas de transferência:

- a **área de transferência**, preenchida por Copiar e lida por Colar;
- a **seleção primária**, preenchida simplesmente ao selecionar texto e colada com o botão do meio do mouse.

O Navigator segue a mesma convenção. Quando você arrasta sobre texto no editor, no console ou em uma linha de entrada,
ele se torna a seleção primária, e um **clique do meio** cola a seleção primária. Um **clique duplo** seleciona uma
palavra.

Como o próprio Navigator usa o mouse, a seleção com o mouse do seu terminal fica fora de alcance enquanto o Navigator
está em execução. Para usá-la mesmo assim (para selecionar texto à maneira do terminal ou para chegar ao menu de
clique direito dele), **mantenha Shift pressionada** ao arrastar ou clicar. Isso funciona na maioria dos terminais.

## A colagem do próprio terminal

O seu terminal tem a sua própria tecla de colar, geralmente **Ctrl+Shift+V**, e um item Paste no menu dele. Essa
colagem é feita pelo terminal: ele digita no Navigator o conteúdo da área de transferência da área de trabalho como se
você o tivesse digitado. Funciona quaisquer que sejam as configurações do Navigator e haja ou não uma ferramenta de
área de transferência instalada.

É por isso que colar texto copiado em outro programa pode funcionar bem enquanto copiar *para fora* do Navigator não
funciona: a primeira direção é tarefa do terminal, a segunda é do Navigator.

## A configuração "Área de transf. do sistema"

**Opções > Configuração > Sistema > Área de transf. do sistema**

- **Ligada** (o padrão): Copiar coloca o texto na área de transferência da sua área de trabalho, para que outros
  programas possam colá-lo, e Colar lê a área de transferência da área de trabalho.
- **Desligada**: o Navigator mantém uma área de transferência privada, própria, como fazia o DOS Navigator. Nada do que
  você copia sai do Navigator. A colagem do próprio terminal (Ctrl+Shift+V) continua trazendo o que estiver na área de
  transferência da área de trabalho.

O Navigator sempre guarda a sua própria cópia da última coisa que você copiou, seja qual for essa configuração.

## Notas sobre terminais

Alguns terminais reservam teclas para si antes que o Navigator as veja, e eles diferem quanto a deixar ou não um
programa usar a área de transferência.

| Terminal                                  | Reserva para si                               | Deixa o Navigator usar a área de transferência | O que fazer                               |
|-------------------------------------------|-----------------------------------------------|------------------------------------------------|-------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Copiar: sim. Colar: pergunta antes a você      | Desatribuir as teclas (abaixo)            |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (não pode ser alterado)   | Não                                            | Instalar uma ferramenta de área de transferência; usar Ctrl+C/X/V |
| **PyCharm e outros terminais JetBrains**  | –                                             | Não                                            | Instalar uma ferramenta de área de transferência |

### Ghostty

Por padrão, o Ghostty usa **Ctrl+Ins** para copiar a sua própria seleção e **Shift+Ins** para colar a seleção
primária, então essas teclas nunca chegam ao Navigator. Ele também usa Shift+PgUp, Shift+PgDn, Shift+Home e Shift+End
para rolar, e o editor precisa delas para marcar texto. Acrescente isto ao arquivo de configuração do Ghostty e
reinicie o Ghostty (feche todas as janelas; uma nova aba não basta):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

Você ainda pode copiar e colar no próprio Ghostty com Ctrl+Shift+C e Ctrl+Shift+V.

O Ghostty pede permissão antes que um programa possa *ler* a área de transferência. Se você não tem nenhuma ferramenta
de área de transferência instalada, o Navigator não espera a sua resposta e cola a sua própria última cópia. Para
deixar o Navigator ler a área de transferência sem perguntar, acrescente:

```
clipboard-read = allow
```

Para ver quais teclas o Ghostty atribui, execute `ghostty +list-keybinds --default`.

### xfce4-terminal, GNOME Terminal, Tilix

Esses terminais são todos construídos sobre a mesma biblioteca (VTE), que trata ela mesma de **Ctrl+Ins** (copiar) e
**Shift+Ins** (colar a seleção primária). Não há configuração que devolva essas teclas, então use **Ctrl+C / Ctrl+X /
Ctrl+V** (ou Ctrl+Alt+C / X / V).

Eles também ignoram os pedidos de um programa para usar a área de transferência, então **uma ferramenta de área de
transferência é necessária** para copiar para fora do Navigator.

No **xfce4-terminal**, abra também *Edit > Preferences > Advanced* e ligue **Disable all menu access keys** e
**Disable menu shortcut key**. Caso contrário, o terminal abre os seus próprios menus com Alt+E, Alt+F, Alt+V, Alt+T,
Alt+B, Alt+H e F10, que o Navigator usa. Isso não tem nada a ver com a área de transferência, mas é a próxima coisa com
que você toparia.

### PyCharm e outras IDEs JetBrains

O terminal embutido ignora os pedidos de um programa para usar a área de transferência, então instale uma ferramenta
de área de transferência. Com *Área de transf. do sistema* desligada, copiar e colar dentro do Navigator funciona sem
ela.

## Sem uma ferramenta de área de transferência

O Navigator continua funcionando sem uma ferramenta de área de transferência instalada:

- Copiar e colar **dentro do Navigator** funciona. Quando a área de transferência da área de trabalho não pode ser
  lida, o Navigator cola a sua própria última cópia. Na primeira vez em que isso acontece, uma mensagem sugere
  instalar uma ferramenta de área de transferência.
- Copiar **para fora do Navigator**, para outros programas, só funciona se o seu terminal aceitar o pedido (o Ghostty
  aceita; o xfce4-terminal, o GNOME Terminal e o PyCharm não).
- Colar **no Navigator** a partir de outros programas sempre funciona com a tecla de colar do próprio terminal
  (Ctrl+Shift+V).

O problema é que o Colar do Navigator pode então colar o que *você copiou por último no Navigator*, e não o que copiou
depois em outro programa.

## Em um servidor remoto via ssh

Quando você executa o Navigator em outra máquina via ssh, o Navigator roda *lá*, mas a área de transferência que você
quer está no *seu* computador. Uma ferramenta de área de transferência no servidor não resolve sozinha: o servidor não
tem área de trabalho, então o `xclip` de lá não tem onde colocar o texto. Há três maneiras de cobrir essa distância, e
você pode usar mais de uma.

**Copiar e colar dentro do Navigator sempre funciona**, seja qual for a configuração. Quando a área de transferência
do seu computador não pode ser alcançada, o Navigator cola a sua própria última cópia.

### Colar para dentro: a tecla de colar do terminal

A colagem do próprio terminal (geralmente **Ctrl+Shift+V**, ou o menu dele) digita a sua área de transferência local
na sessão ssh. Não precisa de configuração e é a maneira mais rápida de trazer texto do seu computador, já que nada
precisa viajar de volta para buscá-lo. As teclas de Colar do próprio Navigator só são necessárias para texto que você
copiou dentro do Navigator.

### Copiar para fora: o seu terminal (OSC 52)

O Navigator pede ao seu terminal local que coloque o texto copiado na sua área de transferência, usando um recurso de
terminal chamado OSC 52. O pedido desce pela conexão ssh como qualquer outra saída, então não precisa de nada no
servidor. Se funciona depende do seu terminal **local**:

| Terminal                                  | Copiar para fora                                 |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Funciona                                         |
| kitty                                     | Funciona (`clipboard_control` precisa permitir `write-clipboard`, como faz por padrão) |
| Alacritty                                 | Funciona (`osc52` em `[terminal]` não pode ser `Disabled`) |
| xfce4-terminal, GNOME Terminal, Tilix     | Não suportado; use o encaminhamento X11 (abaixo) |
| PyCharm e outros terminais JetBrains      | Não suportado                                    |

Para testar o seu terminal sem o Navigator, execute isto no servidor e depois cole no seu computador:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Se `hello` chegar, copiar para fora do Navigator também funciona. Se não chegar, o seu terminal ignora o OSC 52.

O OSC 52 também pode *ler* a área de transferência, mas a maioria dos terminais recusa ou pergunta antes a você, então
para colar para dentro use a tecla de colar do terminal.

### Nos dois sentidos: encaminhamento X11

O ssh pode levar conexões X11 do servidor de volta ao seu computador. O servidor recebe então um `DISPLAY` que leva à
sua área de trabalho, e a ferramenta de área de transferência do Navigator no servidor alcança a **sua** área de
transferência, para copiar e para colar, seja o que for que o seu terminal suporte.

Você precisa de:

- **No seu computador**: um servidor X. Toda área de trabalho X11 tem um; no Wayland, o XWayland faz o serviço e
  compartilha a área de transferência com os programas Wayland.
- **No servidor**: `xclip` (ou `xsel`) e `xauth` (`sudo apt install xclip xauth`, ou `sudo dnf install xclip
  xorg-x11-xauth`), e `X11Forwarding yes` em `/etc/ssh/sshd_config`, o que a maioria das distribuições já define.
  Verifique com `sudo sshd -T | grep -i x11forwarding`.

Depois conecte com **`-Y`**:

```sh
ssh -Y user@server
```

Na primeira vez, você pode ver `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. Isso é inofensivo: o
`xauth` cria o arquivo e a mensagem não volta. Para verificar se funciona:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Inicie o Navigator nessa mesma sessão, com *Área de transf. do sistema* ligada. Para encaminhar o X11 toda vez que
você se conectar a esse servidor, acrescente isto a `~/.ssh/config` no seu computador:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

O que é bom saber:

- **Segurança.** `-Y` confia ao servidor a sua sessão X: um programa nele, ou qualquer pessoa com root lá, pode ler as
  suas teclas digitadas, a sua tela e a sua área de transferência enquanto você estiver conectado. Use-o apenas com
  servidores em que você confia. O `-X` simples restringe o servidor, mas a restrição também pode impedir o `xclip` de
  ler a sua área de transferência, de modo que colar pode não funcionar.
- **Colar tem um pequeno atraso.** Cada colagem do Navigator inicia o `xclip` no servidor, que busca a sua área de
  transferência pela rede. Algumas centenas de milissegundos é normal pela internet. A tecla de colar do terminal evita
  a ida e volta. Se a busca levar mais de 2 segundos, o Navigator desiste e cola a sua própria última cópia.
- **Uma cópia pode sumir quando você se desconecta.** O `xclip` continua servindo o texto copiado a partir do
  servidor, então cole-o em algum lugar do seu computador antes de sair, se precisar dele depois.

### No tmux ou no screen

Dentro do **tmux**, deixe o tmux repassar os pedidos de cópia OSC 52 ao seu terminal acrescentando isto a
`~/.tmux.conf`:

```
set -g set-clipboard on
```

O encaminhamento X11 funciona no tmux desde que a sessão do tmux tenha sido iniciada a partir de uma sessão ssh com
encaminhamento. Uma sessão criada antes, ou reanexada a partir de uma nova conexão, mantém o `DISPLAY` antigo. Execute
ali `export DISPLAY=...` com o novo valor, ou inicie o Navigator em uma nova janela do tmux.

Se um terminal imprimir lixo quando você copia, você pode desligar o caminho pelo terminal iniciando o Navigator com
`NAVKIT_CLIPBOARD=off nav`.

## Solução de problemas

**Copiar não faz nada, ou o texto não chega aos outros programas.**
Não há nenhuma ferramenta de área de transferência instalada, e o seu terminal ignora o pedido do Navigator. Instale
`xclip` ou `wl-clipboard` (veja [Início rápido](#início-rápido)).

**Colar cola um texto antigo, não o que acabei de copiar em outro programa.**
O Navigator não conseguiu ler a área de transferência da área de trabalho e usou a sua própria última cópia. Instale
uma ferramenta de área de transferência. No Ghostty você também pode definir `clipboard-read = allow`. Até lá, use a
tecla de colar do terminal (Ctrl+Shift+V).

**Shift+Ins cola algo diferente de Ctrl+V.**
O seu terminal capturou Shift+Ins e colou a *seleção primária* (o último texto que você realçou em qualquer lugar) em
vez da área de transferência. No Ghostty, desatribua a tecla como mostrado acima. No xfce4-terminal e no GNOME
Terminal, use Ctrl+V.

**Uma tecla não faz absolutamente nada.**
O seu terminal ou a sua área de trabalho provavelmente reserva essa tecla. A partir de uma cópia do código-fonte do
Navigator você pode ver o que realmente chega:

```sh
./venv/bin/python tools/keyprobe.py
```

Pressione a tecla. Se nada for impresso, o terminal a reteve. Pressione `q` duas vezes para sair. Use outra das teclas
listadas acima, ou atribua as suas próprias (próxima seção).

**Via ssh, o texto copiado nunca chega ao meu computador.**
O servidor não tem área de trabalho, e o seu terminal local ignora o OSC 52. Use o encaminhamento X11 (`ssh -Y`), ou um
terminal que suporte OSC 52; veja [Em um servidor remoto via ssh](#em-um-servidor-remoto-via-ssh).

**Via ssh, colar demora um pouco.**
Com o encaminhamento X11, cada colagem busca a sua área de transferência pela rede. Use a tecla de colar do terminal
(Ctrl+Shift+V) para texto do seu computador; ela não precisa da ida e volta.

**Funciona em um terminal e não em outro.**
Isso é esperado. Consulte esse terminal em [Notas sobre terminais](#notas-sobre-terminais).

## Alterando as teclas

Todas as teclas podem ser alteradas por você em **Opções > Configuração > Atalhos de teclado**, ou em
`~/.config/navigator/keybindings.ini`. Um comando pode ter várias teclas, separadas por vírgulas:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Uma tecla só pode pertencer a um comando no mesmo lugar. Para dar Ctrl+C a outra coisa no editor, tire-a primeiro de
`clipboard_copy`.

O Navigator grava o arquivo com todos os seus padrões quando é iniciado pela primeira vez e mantém o que está escrito
nele. Se o seu arquivo for mais antigo do que uma mudança nos padrões, ele mantém as suas teclas antigas. Escolha o
comando na caixa de diálogo Atalhos de teclado e pressione **Padrão** para pegar as novas.
