<!-- source: a4f4642c6a46 -->
# Il linguaggio `.nml`

Un documento `.nml` dichiara una classe di widget: le sue proprietà, i suoi figli e come sono disposti, e reazioni di
una riga agli eventi. La build lo trasforma in Python (vedi [Componenti](08-components.md)). La sintassi è basata
sull'indentazione, come quella di Kivy; il modello è quello di QML: un albero di widget i cui valori di proprietà sono
espressioni che restano aggiornate.

## Un documento completo

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Ask for a file's new name.
RenameDialog(Dialog):
    #: The name before the rename.
    property old_name: ""

    modal_width: 52
    modal_height: 10
    title: "Rename"

    Field:
        id: entry
        y: 2
        anchors:
            left: 2
            right: 14
        label_text: "~N~ew name"
        label_width: 10

    Button:
        id: browse
        y: 2
        width: 11
        height: 2
        anchors:
            right: 2
        text: "~B~rowse"

    CheckBoxes:
        id: options
        y: 4
        height: 1
        anchors:
            left: 2
            right: 2
        items: ["~K~eep the extension"]
        visible: "." in root.old_name
```

Dall'alto in basso: gli import Python, un commento di documentazione `#:`, il blocco radice che nomina la classe e la
sua base, una proprietà dichiarata, tre righe che impostano proprietà dichiarate dalla base, poi tre figli, ciascuno
un blocco a sé.

## Regole lessicali

- I blocchi si formano con l'indentazione, con spazi. Una tabulazione è un errore.
- Una riga che termina con `:` senza nient'altro dopo apre un blocco.
- Una riga logica prosegue solo finché una parentesi è aperta, come in Python.
- `#` inizia un commento solo quando è seguito da uno spazio, dalla fine della riga o da `:`, quindi `#1e1e2e` in un
  blocco `style:` è un colore.
- Le righe `#:` subito sopra una dichiarazione, una riga di proprietà o un figlio ne sono la documentazione. Il
  generatore le copia nel Python che scrive.

```nml
from navml.widgets.dialog.static_text import StaticText

Banner:
    # An ordinary comment: dropped.
    #: The text shown.  Kept: it documents the property.
    property message: ""

    StaticText:
        x: 1
        width: max(0, parent.width - 2)
        text: parent.message
        style:
            bg: #1e1e2e
```

## Gli import e il blocco radice

Un documento nomina i suoi tipi con normali righe Python `from ... import ...`, copiate così come sono nel modulo
generato. `import *` e `from __future__` vengono rifiutati.

L'intestazione del blocco radice nomina la classe. `Name(Base):` deriva da una classe importata; un semplice `Name:`
deriva da [`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Il blocco radice non ha `id`: in ogni espressione è `root`.
- Scrivi un semplice `Banner:`, mai `Banner(Widget):`; una base nominata deve essere importata.
- Il tipo di un figlio deve poter essere costruito senza argomenti: un blocco figlio si compila in
  `Type(parent=self)`.

## Figli e id

Un'intestazione con l'iniziale maiuscola dentro un blocco è un widget figlio. Un `id` lo rende un attributo della
radice, raggiungibile da ogni espressione del documento e dalla metà Python.

```nml
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

Prompt:
    Label:
        x: 0
        width: 8
        text: "~Q~uery"
        link: query

    InputLine:
        id: query
        x: 9
        width: max(0, parent.width - 9)
```

- Un id è unico nel documento e non deve nascondere una proprietà della radice (`name` è `Widget.name`, quindi viene
  rifiutato).
- In Python il figlio è `prompt.query`.

## Righe di proprietà

`name: expression` imposta una proprietà. Un'espressione che legge qualcosa di reattivo diventa un **binding** (legame): viene
valutata di nuovo ogni volta che ciò che ha letto cambia.

```nml
from navml.widgets.dialog.static_text import StaticText

Status:
    property count: 0

    StaticText:
        id: line
        width: parent.width
        text: "Nothing" if root.count == 0 else str(root.count)
        visible: parent.height > 0
```

I nomi in un'espressione si risolvono in quest'ordine:

| Nome | Significa |
|---|---|
| `self` | il widget su cui si trova la riga |
| `parent` | il genitore di quel widget |
| `root` | il componente che il documento dichiara |
| una proprietà del widget stesso (`width`, `text`) | quella proprietà |
| un `id` | quel figlio della radice |
| qualsiasi altra cosa | un globale: un builtin o un import |

Un nome semplice indica prima di tutto la proprietà del widget stesso: sotto un `Label`, `text` è la didascalia
dell'etichetta anche se esiste un `id: text`. Scrivi `root.text` per raggiungere il figlio.

Una riga che non legge nulla di reattivo è un semplice assegnamento (`width: 11`). Una riga che legge un modulo o un
oggetto importato (`SETTINGS.interface.clock`) è collegata con un binding, perché quello può cambiare.

## Impostato una volta: `name = expression`

`=` al posto di `:` valuta l'espressione una sola volta, mentre il widget viene costruito, e ne assegna il risultato.
Usalo per una proprietà che il widget stesso cambia in seguito (il percorso di un pannello, il rettangolo di una
finestra), cosa che un binding vieterebbe.

```nml
from navml.widgets.window import Window

#: Opens at a fixed place; the user moves it afterwards.
ToolWindow(Window):
    x = 4
    y = 2
    width = 40
    height = 12
    title: "Tools"
```

Assegnare un valore sopra un binding attivo solleva un'eccezione, quindi tutto ciò che fa navigare una proprietà non
deve collegarla con un binding.

## Dichiarazioni

Cinque righe di direttiva dichiarano cose sulla classe della radice. Sono tutte righe del blocco radice.

```nml
from navml.widgets.dialog.input_line import InputLine

Search:
    #: A new reactive property, with its default.
    property case_sensitive: False

    #: A property a stylesheet sets: its default, then the other values allowed.
    style_property icons: auto | none

    #: Another name for a child's property, read and written through.
    alias query: entry.value

    #: Override a plain class attribute the base already has.
    class default_height: 1

    #: An event class this component emits, created in the generated module.
    event Submitted

    InputLine:
        id: entry
        width: parent.width
```

- I valori di `property` sono espressioni; il tipo si deduce dal valore predefinito.
- I valori di `style_property` sono valori del foglio di stile, non Python: `auto | none`, `0`, `true`.
- Le destinazioni di `alias` sono `id.attribute`, a un solo livello di profondità. Un binding assegnato tramite un
  alias viene valutato rispetto al widget che definisce l'alias.
- `class` deve nominare un attributo che la base ha già, e il suo valore può usare solo gli import.
- `event Submitted` dà alla classe una voce in `emits` e un nome di gestore, `on_submitted`. Un evento che la metà
  Python emette si dichiara invece in Python, mai in entrambi.

## Gestori

`on_<event>: statement` su un widget è un gestore di una riga. Il suo unico argomento è `event`; consuma sempre
l'evento. `await` è consentito.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

AskDialog(Dialog):
    buttons: "none"
    event Picked

    Button:
        id: pick
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~P~ick"
        on_click: await root.emit(Picked())

    Button:
        id: later
        x: 15
        y: 2
        width: 11
        height: 2
        text: "~L~ater"
        on_click: root.close("later")
```

- Una riga può gestire solo un evento che la classe del widget emette (`Button` emette `ClickEvent`, quindi
  `on_click`).
- Tutto ciò che è più lungo di un'istruzione è un metodo nella metà Python, che la riga chiama.
- Per avviare una finestra di dialogo da un gestore, passala a `spawn`: `on_click: root.spawn(root.edit_link())`. Non
  attendere mai una finestra di dialogo con `await` dentro un gestore.

Ogni figlio con un `id` riceve anche un metodo `on_<id>_<event>` per ogni evento che la sua classe emette. Quello
generato non fa nulla; ridefiniscilo nella metà Python:

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

PathDialog(Dialog):
    Button:
        id: browse
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~B~rowse"
```

```python
# path_dialog.py
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class PathDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.spawn(self.browse())
        return True

    async def browse(self) -> None:
        ...
```

Una riga `on_click:` esplicita su quel figlio sostituisce l'instradamento verso `on_browse_click`.

## La forma inline del figlio

L'intestazione di un figlio può portare le sue proprietà come argomenti con nome. Ciascuno diventa la riga di
proprietà che rappresenta, quindi il risultato è lo stesso della forma a blocco. Può ancora seguire un corpo.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

ViewerWindow(Window):
    SubMenu: text='~V~iew', after='File'
        id: view_menu
        tooltip: "What the viewer shows"
        MenuItem: text='~Z~oom', command=ZoomWindow, key='Alt-Z'
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
            tooltip: "Close this window"
```

Non sono ammessi nell'intestazione: `id=`, `on_*=` e i blocchi (`style`, `keys`, `anchors`, `when`). Il blocco radice
non ha una forma inline.

## `style:`

Un blocco `style:` su qualsiasi widget è un insieme di dichiarazioni del foglio di stile per quel solo widget. Viene
controllato durante la build; le `$variables` si risolvono quando il programma è in esecuzione. Vedi
[Fogli di stile](06-stylesheets.md).

```nml
from navml.widgets.dialog.static_text import StaticText

Footer:
    style:
        bg: $dialog-bg

    StaticText:
        width: parent.width
        text: "Ready"
        style:
            fg: yellow
            bold: true
```

## `keys:`

Solo sulla radice: la tabella dei tasti del componente, dalla specifica del tasto al comando.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` è un accordo: due tasti uno dopo l'altro. Vedi [Eventi, comandi e tasti](05-events-commands-keys.md).

## `commands:`

Solo sulla radice: i comandi che questo componente gestisce, un'istruzione ciascuno. Le righe `enabled:` e `checked:`
sotto un comando dicono quando può essere eseguito e se un menu lo spunta.

```nml
from navml.commands import ZoomWindow
from navml.widgets.dialog.commands import Clear
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.window import Window

EditorWindow(Window):
    commands:
        ZoomWindow: root.toggle_zoom()
            checked: root.zoomed
        Clear: root.entry.value = ""
            enabled: root.entry.value != ""

    InputLine:
        id: entry
        x: 1
        y: 1
        width: max(0, parent.width - 2)
```

Ogni riga si compila nel metodo a cui il comando viene consegnato (`on_zoom_window`, `on_clear`). Un gestore che ha
bisogno di più di un'istruzione, o che deve rifiutare il comando, resta in Python.

## `anchors:`

Dove si trova un widget, detto in termini di bordi. La build li trasforma in binding di `x`/`y`/`width`/`height`.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText

Picker:
    StaticText:
        id: heading
        anchors:
            left: 1
            right: 1
            top: 0
        text: "Pick one"

    ListViewer:
        id: list
        anchors:
            left: 1
            right: 1
            below: heading + 1
            bottom: 3

    Button:
        id: ok
        width: 11
        height: 2
        anchors:
            center: horizontal
            bottom: 0
        text: "O~K~"
```

| Chiave | Significa |
|---|---|
| `left`, `top` | distanza dal bordo iniziale del genitore |
| `right`, `bottom` | distanza dal bordo finale del genitore; da solo, il widget mantiene la sua dimensione |
| `after: id + gap`, `below: id + gap` | tanto oltre il bordo finale di un fratello |
| `before: id + gap`, `above: id + gap` | tanto prima del bordo iniziale di un fratello |
| un inizio e una fine sullo stesso asse | si estende tra i due |
| `fill: N` | tutte e quattro le distanze |
| `center: horizontal`, `vertical`, `both` | centrato nel genitore |

Un lato ancorato non può essere scritto anche come riga di proprietà. I figli di un layout vengono disposti dal layout
e non accettano ancoraggi.

## Blocchi `when`

`when CONDITION:` contiene righe di proprietà (e al massimo un blocco `anchors:`) che sostituiscono quelle del widget
finché la condizione è vera. Ogni riga che sostituisce deve essere scritta anche fuori dal blocco.

```nml
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

Choice:
    Label:
        x: 2
        y: 1
        width: 14
        when parent.width < 60:
            y: 2
        text: "~M~ode"
        link: mode

    RadioButtons:
        id: mode
        x: 18
        y: 1
        width: max(0, parent.width - 20)
        height: 1
        when parent.width < 60:
            x: 2
            y: 3
            width: max(0, parent.width - 4)
            height: 2
        items: ["~F~ast", "~S~afe"]
```

Con più blocchi `when` vince il primo la cui condizione è vera.

## Nomi riservati

- `self`, `root`, `parent` e `event` hanno un significato in ogni espressione; nessun id, proprietà o import può
  usarli.
- `when` è una parola chiave; nessuna proprietà o id può chiamarsi così.
- Tutto ciò che il generatore scrive per sé inizia con `_`, quindi ogni altro nome è libero.

## Le didascalie vengono tradotte

Una stringa letterale data a `text`, `title`, `label_text`, `items` o `prompt` viene tradotta automaticamente e segue
un cambio di lingua. Le stringhe delle altre proprietà (`key:`, `history_id:`) sono nomi e restano come sono scritte.
Vedi [Traduzione e testo da destra a sinistra](13-i18n.md).
