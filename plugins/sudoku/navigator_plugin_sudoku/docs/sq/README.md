# Sudoku

Mbushni rrjetën në mënyrë që çdo rresht, çdo kolonë dhe çdo katror 3 × 3 të ketë shifrat nga 1 deri në 9, secilën
një herë. Zgjidhni `≡ > Lojëra > Sudoku`. Çdo enigmë krijohet e re dhe ka saktësisht një zgjidhje.

## Si luhet

| Tasti | Çfarë bën |
|---|---|
| Shigjetat | Lëvizin kursorin (përtej një skaji, rrotull në anën tjetër) |
| `1`–`9` | Vendos shifrën; e njëjta shifër përsëri e fshin |
| `Del`, `Backspace`, `0` | Pastron kutinë |
| `Ins`, `P` | Mënyra lapsi e ndezur ose e fikur: shifrat atëherë bëhen shënime |
| `Alt+1`–`Alt+9` | Një shënim, në cilëndo mënyrë |
| `F3` | Ndihmë |
| `F6` | Kontrollo |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Zhbëj / Ribëj |
| `F2` | E re: një enigmë e re |
| `F4` | Rekordet |
| `F5` | Cilësime |
| `Esc` | Mbyll dritaren |

Një klikim zgjedh një kuti. Shifrat e vetë enigmës janë të theksuara dhe nuk mund të ndryshohen. Një shifër që përplaset
me një tjetër në rreshtin, kolonën ose katrorin e saj shfaqet me të kuqe, dhe çdo kuti që ka shifrën nën kursor
shënohet.

**Shënime**: shifra të vogla në një kuti (shfaqen deri në tre; rreshti nën rrjetë i liston të gjitha shënimet e kutisë
nën kursor). Vendosja e një shifre e heq atë nga shënimet përreth.

**Ndihmë** mbush një kuti dhe tregon pse: është e vetmja shifër që përshtatet aty, ose vendi i vetëm që i mbetet një
shifre në rreshtin, kolonën ose katrorin e saj. **Kontrollo** shënon kutitë e plotësuara gabim, deri në lëvizjen tuaj
të radhës.

## Kthimi te një enigmë

Mbyllni dritaren, ose dilni nga Navigator, me një enigmë të papërfunduar, dhe ajo kthehet ashtu siç e latë (me
shënime, kohë e gjithçka) herën tjetër që hapni Sudoku. `F2` nis në vend të saj një të re.

## Rekordet

Ruhen dhjetë kohët më të mira për çdo vështirësi. Një enigmë e zgjidhur me ndihmë nuk renditet.

## Cilësime

| Vështirësia | Çfarë kërkon zgjidhja |
|---|---|
| E lehtë | Vetëm kuti ku përshtatet një shifër e vetme; të paktën 36 shifra të dhëna |
| Mesatare | Edhe shifra që kanë mbetur me një vend të vetëm në rresht, kolonë ose katror |
| E vështirë | Më shumë se kaq: çifte, zinxhirë ose provimi i një shifre |

OK krijon një enigmë të re. Ruhet në `navigator.ini` si `difficulty` nën `[plugin_sudoku]`.
