# Lista procesów

*Narzędzia > Wtyczki > Lista procesów* pokazuje działające procesy.

![Okno Lista procesów: osiem procesów z użytkownikiem, stanem, udziałem w CPU, pamięcią i poleceniem](shots/process-list.svg)

| Klawisz | Działanie |
|---|---|
| Pisanie, `F4` | Zawężenie listy do procesów, których polecenie, nazwa, użytkownik lub numer zawiera tekst; `Esc` czyści filtr |
| `Ctrl+T` | Pokazanie procesów jako drzewa rodziców i potomków |
| `Ctrl+H` | Pokazanie tylko własnych procesów |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Sortowanie według numeru, użytkownika, stanu, obciążenia CPU, pamięci, polecenia |
| `Left`, `Right` | Przewijanie długich poleceń |
| `F3` | Pokazanie szczegółów procesu |
| `F7` | Wysłanie wybranego sygnału |
| `F8`, `Del` | Zakończenie procesu, po pytaniu |
| `Ctrl+R` | Ponowne odczytanie listy |

Kliknięcie tytułu kolumny sortuje według niej. Gdy wysłanie sygnału zostanie odrzucone z braku uprawnień,
Navigator proponuje wysłanie go jako root.

## Monitor systemu

*Narzędzia > Wtyczki > Monitor systemu* pokazuje obciążenie każdego procesora, używaną pamięć i przestrzeń wymiany oraz
temperatury i prędkości wentylatorów zgłaszane przez komputer.

![Okno Monitor systemu: pasek dla każdego procesora, pamięci i przestrzeni wymiany oraz dwie temperatury](shots/system-monitor.svg)
