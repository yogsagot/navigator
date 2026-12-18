# Kasafortat

Shtojca e kasafortave hap kasaforta të enkriptuara në një panel: ju jepni fjalëkalimin, dhe paneli tregon skedarët
brenda, të dekriptuar, për të punuar me ta si me çdo dosje. Kyçja e kasafortës e mbyll sërish.

| Lloji | Çfarë është një kasafortë | Kërkon |
|---|---|---|
| gocryptfs | Një dosje që përmban `gocryptfs.conf` | `gocryptfs` dhe FUSE |
| CryFS | Një dosje që përmban `cryfs.config` | `cryfs` dhe FUSE |
| VeraCrypt | Një skedar vëllimi, `.hc` (ose `.tc` i TrueCrypt) | `veracrypt`, dhe leje për montim (e kërkon nëpërmjet sudo) |

Një lloj, programi i të cilit nuk është i instaluar, tregon çfarë duhet instaluar.

## Hapja

- `Enter` mbi `gocryptfs.conf` ose `cryfs.config` të një kasaforte, ose mbi një vëllim VeraCrypt.
- `Disku > Shtojcat > Kasaforta të enkriptuara > Hap kasafortën...`: kasaforta nën kursor, ose dosja e kasafortës ku ndodhet paneli.
- *Hap kasafortën...* në menynë e klikimit të djathtë të një kasaforte (nën *Shtojcat*).

Fjalëkalimi kërkohet në një kuti (sërish, nëse ishte i gabuar) dhe i jepet mjetit në mënyrë private: nuk shfaqet
kurrë në një rresht komandash që mund ta shohin përdorues të tjerë. Kasaforta hapet në një dosje private të
Navigator-it, dhe paneli shkon atje. Kasafortat e hapura renditen në kutinë `Alt+F1`/`Alt+F2`.

## Kyçja

`Disku > Shtojcat > Kasaforta të enkriptuara > Kyç kasafortën` kyç kasafortën ku ndodhet paneli (ose pyet cilën, kur janë hapur disa), dhe
*Kyç të gjitha* i kyç të gjitha. Çdo panel brenda saj kthehet fillimisht te dosja ku ndodhet kasaforta, që asgjë të mos
e mbajë të hapur; një kasafortë ende e zënë për një çast provohet sërish.

Kur Navigator mbyllet, kasafortat që ka hapur kyçen. Një kasafortë e lënë hapur nga një seancë që nuk përfundoi
normalisht rregullohet në nisjen e radhës.

## Cilësimet

Në `navigator.ini`, nën `[plugin_vaults]`:

| Cilësimi | Çfarë bën |
|---|---|
| `enter_opens_vault` | `Enter` mbi skedarin e konfigurimit ose vëllimin e një kasaforte hap kasafortën (aktiv në fillim); kur është joaktiv, `Enter` e hap si çdo skedar |
| `lock_on_exit` | Kyç kasafortat e hapura kur Navigator mbyllet (aktiv në fillim) |
