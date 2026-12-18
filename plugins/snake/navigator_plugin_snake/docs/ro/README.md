# Șarpe

Conduceți un șarpe pe teren până la hrana lui. Fiecare mușcătură îl lungește cu o căsuță și aduce puncte; dacă se lovește de zid sau de el însuși, jocul se termină. Alegeți `≡ > Jocuri > Șarpe`.

## Jocul

Jocul așteaptă prima săgeată. Apoi șarpele merge mai departe în direcția în care a fost întors ultima dată:

| Tastă | Ce face |
|---|---|
| Săgeți | Întorc. Două întoarceri rapide sunt păstrate amândouă, așa că o întoarcere strânsă în U reușește; întoarcerea direct înapoi este ignorată |
| `Space`, `F3` | Pauză, sau continuă (și o săgeată continuă) |
| `F2` | Joc nou |
| `F4` | Cele mai bune scoruri |
| `F5` | Configurare |
| `Esc` | Închide fereastra |

Jocul se întrerupe singur ori de câte ori treceți în altă fereastră. Scorul, lungimea șarpelui, viteza și cel mai bun scor de până acum sunt afișate deasupra terenului. Umpleți tot terenul și câștigați.

## Punctaj

O mușcătură aduce atâtea puncte cât e viteza (de la 1 la 9), dublu cu ziduri: jocurile mai rapide și mai grele aduc mai multe puncte.

## Cele mai bune scoruri

Se păstrează cele mai bune zece jocuri, separat cu ziduri și fără. Un joc destul de bun pentru listă vă cere numele.

## Configurare

| Opțiune | Ce face |
|---|---|
| Viteză | De la 1 (cel mai încet) la 9 |
| Ziduri | Cu ziduri, marginea terenului încheie jocul. Fără, șarpele iese pe partea opusă (și ia jumătate din puncte) |

OK începe un joc nou. Ambele sunt păstrate în `navigator.ini` sub `[plugin_snake]` (`speed`, `walls`).
