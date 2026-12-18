# Campo minato

Il gioco del campo minato: alcune caselle del campo nascondono delle mine. Scopri tutte le caselle che non sono mine;
una casella scoperta indica quante mine la toccano. Se scopri una mina, la partita è persa. Scegli
`≡ > Giochi > Campo minato`.

## Come si gioca

La prima casella non è mai una mina e scopre una zona da cui partire. Una casella senza mine intorno scopre anche le
vicine. Segna con una bandierina una casella di cui sei sicuro; il contatore sopra il campo mostra le mine rimaste,
meno le tue bandierine.

| Mouse | Che cosa fa |
|---|---|
| Tasto sinistro | Scopre la casella. Su un numero scoperto con tutte le sue bandierine piazzate, scopre tutte le altre caselle intorno |
| Tasto destro | Mette una bandierina sulla casella; di nuovo, un punto di domanda (vedi Impostazioni); di nuovo, niente |
| Tasto centrale | Scopre intorno a un numero scoperto, come fa il tasto sinistro su di esso |

| Tasto | Che cosa fa |
|---|---|
| Frecce, `Home`, `End`, `PgUp`, `PgDn` | Spostano il cursore |
| `Space`, `Enter` | Scopre la casella, o intorno a un numero scoperto |
| `F`, `Ins` | Bandierina, punto di domanda, niente |
| `F2` | Una nuova partita |
| `F4` | I migliori tempi |
| `F5` | Impostazioni |
| `Esc` | Chiude la finestra |

L'orologio parte con la prima casella e si ferma mentre sei in un'altra finestra.

## Migliori tempi

Per ogni campo si conservano i dieci tempi migliori. Un tempo abbastanza buono per l'elenco ti chiede il nome.

## Impostazioni

| Scelta | Che cosa fa |
|---|---|
| Campo | Principiante (9 × 9, 10 mine), Intermedio (16 × 16, 40 mine), Esperto (30 × 16, 99 mine) o Personalizzato |
| Larghezza, Altezza, Mine | Il campo personalizzato: da 5 a 30 di larghezza, da 5 a 16 di altezza, almeno una mina e una casella libera |
| Punti di domanda | Il secondo clic destro su una bandierina mette un punto di domanda; se disattivato, toglie la bandierina |

OK avvia una nuova partita. Sono conservate in `navigator.ini` sotto `[plugin_mines]`.
