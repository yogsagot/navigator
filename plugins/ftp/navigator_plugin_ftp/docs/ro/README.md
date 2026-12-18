# FTP

Pluginul FTP deschide într-un panou fișierele unui server FTP sau FTPS: le puteți răsfoi, vizualiza și edita și le puteți copia înăuntru și în afară cu `F5`. Nu are nevoie de nimic instalat: FTP face parte din Python.

## Deschiderea unui server

`Utilitare > Legătură > FTP...` (sau *FTP* sub *Legătură* în lista `Alt+F1`/`Alt+F2`) deschide un manager de legături ca al celorlalte protocoale (pagina de ajutor *Conexiuni*), cu încă o linie:

- *Criptare cu TLS (FTPS)*: bifată, sesiunea și datele trec prin TLS (`ftps://`); nebifată, se folosește FTP simplu (`ftp://`). O legătură nouă pornește nebifată.

Cu câmpul *Utilizator* lăsat gol, autentificarea se face ca anonim. Parola este cerută când serverul o vrea și poate fi păstrată în portcheiul desktopului.

Din linia de comandă: `nav ftp://user@host/dir` sau `nav ftps://host/`.

## Ce funcționează

Listarea, vizualizarea, editarea, copierea înăuntru și în afară, crearea de directoare, redenumirea, ștergerea și schimbarea permisiunilor funcționează ca pe disc. Un server care își listează fișierele cu `MLSD` dă orele lor exacte; `LIST`-ul unui server mai vechi este citit cât de bine se poate. O conexiune pe care serverul o întrerupe este refăcută.
