# Listă de procese

*Utilitare > Pluginuri > Listă de procese* afișează procesele care rulează.

![Fereastra Listă de procese: opt procese cu utilizatorul, starea, cota de CPU, memoria și comanda lor](shots/process-list.svg)

| Tastă | Ce face |
|---|---|
| Tastare, `F4` | Filtrează lista la procesele a căror comandă, nume, utilizator sau număr conține textul; `Esc` îl golește |
| `Ctrl+T` | Afișează procesele ca arbore de părinți și copii |
| `Ctrl+H` | Afișează doar procesele dumneavoastră |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Sortează după număr, utilizator, stare, încărcare CPU, memorie, comandă |
| `Left`, `Right` | Derulează comenzile lungi |
| `F3` | Afișează detaliile unui proces |
| `F7` | Trimite un semnal pe care îl alegeți |
| `F8`, `Del` | Încheie procesul, după confirmare |
| `Ctrl+R` | Citește lista din nou |

Un clic pe titlul unei coloane sortează după ea. Când un semnal este refuzat din lipsă de permisiune, vi se oferă
posibilitatea de a-l trimite ca root.

## Monitor de sistem

*Utilitare > Pluginuri > Monitor de sistem* afișează încărcarea fiecărui procesor, memoria și swap-ul folosite, precum și
temperaturile și turațiile ventilatoarelor raportate de mașină.

![Fereastra Monitor de sistem: o bară pentru fiecare procesor, memoria și swap-ul, și două temperaturi](shots/system-monitor.svg)
