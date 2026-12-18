# Seifi

Seifu spraudnis atver šifrētus seifus panelī: jūs ievadāt paroli, un panelis parāda iekšā esošos failus, atšifrētus,
lai ar tiem strādātu kā ar jebkuru direktoriju. Seifa slēgšana to atkal aizver.

| Veids | Kas ir seifs | Vajadzīgs |
|---|---|---|
| gocryptfs | Direktorija, kurā ir `gocryptfs.conf` | `gocryptfs` un FUSE |
| CryFS | Direktorija, kurā ir `cryfs.config` | `cryfs` un FUSE |
| VeraCrypt | Sējuma fails, `.hc` (vai TrueCrypt `.tc`) | `veracrypt` un tiesības montēt (tās tiek prasītas caur sudo) |

Veids, kura programma nav instalēta, pasaka, kas jāinstalē.

## Atvēršana

- `Enter` uz seifa `gocryptfs.conf` vai `cryfs.config` vai uz VeraCrypt sējuma.
- `Disks > Spraudņi > Šifrētie seifi > Atvērt seifu...`: seifs zem kursora vai seifa direktorija, kurā atrodas panelis.
- *Atvērt seifu...* seifa konteksta izvēlnē (zem *Spraudņi*).

Parole tiek prasīta dialoglodziņā (vēlreiz, ja tā bija nepareiza) un nodota rīkam slepeni: tā nekad neparādās
komandrindā, ko varētu redzēt citi lietotāji. Seifs tiek atvērts Navigator privātā direktorijā, un panelis pāriet uz
turieni. Atvērtie seifi ir uzskaitīti `Alt+F1`/`Alt+F2` sarakstā.

## Slēgšana

`Disks > Spraudņi > Šifrētie seifi > Slēgt seifu` slēdz seifu, kurā atrodas panelis (vai jautā, kuru, ja atvērti
vairāki), un *Slēgt visus* slēdz visus. Katrs panelis seifa iekšpusē vispirms atgriežas direktorijā, kurā atrodas
seifs, lai nekas to neturētu atvērtu; seifs, kas vēl brīdi ir aizņemts, tiek mēģināts vēlreiz.

Kad Navigator beidz darbu, tā atvērtie seifi tiek slēgti. Seifs, ko atstājusi atvērtu sesija, kas nebeidzās normāli,
tiek sakārtots nākamajā startā.

## Uzstādījumi

Failā `navigator.ini`, sadaļā `[plugin_vaults]`:

| Uzstādījums | Ko tas dara |
|---|---|
| `enter_opens_vault` | `Enter` uz seifa konfigurācijas faila vai sējuma atver seifu (sākumā ieslēgts); izslēgts — `Enter` to atver kā jebkuru failu |
| `lock_on_exit` | Slēgt atvērtos seifus, kad Navigator beidz darbu (sākumā ieslēgts) |
