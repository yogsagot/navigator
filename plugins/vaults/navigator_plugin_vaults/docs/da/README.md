# Bokse

Boks-pluginet åbner krypterede bokse i et panel: du giver adgangskoden, og panelet viser filerne indeni, dekrypteret,
så du kan arbejde med dem som i enhver mappe. Låser du boksen, lukkes den igen.

| Type | Hvad en boks er | Kræver |
|---|---|---|
| gocryptfs | En mappe med `gocryptfs.conf` | `gocryptfs` og FUSE |
| CryFS | En mappe med `cryfs.config` | `cryfs` og FUSE |
| VeraCrypt | En drevfil, `.hc` (eller TrueCrypts `.tc`) | `veracrypt` og tilladelse til at montere (den beder om den gennem sudo) |

En type, hvis program ikke er installeret, fortæller, hvad der skal installeres.

## Åbning

- `Enter` på en boks' `gocryptfs.conf` eller `cryfs.config` eller på et VeraCrypt-drev.
- `Disk > Plugins > Krypterede bokse > Åbn boks...`: boksen under markøren eller den boksmappe, panelet står i.
- *Åbn boks...* i en boks' højrekliksmenu (under *Plugins*).

Adgangskoden bliver bedt om i en dialogboks (igen, hvis den var forkert) og givet privat til værktøjet: den vises aldrig
på en kommandolinje, som andre brugere kunne se. Boksen åbnes i en privat mappe hos Navigator, og panelet går derhen.
Åbne bokse står i listen ved `Alt+F1`/`Alt+F2`.

## Låsning

`Disk > Plugins > Krypterede bokse > Lås boks` låser den boks, panelet står i (eller spørger hvilken, når flere er
åbne), og *Lås alle* låser hver eneste. Hvert panel inde i den går først tilbage til mappen, hvor boksen ligger, så
intet holder den åben; en boks, der stadig er optaget et øjeblik, forsøges igen.

Når Navigator afsluttes, låses de bokse, det har åbnet. En boks, der er efterladt åben af en session, som ikke sluttede
normalt, ryddes op ved næste start.

## Indstillinger

I `navigator.ini`, under `[plugin_vaults]`:

| Indstilling | Hvad den gør |
|---|---|
| `enter_opens_vault` | `Enter` på en boks' konfigurationsfil eller drev åbner boksen (slået til fra start); slået fra åbner `Enter` den som enhver anden fil |
| `lock_on_exit` | Lås de åbne bokse, når Navigator afsluttes (slået til fra start) |
