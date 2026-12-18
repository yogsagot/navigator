# SMB (partajare Windows)

Pluginul SMB deschide într-un panou fișierele unei partajări Windows sau Samba: le puteți răsfoi, vizualiza și edita și le puteți copia înăuntru și în afară cu `F5`. Are nevoie de pachetul Python `smbprotocol`, pe care îl aduce instalarea pluginului.

## Deschiderea unei partajări

`Utilitare > Legătură > SMB (partajare Windows)...` (sau *SMB* sub *Legătură* în lista `Alt+F1`/`Alt+F2`) deschide un manager de legături ca al celorlalte protocoale (pagina de ajutor *Conexiuni*). Primul nume de pe linia *Partajare/dosar* este partajarea, iar ce urmează după el, un director din interiorul ei: `public/docs`. Dacă linia rămâne goală, panoul listează partajările serverului.

Parola este cerută când serverul o vrea și poate fi păstrată în portcheiul desktopului. Fără *Utilizator*, Navigator se conectează ca vizitator sau cu un tichet Kerberos pe care îl aveți deja.

Din linia de comandă: `nav smb://user@server/share/dir`.

## Ce funcționează

Listarea, vizualizarea, editarea, copierea înăuntru și în afară, crearea de directoare, redenumirea și ștergerea funcționează ca pe disc. Permisiunile Windows nu sunt afișate și nici modificate.
