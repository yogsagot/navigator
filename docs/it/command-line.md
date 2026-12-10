# Avviare Navigator

Il comando è `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` e `RIGHT` sono le directory su cui si aprono i due pannelli. Con una sola, entrambi i pannelli si aprono lì;
con nessuna, entrambi si aprono sulla directory corrente. Ciascuna può essere l'indirizzo di un luogo diverso dal
disco, come `sftp://user@host/dir` o `trash:///`, o uno aggiunto da un [plugin](plugins.md), come `ftp://host/`; vedi
[Luoghi diversi dal disco](drives.md).

Un'opzione data sulla riga di comando vale solo per quella sessione. Prevale sulle
[impostazioni](settings.md) e non viene mai riscritta in esse.

## File e luoghi

| Opzione | Cosa fa |
|---|---|
| `-e FILE`, `--edit FILE` | Apre il file nell'[editor](editor.md) all'avvio. Ripetila per aprire più file. Un nome che non esiste ancora viene creato al salvataggio |
| `--config PATH` | Legge e salva le impostazioni in un file diverso da `~/.config/navigator/navigator.ini` |
| `--database PATH` | Conserva le cronologie e i segnalibri in un file diverso da `~/.local/state/navigator/navigator.db` |
| `--version` | Stampa la versione e quale copia di Navigator è installata, ed esce |

I file che stanno accanto a `navigator.ini` -- il [menu utente e le associazioni dei file](user-menu.md), le
assegnazioni dei tasti, le tavolozze -- non si spostano con `--config`: restano in `~/.config/navigator`.

## Colori e caratteri

| Opzione | Cosa fa |
|---|---|
| `--theme NAME` | Usa un altro schema di colori |
| `--list-themes` | Stampa i nomi degli schemi di colori, ed esce |
| `--palette dos` | Mostra ogni colore come lo mostrava la scheda VGA di DOS Navigator, qualunque sia lo schema di colori del terminale |
| `--palette terminal` | Lascia i sedici colori allo schema di colori del terminale |
| `--reprogram-palette` | Imposta i sedici colori del terminale su quelli del DOS mentre Navigator è in esecuzione, per un terminale a cui non si possono dare i colori in nessun altro modo |
| `--colors DEPTH` | Quanti colori mostra il terminale: `mono`, `8`, `16`, `256` o `truecolor`. `auto` si basa su `$COLORTERM` e `$TERM` |
| `--glyphs SET` | Quali caratteri disegna il font del terminale: `ascii` disegna le cornici con `+` e `-`, `unicode` disegna riquadri, `nerd` aggiunge un'icona accanto a ogni nome di file per un Nerd Font. `auto` tira a indovinare |
| `--marks LOOK` | L'aspetto delle caselle di controllo e dei pulsanti di opzione: `dos` è `[X]` e `(•)`, `brackets` è `[✓]` e `(●)`, `boxes` non ha parentesi |
| `--charset NAME` | Il set di caratteri di un terminale che non è UTF-8, come `koi8-r`, `cp866` o `iso8859-2`. Senza di essa si usa quello della locale |
| `--graphics HOW` | Come il visore disegna un'immagine: `kitty`, `sixel`, o `none` per mostrarne i byte. Senza di essa lo si chiede al terminale |
| `--no-dim-modal` | Lascia a colori pieni ciò che sta dietro una finestra di dialogo, invece che sbiadito; `--dim-modal` lo riattiva |

[Tasti e colori](customizing.md#colori) dice di più sui temi.

## Lingua e direzione

| Opzione | Cosa fa |
|---|---|
| `--language CODE` | La lingua delle didascalie e dei messaggi, come `lv`, `ru`, `ja` o `en`. Senza di essa si usa la *Lingua* delle impostazioni, altrimenti `$LANG` |
| `--direction auto` | Rispecchia lo schermo quando la lingua si scrive da destra a sinistra, come l'ebraico o l'arabo. Senza l'opzione si usa la *Direzione testo* delle impostazioni, che all'inizio è questa |
| `--direction rtl` | Rispecchia lo schermo qualunque sia la lingua, in modo che si legga da destra a sinistra |
| `--direction ltr` | Non rispecchia mai lo schermo |
| `--bidi app` | Navigator impagina da sé il testo da destra a sinistra prima di inviarlo. Senza l'opzione il terminale viene riconosciuto e si sceglie il modo giusto |
| `--bidi words` | Ogni parola da destra a sinistra viene inviata rovesciata, per un terminale come kitty che la rigira di nuovo |

Le stesse scelte si trovano nella pagina [Interfaccia](settings.md#interfaccia) delle impostazioni.

## Quando qualcosa va storto

| Opzione | Cosa fa |
|---|---|
| `--on-error dialog` | Un errore imprevisto mostra un riquadro con i suoi dettagli, e puoi continuare |
| `--on-error crash` | Un errore imprevisto chiude Navigator e ne stampa i dettagli |

In entrambi i casi l'errore viene aggiunto a `errors.log`, accanto al database: in `~/.local/state/navigator`, o
nella directory indicata da `--database`. La pagina [Sistema](settings.md#sistema) delle impostazioni offre la
stessa scelta.

## Dentro Navigator

Digitare `nav` sulla riga di comando di Navigator stesso non avvia una seconda copia: dice che Navigator è già in
esecuzione e che `Ctrl+O` vi riporta.
