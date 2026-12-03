# Copiare e incollare in Navigator

Copiare e incollare dentro un programma da terminale è meno semplice di quanto sembri. Navigator non ha una finestra
propria, quindi non può parlare direttamente con gli appunti del desktop come fa un editor grafico. Ha due modi per
raggiungerli:

- **Un piccolo programma per gli appunti** installato sul computer (`xclip` o `xsel` su X11, `wl-clipboard` su
  Wayland). Navigator passa il testo al programma, e il programma lo mette negli appunti. È il modo affidabile.
- **Il tuo terminale.** Navigator può chiedere al terminale di mettere del testo negli appunti, o di rileggerlo. Alcuni
  terminali lo fanno, alcuni prima te lo chiedono, e alcuni ignorano del tutto la richiesta.

Per di più, i terminali tengono alcuni tasti per sé, quindi un tasto che copia in un terminale può non arrivare mai a
Navigator in un altro. Questa guida spiega cosa funziona dove, e come impostare le cose perché tutto funzioni e basta.

## Per iniziare subito

1. **Installa un programma per gli appunti.** Scopri che tipo di sessione desktop stai usando:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Poi installa il programma adatto:

   | Sessione  | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` funziona bene quanto `xclip`; ne basta uno.

2. **Nell'editor, usa Ctrl+C, Ctrl+X e Ctrl+V.** Funzionano in tutti i terminali provati finora.

3. **Se usi Ghostty**, aggiungi queste righe a `~/.config/ghostty/config` (o `config.ghostty`) e riavvia Ghostty:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

Questo è tutto ciò che serve alla maggior parte delle persone. Il resto della guida è il dettaglio che sta dietro.
Usi Navigator su un server via ssh? Vedi [Su un server remoto via ssh](#su-un-server-remoto-via-ssh).

## Tasti

I tasti dipendono da dove ti trovi in Navigator.

### Nell'editor (F4)

| Per                                          | Premi                               |
|----------------------------------------------|-------------------------------------|
| Copiare                                      | **Ctrl+C**, Ctrl+Ins o Ctrl+Alt+C   |
| Tagliare                                     | **Ctrl+X**, Shift+Del o Ctrl+Alt+X  |
| Incollare                                    | **Ctrl+V**, Shift+Ins o Ctrl+Alt+V  |
| Eliminare il blocco marcato senza copiarlo   | Ctrl+Del                            |

Tutti e quattro si trovano anche in cima al menu **Editor** (sulla barra dei menu mentre un editor è attivo).

Copia e Taglia agiscono sul blocco marcato. Per marcare un blocco, tieni premuto Shift mentre sposti il cursore, o
trascina con il mouse.

Ci sono tre serie di tasti perché nessuna serie funziona ovunque:

- **Ctrl+Ins / Shift+Del / Shift+Ins** sono i tasti originali di DOS Navigator. Alcuni terminali tengono Ctrl+Ins e
  Shift+Ins per sé (vedi [Note sui terminali](#note-sui-terminali)).
- **Ctrl+C / Ctrl+X / Ctrl+V** sono i tasti che usano tutti gli altri programmi.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** sono una serie di riserva, nel caso il terminale o il desktop prendano le
  altre due.

> **Vieni da DOS Navigator?** Il suo editor usava Ctrl+C, Ctrl+X e Ctrl+V per pagina giù, cursore giù e il passaggio
> tra inserimento e sovrascrittura (tasti WordStar). Navigator li usa invece per gli appunti. PgDn, Down e Ins fanno
> ancora quei lavori. Nemmeno gli altri tasti WordStar (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S e così via) sono assegnati
> in partenza; carica `keybindings_wordstar.ini` da Opzioni > Configurazione > Assegnazione tasti > Carica per
> riaverli, o `keybindings_dn151.ini` per avere anche Ctrl+C/X/V di DN.

### Nelle righe di input delle finestre di dialogo e sulla riga di comando

| Per       | Premi                                                                                                  |
|-----------|--------------------------------------------------------------------------------------------------------|
| Copiare   | Ctrl+Ins: copia la selezione, o tutta la riga se non è selezionato niente. Ctrl+C copia una selezione. |
| Tagliare  | Shift+Del                                                                                              |
| Incollare | Shift+Ins o Ctrl+V                                                                                     |

Per selezionare del testo in una riga, tieni premuto Shift e sposta il cursore, o trascina con il mouse.

Sulla riga di comando sotto i pannelli, **Ctrl+E e Ctrl+X vanno indietro e avanti nella cronologia dei comandi**,
quindi lì Ctrl+X non taglia.

### Nella console (Ctrl+O)

Seleziona il testo trascinando con il mouse, o fai doppio clic su una parola. Poi:

| Per       | Premi                                                                            |
|-----------|----------------------------------------------------------------------------------|
| Copiare   | Ctrl+Ins, o Ctrl+C quando non è in esecuzione nessun programma                   |
| Incollare | Il tasto per incollare del terminale (di solito Ctrl+Shift+V), o un clic centrale |

Quando nella console è in esecuzione un programma, Ctrl+C va a quel programma (di solito per fermarlo), come ci si
aspetta. Anche il testo che incolli va al programma in esecuzione.

### Altri modi per copiare

- **Calcolatrice**: il pulsante *Copia* (Classica) e *Calcolatrice > Copia* (in ogni aspetto) mettono il risultato
  negli appunti.
- **Cattura schermo** (Alt+Shift+Ins): sposta e ridimensiona l'area con le frecce e Shift+frecce, poi premi Enter per
  copiare quella parte dello schermo come testo -- oppure traccia l'area con il mouse, e viene copiata quando rilasci
  il pulsante. Esc o un clic destro escono senza copiare.
- **Somma di colonna** (Alt+Ins nell'editor, con i blocchi verticali attivi): somma i numeri della colonna marcata e
  mette il totale negli appunti.

## Il mouse e la selezione primaria

Su Linux in realtà ci sono due appunti:

- gli **appunti** veri e propri, riempiti da Copia e letti da Incolla;
- la **selezione primaria**, riempita semplicemente selezionando del testo e incollata con il pulsante centrale del
  mouse.

Navigator segue la stessa convenzione. Quando trascini sopra del testo nell'editor, nella console o in una riga di
input, quel testo diventa la selezione primaria, e un **clic centrale** incolla la selezione primaria. Un **doppio
clic** seleziona una parola.

Poiché Navigator usa il mouse per sé, la selezione con il mouse del terminale non è raggiungibile mentre Navigator è
in esecuzione. Per usarla comunque (per selezionare il testo alla maniera del terminale, o per arrivare al suo menu
del clic destro), **tieni premuto Shift** mentre trascini o fai clic. Funziona nella maggior parte dei terminali.

## Incollare con il terminale

Il terminale ha un suo tasto per incollare, di solito **Ctrl+Shift+V**, e una voce Paste nel suo menu. Quell'incolla
lo fa il terminale: digita in Navigator il contenuto degli appunti del desktop come se l'avessi digitato tu. Funziona
qualunque siano le impostazioni di Navigator e che sia installato o no un programma per gli appunti.

Ecco perché incollare un testo copiato in un altro programma può funzionare benissimo mentre copiare *da* Navigator
no: la prima direzione è compito del terminale, la seconda di Navigator.

## L'impostazione "Usa appunti di sistema"

**Opzioni > Configurazione > Impostazioni sistema > Usa appunti di sistema**

- **Attiva** (il valore predefinito): Copia mette il testo negli appunti del desktop, così che altri programmi possano
  incollarlo, e Incolla legge gli appunti del desktop.
- **Disattiva**: Navigator tiene degli appunti privati suoi, come faceva DOS Navigator. Niente di ciò che copi esce da
  Navigator. Il tasto per incollare del terminale (Ctrl+Shift+V) porta comunque dentro ciò che contengono gli appunti
  del desktop.

Navigator tiene sempre una propria copia dell'ultima cosa che hai copiato, comunque sia impostata questa opzione.

## Note sui terminali

Alcuni terminali tengono dei tasti per sé prima che Navigator li veda, e differiscono nel lasciare o no a un
programma l'uso degli appunti.

| Terminale                                  | Tiene per sé                                  | Lascia usare gli appunti a Navigator | Cosa fare                                        |
|--------------------------------------------|-----------------------------------------------|--------------------------------------|--------------------------------------------------|
| **Ghostty**                                | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Copia: sì. Incolla: prima chiede     | Togliere l'assegnazione dei tasti (sotto)        |
| **xfce4-terminal, GNOME Terminal, Tilix**  | Ctrl+Ins, Shift+Ins (non modificabile)        | No                                   | Installare un programma per gli appunti; usare Ctrl+C/X/V |
| **PyCharm e altri terminali JetBrains**    | –                                             | No                                   | Installare un programma per gli appunti          |

### Ghostty

In partenza Ghostty usa **Ctrl+Ins** per copiare la propria selezione e **Shift+Ins** per incollare la selezione
primaria, quindi quei tasti non arrivano mai a Navigator. Usa anche Shift+PgUp, Shift+PgDn, Shift+Home e Shift+End per
scorrere, che all'editor servono per marcare il testo. Aggiungi questo al file di configurazione di Ghostty e riavvia
Ghostty (chiudi tutte le finestre; una nuova scheda non basta):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

In Ghostty stesso puoi ancora copiare e incollare con Ctrl+Shift+C e Ctrl+Shift+V.

Ghostty chiede il permesso prima che un programma possa *leggere* gli appunti. Se non hai installato un programma per
gli appunti, Navigator non aspetta la tua risposta e incolla invece la propria ultima copia. Per lasciare che
Navigator legga gli appunti senza chiedere, aggiungi:

```
clipboard-read = allow
```

Per vedere quali tasti assegna Ghostty, esegui `ghostty +list-keybinds --default`.

### xfce4-terminal, GNOME Terminal, Tilix

Questi terminali sono tutti costruiti sulla stessa libreria (VTE), che gestisce da sé **Ctrl+Ins** (copia) e
**Shift+Ins** (incolla la selezione primaria). Non c'è un'impostazione per restituire questi tasti, quindi usa invece
**Ctrl+C / Ctrl+X / Ctrl+V** (o Ctrl+Alt+C / X / V).

Ignorano anche le richieste di un programma di usare gli appunti, quindi **serve un programma per gli appunti** per
copiare da Navigator.

In **xfce4-terminal**, apri anche *Edit > Preferences > Advanced* e attiva **Disable all menu access keys** e
**Disable menu shortcut key**. Altrimenti il terminale apre i propri menu con Alt+E, Alt+F, Alt+V, Alt+T, Alt+B, Alt+H
e F10, che Navigator usa. Non ha niente a che fare con gli appunti, ma è la prossima cosa in cui ti imbatteresti.

### PyCharm e altri IDE JetBrains

Il terminale integrato ignora le richieste di un programma di usare gli appunti, quindi installa un programma per gli
appunti. Con *Usa appunti di sistema* disattivato, copiare e incollare dentro Navigator funziona anche senza.

## Senza un programma per gli appunti

Navigator funziona anche senza un programma per gli appunti installato:

- Copiare e incollare **dentro Navigator** funziona. Quando gli appunti del desktop non si possono leggere, Navigator
  incolla la propria ultima copia. La prima volta che succede, un messaggio suggerisce di installare un programma per
  gli appunti.
- Copiare **da Navigator** verso altri programmi funziona solo se il terminale accetta la richiesta (Ghostty sì;
  xfce4-terminal, GNOME Terminal e PyCharm no).
- Incollare **in Navigator** da altri programmi funziona sempre con il tasto per incollare del terminale
  (Ctrl+Shift+V).

Il problema è che allora l'Incolla di Navigator può incollare ciò che *hai copiato per ultimo in Navigator*, non ciò
che nel frattempo hai copiato in un altro programma.

## Su un server remoto via ssh

Quando esegui Navigator su un'altra macchina via ssh, Navigator gira *lì*, ma gli appunti che vuoi sono sul *tuo*
computer. Un programma per gli appunti sul server da solo non può aiutare: il server non ha un desktop, quindi `xclip`
lì non ha dove mettere il testo. Ci sono tre modi per colmare la distanza, e puoi usarne più di uno.

**Copiare e incollare dentro Navigator funziona sempre**, qualunque cosa imposti. Quando gli appunti del tuo computer
non si possono raggiungere, Navigator incolla la propria ultima copia.

### Incollare dentro: il tasto per incollare del terminale

Il tasto per incollare del terminale (di solito **Ctrl+Shift+V**, o il suo menu) digita gli appunti locali nella
sessione ssh. Non richiede alcuna configurazione ed è il modo più rapido per portare dentro del testo dal tuo
computer, perché niente deve viaggiare all'indietro per andarlo a prendere. I tasti Incolla di Navigator servono solo
per il testo copiato dentro Navigator.

### Copiare fuori: il terminale (OSC 52)

Navigator chiede al terminale locale di mettere il testo copiato nei tuoi appunti, con una funzione dei terminali
chiamata OSC 52. La richiesta viaggia lungo la connessione ssh come qualsiasi altro output, quindi non richiede nulla
sul server. Se funziona dipende dal terminale **locale**:

| Terminale                                 | Copiare fuori                                    |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Funziona                                         |
| kitty                                     | Funziona (`clipboard_control` deve consentire `write-clipboard`, come fa in partenza) |
| Alacritty                                 | Funziona (`osc52` in `[terminal]` non deve essere `Disabled`) |
| xfce4-terminal, GNOME Terminal, Tilix     | Non supportato; usa l'inoltro X11 (sotto)        |
| PyCharm e altri terminali JetBrains       | Non supportato                                   |

Per provare il terminale senza Navigator, esegui questo sul server e poi incolla sul tuo computer:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Se arriva `hello`, anche copiare da Navigator funziona. Se non arriva, il terminale ignora OSC 52.

OSC 52 può anche *leggere* gli appunti, ma la maggior parte dei terminali rifiuta o prima chiede, quindi per
incollare dentro usa il tasto per incollare del terminale.

### In entrambe le direzioni: inoltro X11

ssh può trasportare le connessioni X11 dal server al tuo computer. Il server ottiene allora un `DISPLAY` che porta al
tuo desktop, e il programma per gli appunti di Navigator sul server raggiunge i **tuoi** appunti, per copiare e per
incollare, qualunque cosa supporti il terminale.

Ti serve:

- **Sul tuo computer**: un server X. Ogni desktop X11 ne ha uno; su Wayland, XWayland fa il lavoro e condivide gli
  appunti con i programmi Wayland.
- **Sul server**: `xclip` (o `xsel`) e `xauth` (`sudo apt install xclip xauth`, o `sudo dnf install xclip
  xorg-x11-xauth`), e `X11Forwarding yes` in `/etc/ssh/sshd_config`, che la maggior parte delle distribuzioni imposta
  già. Controlla con `sudo sshd -T | grep -i x11forwarding`.

Poi collegati con **`-Y`**:

```sh
ssh -Y user@server
```

La prima volta potresti vedere `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. È innocuo: `xauth` crea
il file e il messaggio non si ripresenta. Per controllare che funzioni:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Avvia Navigator da quella stessa sessione, con *Usa appunti di sistema* attivato. Per inoltrare X11 ogni volta che ti
colleghi a quel server, aggiungi questo a `~/.ssh/config` sul tuo computer:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Cose da sapere:

- **Sicurezza.** `-Y` affida al server la tua sessione X: un programma su di esso, o chiunque vi abbia i permessi di
  root, può leggere ciò che digiti, il tuo schermo e i tuoi appunti mentre sei collegato. Usalo solo con server di cui
  ti fidi. Il semplice `-X` limita il server, ma la limitazione può anche impedire a `xclip` di leggere i tuoi appunti,
  quindi incollare potrebbe non funzionare.
- **Incollare ha un breve ritardo.** Ogni Incolla di Navigator avvia `xclip` sul server, che va a prendere i tuoi
  appunti attraverso la rete. Qualche centinaio di millisecondi è normale su internet. Il tasto per incollare del
  terminale evita il viaggio di andata e ritorno. Se il recupero richiede più di 2 secondi, Navigator rinuncia e
  incolla la propria ultima copia.
- **Una copia può sparire quando ti disconnetti.** `xclip` continua a fornire il testo copiato dal server, quindi
  incollalo da qualche parte sul tuo computer prima di uscire, se ti serve dopo.

### In tmux o screen

Dentro **tmux**, lascia che tmux passi al terminale le richieste di copia OSC 52 aggiungendo questo a `~/.tmux.conf`:

```
set -g set-clipboard on
```

L'inoltro X11 funziona in tmux purché la sessione tmux sia stata avviata da una sessione ssh con l'inoltro. Una
sessione creata prima, o ricollegata da una nuova connessione, mantiene il vecchio `DISPLAY`. Esegui lì `export
DISPLAY=...` con il nuovo valore, o avvia Navigator in una nuova finestra di tmux.

Se un terminale stampa caratteri senza senso quando copi, puoi disattivare la via del terminale avviando Navigator con
`NAVKIT_CLIPBOARD=off nav`.

## Risoluzione dei problemi

**Copia non fa niente, o il testo non arriva negli altri programmi.**
Non è installato un programma per gli appunti, e il terminale ignora la richiesta di Navigator. Installa `xclip` o
`wl-clipboard` (vedi [Per iniziare subito](#per-iniziare-subito)).

**Incolla incolla un testo vecchio, non quello che ho appena copiato in un altro programma.**
Navigator non è riuscito a leggere gli appunti del desktop e ha usato la propria ultima copia. Installa un programma
per gli appunti. In Ghostty puoi anche impostare `clipboard-read = allow`. Nel frattempo, usa il tasto per incollare
del terminale (Ctrl+Shift+V).

**Shift+Ins incolla qualcosa di diverso da Ctrl+V.**
Il terminale ha intercettato Shift+Ins e ha incollato la *selezione primaria* (l'ultimo testo che hai evidenziato in
qualunque punto) invece degli appunti. In Ghostty, togli l'assegnazione come mostrato sopra. In xfce4-terminal e
GNOME Terminal, usa Ctrl+V.

**Un tasto non fa proprio niente.**
Probabilmente il terminale o il desktop tengono quel tasto. Da una copia dei sorgenti di Navigator puoi vedere che
cosa arriva davvero:

```sh
./venv/bin/python tools/keyprobe.py
```

Premi il tasto. Se non viene stampato niente, il terminale l'ha tenuto. Premi `q` due volte per uscire. Usa un altro
dei tasti elencati sopra, o assegnane uno tuo (sezione seguente).

**Via ssh, il testo copiato non arriva mai al mio computer.**
Il server non ha un desktop, e il terminale locale ignora OSC 52. Usa l'inoltro X11 (`ssh -Y`), o un terminale che
supporti OSC 52; vedi [Su un server remoto via ssh](#su-un-server-remoto-via-ssh).

**Via ssh, incollare richiede un momento.**
Con l'inoltro X11, ogni Incolla va a prendere i tuoi appunti attraverso la rete. Usa il tasto per incollare del
terminale (Ctrl+Shift+V) per il testo dal tuo computer; non ha bisogno del viaggio di andata e ritorno.

**Funziona in un terminale e non in un altro.**
È normale. Controlla quel terminale in [Note sui terminali](#note-sui-terminali).

## Cambiare i tasti

Ogni tasto si può cambiare in **Opzioni > Configurazione > Assegnazione tasti**, o in
`~/.config/navigator/keybindings.ini`. Un comando può avere più tasti, separati da virgole:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Un tasto può appartenere a un solo comando nello stesso contesto. Per dare Ctrl+C a qualcos'altro nell'editor,
toglilo prima a `clipboard_copy`.

Navigator scrive il file con tutti i valori predefiniti al primo avvio, e mantiene ciò che vi è scritto. Se il tuo
file è più vecchio di una modifica ai valori predefiniti, mantiene i tuoi vecchi tasti. Scegli il comando nella
finestra di dialogo Assegnazione tasti e premi **Predefinito** per prendere i nuovi.
