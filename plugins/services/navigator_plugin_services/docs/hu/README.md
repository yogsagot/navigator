# Szolgáltatások

Az *Eszközök > Bővítmények > Szolgáltatások* felsorolja a rendszer szolgáltatásait, és vezérli őket a systemd, az OpenRC, a runit
vagy a SysVinit segítségével.

![A Szolgáltatások ablak: hét egység az állapotukkal, és hogy elindulnak-e rendszerindításkor](shots/services.svg)

| Billentyű | Mit csinál |
|---|---|
| `Enter` | Egy szolgáltatás részleteinek mutatása |
| `F3` | A naplójának mutatása és követése |
| `F4` | A konfigurációjának szerkesztése |
| `F5`, `F6`, `F7` | Indítás, újraindítás, újratöltés |
| `F8`, `Del` | Leállítás, rákérdezés után |
| `Ctrl+E`, `Ctrl+D` | A rendszerindításkori indítás engedélyezése és letiltása |
| `Ctrl+U` | A saját szolgáltatások mutatása |
| `Ctrl+A` | Minden típusú egység mutatása |
| `Ctrl+S` | A lista szűrése |
| `Ctrl+R` | A lista újraolvasása |

Egy rendszerszolgáltatás módosításához általában root szükséges, amit a Navigator felajánl.
