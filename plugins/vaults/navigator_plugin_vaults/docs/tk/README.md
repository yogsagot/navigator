# Seýfler

Seýfler plagini şifrlenen seýfleri panelde açýar: siz paroly berýärsiňiz, panel bolsa içindäki faýllary şifri açylan görnüşde görkezýär, olar bilen islendik bukja bilen bolşy ýaly işläp bolýar. Seýfi gulplamak ony ýene ýapýar.

| Görnüşi | Seýf näme | Näme gerek |
|---|---|---|
| gocryptfs | `gocryptfs.conf` saklaýan bukja | `gocryptfs` we FUSE |
| CryFS | `cryfs.config` saklaýan bukja | `cryfs` we FUSE |
| VeraCrypt | Göwrüm faýly, `.hc` (ýa-da TrueCrypt-iň `.tc` faýly) | `veracrypt` we birikdirmäge rugsat (ony sudo arkaly soraýar) |

Programmasy gurnalmadyk görnüş näme gurnamalydygyny aýdýar.

## Açmak

- Seýfiň `gocryptfs.conf` ýa-da `cryfs.config` faýlynda ýa-da VeraCrypt göwrüminde `Enter`.
- `Disk > Plaginler > Şifrlenen seýfler > Seýfi açmak...`: kursoryň astyndaky seýf ýa-da panel içinde duran seýf bukjasy.
- Seýfiň sag düwme menýusyndaky (*Plaginler* bölüminde) *Seýfi açmak...*.

Parol penjirede soralýar (nädogry bolsa, ýene) we gurala gizlin berilýär: ol beýleki ulanyjylaryň görüp biljek buýruk setirinde hiç haçan görünmeýär. Seýf Navigator-yň gizlin bukjasynda açylýar we panel şol ýere geçýär. Açyk seýfler `Alt+F1`/`Alt+F2` penjiresinde sanawlanýar.

## Gulplamak

`Disk > Plaginler > Şifrlenen seýfler > Seýfi gulplamak` paneliň içinde duran seýfini gulplaýar (ýa-da birnäçesi açyk bolsa, haýsysyny soraýar), *Ählisini gulplamak* bolsa olaryň hemmesini gulplaýar. Onuň içindäki her bir panel ilki seýfiň durýan bukjasyna gaýdyp barýar, şonuň üçin ony hiç zat açyk saklamaýar; bir salym meşgul bolan seýf ýene synanyşylýar.

Navigator ýapylanda, onuň açan seýfleri gulplanýar. Adaty tamamlanmadyk sessiýanyň açyk galdyran seýfi indiki başlanynda tertibe salynýar.

## Sazlamalar

`navigator.ini` içinde, `[plugin_vaults]` bölüminde:

| Sazlama | Näme edýär |
|---|---|
| `enter_opens_vault` | Seýfiň konfigurasiýa faýlynda ýa-da göwrüminde `Enter` seýfi açýar (başda açyk); öçürilen bolsa, `Enter` ony islendik faýl ýaly açýar |
| `lock_on_exit` | Navigator ýapylanda açyk seýfleri gulplamak (başda açyk) |
