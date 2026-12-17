# Git

Dinadala ng git plugin ang git sa Navigator: ang status ng bawat file at ang branch sa mga panel, at ang mga git tool
ng PyCharm -- ang history ng isang repository kasama ang mga branch nito, isang window para mag-stage at mag-commit ng
mga pagbabago, at ang kahon ng mga branch. Gumagana ito sa repository kung saan naroon ang aktibong panel, at ito mismo
ang nagpapatakbo ng command na `git`, kaya git lang na naka-install ang kailangan nito.

| Command | Key | Ang binubuksan nito |
|---|---|---|
| `Mga Utility > Mga plugin > Git > Log` | `Ctrl+Shift+G` | [Ang Log](#ang-log) |
| `Mga Utility > Mga plugin > Git > Commit...` | `Alt+Shift+G` | [Ang Commit window](#ang-commit-window) |
| `Mga Utility > Mga plugin > Git > Mga branch...` | `Ctrl+Shift+B` | [Mga branch](#mga-branch) |

Ang key na ginagamit na ng ibang plugin o ng sarili mong mga key binding ay iniiwang bakante; inililista ng
`Mga opsyon > Configuration > Mga key binding` ang mga key ng mga window sa ilalim ng *Git log* at *Git commit*. Sa
labas ng isang repository, naka-grey ang mga command, at sinasabi ng menu kung bakit. Ang right-click menu ng isang file sa panel (sa
ilalim ng *Mga Plugin*) ay may *Git: history ng file na ito*, na nagbubukas ng Log ng file na iyon lamang.

## Ang Log

Nasa kaliwa ang mga branch: *Lahat ng branch*, ang naka-checkout (*HEAD*), ang mga lokal, ang mga remote ayon sa
remote, at ang mga tag. Ipinapakita ng `Enter` sa isa ang history nito.

Nasa kanan ang mga commit, pinakabago muna, bawat isa ay may commit graph, ang mga branch at tag na nasa kanya, ang
subject, author, petsa at maikling hash nito. Ang tina-type ay napupunta sa linyang *Filter* sa itaas ng mga ito, na
nagpapanatili sa mga commit na ang subject, author o hash ay may bawat salitang na-type. Binabasa ng Log ang kasindami
ng commit na sinasabi ng `Mga opsyon > Mga Setting > Git` (1000 sa simula).

Sa ilalim ng mga commit ay ang nasa ilalim ng cursor (ang hash, author, petsa at buong mensahe nito) at ang mga file
na binago nito. Ipinapakita ng `Enter` o `F3` sa isang file ito katabi ng bersyon nito bago ang commit.

| Key | Ang ginagawa nito |
|---|---|
| `Tab`, `Shift+Tab` | Lumipat sa pagitan ng mga branch, mga commit at mga file |
| `Enter` | Sa branch, ipakita ang history nito; sa commit, pumunta sa mga file nito; sa file, ipakita ang mga pagbabago nito |
| `F3` | Ang file sa ilalim ng cursor katabi ng bersyon nito bago ang commit |
| `Ctrl+A` | Ang history ng bawat branch |
| `Ctrl+R` | Basahin muli ang repository |
| `Esc` | Isara ang window |

## Ang Commit window

Ang mga pagbabago sa work tree, sa ilalim ng *Mga conflict*, *Naka-stage*, *Mga pagbabago* at *Hindi
sinusubaybayan*, bawat file ay may letrang ibinibigay dito ng mga panel: `M` binago, `A` idinagdag, `D` binura, `R`
pinalitan ng pangalan, `?` hindi sinusubaybayan, `U` may conflict. Ang file na binago kapwa sa naka-stage at pagkatapos
nito ay nakalista nang dalawang beses.

| Key | Ang ginagawa nito |
|---|---|
| `Space`, `Ins` | I-stage ang file sa ilalim ng cursor, o i-unstage ito kung naka-stage na; sa heading ng isang grupo, ang buong grupo. Ang pag-stage ng file na may conflict ay nagmamarka ditong nalutas na |
| `Gray +`, `Gray -` | I-stage ang bawat pagbabago, i-unstage ang lahat |
| `Enter`, `F3` | Ang file katabi ng iba nitong bersyon: ang naka-stage na file katabi ng sa HEAD, ang iba katabi ng naka-stage |
| `F4` | I-edit ang file |
| `Ctrl+Enter` | Mag-commit |
| `Ctrl+R` | Basahin muli ang work tree |

Isulat ang mensahe sa linyang *Mensahe*, o ang kabuuan nito sa editor ng Navigator gamit ang *Mensahe...*: i-save ito
roon, at kukunin itong muli ng window. Lagyan ng tsek ang *Baguhin* para baguhin ang huling commit sa halip na gumawa ng
bago; ang walang lamang mensahe ay pupunuin noon ng mensahe ng huling commit. Naka-grey ang *Commit* hangga't walang
naka-stage o walang mensahe. Binabawi ng *Ibalik...* ang mga pagbabago sa file sa ilalim ng cursor (o sa buong
grupo, sa heading nito) pagkatapos magtanong; hindi ginagalaw ang mga file na hindi sinusubaybayan ng git.

Binabasa muli ng window ang work tree tuwing nagse-save ang Navigator ng file o natatapos sa pagkopya, paglipat o
pagbura.

Maaaring magdagdag ang ibang plugin ng mga paraan ng pagsulat ng mensahe sa menu na *Git* ng window: ang *Magmungkahi
ng mensahe (Assistant)...* ng assistant plugin ay sumusulat ng isa mula sa naka-stage.

## Mga branch

Isang kahon ng mga branch: ang naka-checkout ang pamagat nito, pagkatapos ay *Bagong branch...*, *I-checkout ang tag o
revision...*, ang mga lokal na branch at ang mga remote. Ang pagpili ng branch ay nagbubukas ng maaaring gawin dito:

- Lumilipat dito ang *I-checkout*. Ang remote branch ay china-checkout bilang bagong lokal na branch na sumusunod dito.
- Gumagawa ang *Bagong branch mula sa...* ng branch na nagsisimula roon at china-checkout ito.
- Mine-merge ito ng *I-merge sa kasalukuyan* sa naka-checkout na branch. Kapag huminto ang merge dahil sa mga
  conflict, sinasabi ito ng isang kahon: lutasin ang mga ito, i-stage ang mga file sa Commit window at mag-commit.
- Pinapalitan ng *Palitan ang pangalan...* ang pangalan ng lokal na branch.
- Binubura ng *Burahin* ang lokal na branch pagkatapos magtanong. Ang branch na ang mga commit ay wala sa ibang branch
  ay binubura lamang pagkatapos ng ikalawang tanong.

Kapag tumanggi ang git (halimbawa, dahil sa mga pagbabago sa work tree na mapapatungan ng checkout), ipinapakita ang
sarili nitong mensahe. Pagkatapos ng bawat pagbabago, binabasa muli ng mga panel at ng mga bukas na window ng plugin
ang repository.

## Status sa mga panel

Sa isang git work tree, bawat file at direktoryong inililista ng panel ay nagtatapos sa isang letra, sa mga kulay ng
mga entry na *VCS* ng `Mga opsyon > Mga kulay`:

| Letra | Kahulugan |
|---|---|
| `M` | Binago |
| `A` | Idinagdag (naka-stage) |
| `D` | Binura |
| `R` | Pinalitan ng pangalan o kinopya |
| `?` | Hindi sinusubaybayan |
| `!` | Binabalewala |
| `U` | Hindi na-merge: isang conflict na lulutasin |

Kinukuha ng direktoryo ang pinakamalakas na letra ng nagbago sa ilalim nito (`U`, pagkatapos `M`, `D`, `R`, `A`,
`?`); walang sinasabi ang binabalewalang file tungkol sa direktoryo nito. Pinangangalanan ng pamagat ng panel ang
branch, kasama kung gaano ito kalayo sa unahan at likuran ng upstream nito (`main ↑2↓1`; ipinapakita ng detached HEAD
ang commit nito), at sinasabi rin ng tooltip ng pamagat ang pareho sa mga salita. Nagbibigay-daan ang branch bago
maputol ang path nang masyadong maikli para mabasa.

Binabasa ang git pagkatapos ng bawat listing, sa sariling thread ng plugin, kaya hindi kailanman pinipigil ng mabagal
na `git status` ang isang panel. Kapag naka-on ang *Kusang i-refresh ang panel* (`Mga opsyon > File Manager > Ayusin`),
agad na nakikita ang `git add` o `git commit` na ginawa sa labas ng Navigator. Ang lokal na disk lamang ang binabasa,
hindi kailanman ang archive o ang listing na *Hanapin:*.

## Mga Setting

`Mga opsyon > Mga Setting > Git`:

| Setting | Ang ginagawa nito |
|---|---|
| *Mga commit na binabasa bawat beses* | Ilang commit ang binabasa ng Log |
| *Iguhit ang commit graph* | Ang graph katabi ng mga subject |
| *Buksan ang Log sa lahat ng branch* | Nagsisimula ang Log sa history ng bawat branch, kung hindi ay sa naka-checkout na branch |
| *Git status* | Ang letra ng bawat file at ang branch sa mga panel ([Status sa mga panel](#status-sa-mga-panel)) |
