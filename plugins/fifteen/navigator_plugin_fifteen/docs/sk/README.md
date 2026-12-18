# Pätnástka

Posúvačka s kameňmi: očíslované kamene v štvorci s jedným voľným miestom, ktoré treba posúvaním vrátiť do poradia,
1 vľavo hore a voľné miesto vpravo dole. Zvoľte `≡ > Hry > Pätnástka`.

## Ako hrať

- Kláves so šípkou posunie do voľného miesta kameň, ktorý je vedľa neho: `Left` posunie doľava kameň napravo od
  voľného miesta.
- Kliknutie na ktorýkoľvek kameň v riadku alebo stĺpci voľného miesta posunie ten kameň a kamene medzi ním a voľným
  miestom, každý o jedno miesto.
- Kameň, ktorý už je na svojom mieste, sa vykreslí inou farbou.

Ťahy a čas sa zobrazujú nad doskou. Hodiny sa spustia prvým ťahom a zastavia sa, kým ste v inom okne. Každé
zamiešanie sa dá vyriešiť.

| Kláves | Čo robí |
|---|---|
| `F2` | Nová hra |
| `F4` | Najlepšie výsledky |
| `F5` | Nastavenie |
| `Esc` | Zatvorí okno |

To isté je v ponuke okna *Hra* a v jeho kontextovej ponuke (pravé tlačidlo myši).

## Najlepšie výsledky

Pre každú veľkosť dosky sa uchováva desať najlepších hier: najmenej ťahov ako prvé, čas vedľa nich. Hra, ktorá je
dosť dobrá na zoznam, sa opýta na vaše meno.

## Nastavenie

Veľkosť dosky: 3 × 3 (osem kameňov), 4 × 4 (klasická pätnástka), 5 × 5 alebo 6 × 6. OK na nej spustí novú hru.
Uchováva sa v `navigator.ini` ako `size` v sekcii `[plugin_fifteen]`.
