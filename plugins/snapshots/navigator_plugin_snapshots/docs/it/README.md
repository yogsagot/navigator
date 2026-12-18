# Snapshot

Il plugin degli snapshot mostra le versioni precedenti di una directory o di un file, a partire dagli snapshot che il
vostro file system conserva già:

| Tipo | Da dove provengono |
|---|---|
| snapper | Snapshot Btrfs creati da snapper (openSUSE, Fedora e altri), con le loro date e descrizioni |
| Timeshift | Gli snapshot di Timeshift, in modalità Btrfs e in modalità rsync (anche su un altro disco) |
| ZFS | Gli snapshot di un dataset ZFS |
| `.snapshot` | Gli snapshot che un NetApp o un altro file server offre tramite NFS o SMB |

Nulla viene modificato: gli snapshot vengono solo letti, e recuperare qualcosa è una normale copia.

## Versioni precedenti

`Disco > Plugin > Versioni precedenti...` elenca gli snapshot che contengono la directory del pannello attivo, dal più
recente, con data, tipo, nome e descrizione. Uno snapshot creato prima che la directory esistesse riporta
*(non presente allora)*. Sceglietene uno: il pannello attivo passa alla directory com'era in quello snapshot, e l'altro
pannello alla directory com'è adesso. Per ripristinare un file, copiatelo dall'altra parte con `F5`.

Quando il pannello è già dentro uno snapshot, l'elenco inizia con *Versione attuale*, che lo riporta alla directory
com'è adesso.

## Confronta con snapshot

`Disco > Plugin > Confronta con snapshot...` chiede uno snapshot allo stesso modo, affianca i pannelli e apre la
finestra *Sincronizza*: ogni file che differisce tra lo snapshot e adesso, lungo entrambi gli alberi. Il suo `F5`
copia il lato scelto dall'altra parte, come in `Confronta directory`.

## Versioni di un file

*Versioni di questo file*, nel menu del tasto destro di un file (sotto *Plugin*), elenca la copia di quel file in ogni
snapshot che ne ha una, dalla più recente. Le dimensioni e le date mostrano quali differiscono. `F3` ne visualizza
una, `F5` la copia indietro e `..` torna alla directory.

## Quando non si trova nulla

- La directory si trova su un file system senza snapshot (ext4, XFS senza snapshot LVM): non c'è nulla da mostrare.
- Gli snapshot appartengono a root. Su openSUSE, `/.snapshots` può essere letto solo da root, e il plugin lo dice
  invece di non trovare nulla. Avviate Navigator come root, o consentite al vostro utente di leggere gli snapshot, per
  vederli.
- Gli snapshot ZFS vengono elencati per nome senza guardarci dentro, quindi uno snapshot creato prima che la directory
  esistesse si scopre solo quando lo aprite.
