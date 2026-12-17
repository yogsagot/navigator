# Služby

*Nástroje > Zásuvné moduly > Služby* vypíše služby systému a ovládá je, prostřednictvím systemd, OpenRC, runit nebo SysVinit.

![Okno Služby: sedm jednotek s jejich stavem a tím, zda se spouštějí při startu systému](shots/services.svg)

| Klávesa | Co dělá |
|---|---|
| `Enter` | Zobrazí podrobnosti služby |
| `F3` | Zobrazí její protokol a sleduje jej |
| `F4` | Upraví její konfiguraci |
| `F5`, `F6`, `F7` | Spustí, restartuje, znovu načte |
| `F8`, `Del` | Zastaví, po dotazu |
| `Ctrl+E`, `Ctrl+D` | Povolí a zakáže spouštění při startu systému |
| `Ctrl+U` | Zobrazí vaše vlastní služby |
| `Ctrl+A` | Zobrazí jednotky všech typů |
| `Ctrl+S` | Filtruje seznam |
| `Ctrl+R` | Znovu načte seznam |

Změna systémové služby obvykle vyžaduje roota, což se vám nabídne.
