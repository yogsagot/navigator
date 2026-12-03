# Lavorare come root

Quando un'operazione sul disco viene rifiutata perché non hai il permesso, Navigator può ripeterla come root.
Chiede la tua password tramite `sudo`, oppure lascia che sia `pkexec` a chiederla. La password non viene
conservata, ma l'accesso root resta aperto per qualche minuto dopo l'ultima operazione, e si chiude quando
Navigator termina.

## La domanda Come root

Quando la copia, lo spostamento, l'eliminazione, la rinomina, la creazione di una directory o di un collegamento,
la modifica degli attributi, il salvataggio nell'editor o la lettura di un file viene rifiutata, il messaggio
offre *Come root*: accanto a *Ignora* e *Annulla* quando ci sono altri file con cui proseguire, come nella copia o
nell'eliminazione, e accanto al solo *Annulla* negli altri casi. Sceglilo, inserisci la password, e il passo
viene ripetuto come root -- e così ogni passo successivo della stessa operazione, senza chiedere di nuovo.

Entrare in una directory che non puoi leggere pone la stessa domanda. Se rispondi, il pannello elenca la
directory come root: il suo percorso appare come `root:///path`, e copia, eliminazione, visualizzazione, modifica
e il resto funzionano lì come altrove. I comandi che verrebbero eseguiti come te e non come root, come *Nel
pannello* e *Mostra collegamenti fisici*, sono lì disattivati. Salire in una directory che puoi leggere riporta il
pannello al disco.

## Accesso root

*Utilità > Accesso root* chiede la password una volta e mantiene aperto l'accesso root: finché non viene chiuso,
una directory che non puoi leggere si apre come root senza chiedere, e la [console](console.md) esegue una shell
di root che segue il pannello. Mentre è aperto, *ROOT* compare sulla barra dei menu accanto all'orologio, e sulla
barra dei tasti quando la barra dei menu è nascosta o la console è visibile.

*Utilità > Chiudi accesso root* -- la stessa voce, rinominata mentre l'accesso root è aperto -- o un clic su *ROOT*
lo chiude: i pannelli che navigavano come root tornano al disco, e la console torna alla tua shell.

L'accesso root si chiude anche da solo dopo essere rimasto inutilizzato per un po', e sempre quando Navigator
termina.

## Impostazioni

Nella pagina [Sistema](settings.md#sistema) delle impostazioni:

- *Accesso root* sceglie come diventare root: *Auto* usa `sudo`, altrimenti `pkexec`; *sudo* e *pkexec* usano
  quello indicato; *Non offrire* lo disattiva. Con *Non offrire*, o se nessuno dei due programmi è installato, nulla
  offre *Come root*.
- *Root aperto se inattivo* è per quanti minuti l'accesso root resta aperto dopo l'ultima operazione. Con `0` si
  chiude appena termina ogni operazione.

Se Navigator è già eseguito come root, non viene offerto nulla: ogni operazione è di root.
