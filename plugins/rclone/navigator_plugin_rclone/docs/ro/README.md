# rclone

Pluginul rclone deschide într-un panou orice locație la distanță pe care o cunoaște `rclone` — Google Drive, OneDrive, Dropbox, Box, pCloud, Mega, Backblaze B2, un server WebDAV și încă vreo șaptezeci: le puteți răsfoi, puteți vizualiza și edita fișiere și le puteți copia înăuntru și în afară cu `F5`. Are nevoie de comanda `rclone`; fără ea, intrarea sa este gri.

## Deschiderea unei locații la distanță

`Utilitare > Legătură > Locație rclone la distanță...` (sau *Locație rclone la distanță* sub *Legătură* în lista `Alt+F1`/`Alt+F2`) deschide un manager de legături ca al celorlalte protocoale (pagina de ajutor *Conexiuni*). Sub legăturile dumneavoastră salvate, listează fiecare locație la distanță configurată de `rclone config`, cu tipul ei; alegeți una și *Conectare*. `Ctrl+R` citește lista din nou.

- *Locație la distanță* este numele locației, exact cum a numit-o `rclone config`.
- *Director* este locul unde pornește panoul; gol înseamnă rădăcina locației.
- *Configurare...* rulează `rclone config` într-o fereastră, pentru a configura locații la distanță, a le modifica sau a le elimina.

O configurație rclone păstrată criptată își cere parola o singură dată, iar parola poate fi păstrată în portcheiul desktopului.

Din linia de comandă: `nav rclone://REMOTE/dir`.

## Ce funcționează

Listarea, vizualizarea, editarea, copierea înăuntru și în afară, crearea de directoare, redenumirea și ștergerea funcționează ca pe disc, în măsura în care serviciul permite: la o locație la distanță care nu poate redenumi un director, directorul este copiat, iar originalul șters.
