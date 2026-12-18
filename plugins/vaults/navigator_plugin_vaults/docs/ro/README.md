# Seifuri

Pluginul vaults deschide seifuri criptate într-un panou: dați parola, iar panoul arată fișierele dinăuntru, decriptate,
ca să lucrați cu ele ca în orice director. Încuierea seifului îl închide din nou.

| Tip | Ce este un seif | Necesită |
|---|---|---|
| gocryptfs | Un director care conține `gocryptfs.conf` | `gocryptfs` și FUSE |
| CryFS | Un director care conține `cryfs.config` | `cryfs` și FUSE |
| VeraCrypt | Un fișier volum, `.hc` (sau `.tc` al TrueCrypt) | `veracrypt` și permisiunea de a monta (o cere prin sudo) |

Un tip al cărui program nu este instalat spune ce trebuie instalat.

## Deschidere

- `Enter` pe `gocryptfs.conf` sau `cryfs.config` al unui seif, ori pe un volum VeraCrypt.
- `Disc > Pluginuri > Seifuri criptate > Deschidere seif...`: seiful de sub cursor sau directorul de seif în care se
  află panoul.
- *Deschidere seif...* în meniul de clic dreapta (sub *Pluginuri*) al unui seif.

Parola este cerută într-o casetă de dialog (din nou, dacă a fost greșită) și predată instrumentului în mod privat: nu
apare niciodată pe o linie de comandă pe care ar putea-o vedea alți utilizatori. Seiful este deschis într-un director
privat al lui Navigator, iar panoul merge acolo. Seifurile deschise sunt listate în caseta `Alt+F1`/`Alt+F2`.

## Încuiere

`Disc > Pluginuri > Seifuri criptate > Încuiere seif` încuie seiful în care se află panoul (sau întreabă care, când sunt
deschise mai multe), iar *Încuierea tuturor* le încuie pe fiecare. Fiecare panou din interiorul lui se întoarce mai întâi în
directorul în care se află seiful, ca nimic să nu-l țină deschis; un seif încă ocupat pentru o clipă este încercat din
nou.

Când Navigator se închide, seifurile pe care le-a deschis sunt încuiate. Un seif lăsat deschis de o sesiune care nu s-a
încheiat normal este pus în ordine la următoarea pornire.

## Setări

În `navigator.ini`, sub `[plugin_vaults]`:

| Setare | Ce face |
|---|---|
| `enter_opens_vault` | `Enter` pe fișierul de configurare sau pe volumul unui seif deschide seiful (activată la început); dezactivată, `Enter` îl deschide ca pe orice fișier |
| `lock_on_exit` | Încuie seifurile deschise când Navigator se închide (activată la început) |
