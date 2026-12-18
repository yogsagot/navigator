# Mga vault

Binubuksan ng plugin na vaults ang mga naka-encrypt na vault sa isang panel: ibibigay mo ang password, at ipapakita ng panel ang mga file sa loob, naka-decrypt, para magamit mo tulad ng anumang direktoryo. Kapag ni-lock ang vault, muli itong sasarhan.

| Uri | Ano ang vault | Kailangan |
|---|---|---|
| gocryptfs | Isang direktoryong may `gocryptfs.conf` | `gocryptfs` at FUSE |
| CryFS | Isang direktoryong may `cryfs.config` | `cryfs` at FUSE |
| VeraCrypt | Isang volume file, `.hc` (o `.tc` ng TrueCrypt) | `veracrypt`, at pahintulot na mag-mount (hinihingi ito sa pamamagitan ng sudo) |

Sinasabi ng isang uri na hindi naka-install ang programa kung ano ang dapat i-install.

## Pagbubukas

- `Enter` sa `gocryptfs.conf` o `cryfs.config` ng isang vault, o sa isang VeraCrypt volume.
- `Disk > Mga Plugin > Mga naka-encrypt na vault > Buksan ang vault...`: ang vault na nasa ilalim ng cursor, o ang direktoryo ng vault na kinaroroonan ng panel.
- *Buksan ang vault...* sa right-click menu ng isang vault (sa ilalim ng *Mga Plugin*).

Hinihingi ang password sa isang dialog box (muli, kung mali ito) at ibinibigay nang pribado sa tool: hindi ito kailanman lumalabas sa command line na makikita ng ibang user. Binubuksan ang vault sa isang pribadong direktoryo ng Navigator, at doon pupunta ang panel. Nakalista ang mga bukas na vault sa listahan ng `Alt+F1`/`Alt+F2`.

## Pag-lock

Ini-lock ng `Disk > Mga Plugin > Mga naka-encrypt na vault > I-lock ang vault` ang vault na kinaroroonan ng panel (o itinatanong kung alin, kapag marami ang bukas), at ini-lock ng *I-lock ang lahat* ang lahat ng ito. Bawat panel na nasa loob nito ay bumabalik muna sa direktoryong kinaroroonan ng vault, para walang humahawak dito nang bukas; sinusubukan muli ang isang vault na abala pa sandali.

Kapag nagsara ang Navigator, ini-lock ang mga vault na binuksan nito. Ang vault na naiwang bukas ng isang session na hindi natapos nang normal ay inaayos sa susunod na pagsisimula.

## Mga setting

Sa `navigator.ini`, sa ilalim ng `[plugin_vaults]`:

| Setting | Ano ang ginagawa |
|---|---|
| `enter_opens_vault` | Binubuksan ng `Enter` sa configuration file o volume ng isang vault ang vault (naka-on sa simula); kapag naka-off, binubuksan ito ng `Enter` tulad ng anumang file |
| `lock_on_exit` | Ini-lock ang mga bukas na vault kapag nagsara ang Navigator (naka-on sa simula) |
