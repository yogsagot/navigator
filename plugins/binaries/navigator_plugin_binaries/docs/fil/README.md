# Mga binary

Ipinapakita ng binaries plugin kung ano ang isang executable o library. Binubuksan ito ng `F3` bilang puno, gaya ng
pagpapakita ng `F3` sa data ng isang JSON file: magbukas ng sanga gamit ang `Enter` o `Right`, maghanap gamit ang `F7`,
kopyahin ang isang value gamit ang `Ctrl+Shift+C`. Lumilipat ang `Shift+F3` sa mga byte ng file, at ipinapakita ng
`Alt+F3` ang mga byte mula pa sa simula.

Nakikilala ang isang file sa mga unang byte nito, hindi sa pangalan nito, kaya bumubukas din ang program na walang
extension:

| Uri | Saan ito nanggagaling |
|---|---|
| ELF | Linux, ang mga BSD at karamihan sa ibang Unix system: mga program, mga `.so` library, mga `.o` object, mga kernel module |
| PE | Windows at EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS at iOS, kasama ang mga universal file na may hawak na ilang architecture |

## Ano ang laman ng puno

- **File**: ang path, ang laki at ang uri.
- **Header**: 32 o 64 bit, ang byte order, ang processor, ang type (program, library, object), ang entry point. Para sa
  ELF, ang program interpreter (ang dynamic linker).
- **Mga program header**, **Mga section** (ELF, PE), **Mga load command** at **Mga segment** (Mach-O): kung nasaan ang
  bawat bahagi sa file at sa memory.
- **Dynamic** (ELF): ang mga library na kailangan nito, ang sarili nitong soname at ang mga run path nito.
- **Mga kailangang library**: bawat library na nilo-load nito, at kung saan ito matatagpuan sa computer na ito, o
  *hindi nakita*. Para sa ELF, ito ang gagawin ng dynamic linker: ang mga run path, `LD_LIBRARY_PATH`,
  `/etc/ld.so.cache` at ang mga default na direktoryo, at tinatanggap lang ang library na pareho ang processor at laki.
  Sinusundan din ng **Na-load ang lahat ng library** ang sariling mga pangangailangan ng mga library, gaya ng ginagawa
  ng `ldd`, nang walang pinapatakbong anuman. Para sa isang Windows file, sa sarili lang nitong direktoryo naghahanap.
- **Mga simbolo**, **Mga dynamic symbol** (ELF, Mach-O), **Mga import** at **Mga export** (PE): bawat pangalan, ang
  uri nito at ang address nito, o *hindi tinukoy* kapag ibang library ang nagbibigay nito.
- **Mga string**: ang mga tuloy-tuloy na nababasang teksto sa file, gaya ng nahahanap ng `strings`, bawat isa sa ilalim
  ng offset nito.
- **Mga problema**: ang hindi nabasa, kapag sira o putol ang file. Ipinapakita pa rin ang nabasa.

Binabasa ang malaking file sa ilalim ng kahong *Binabasa ang file*, na kinakansela ng `Esc`. Ang mga file lang na nasa
disk ang binabasa nang ganito; sa ibang drive, ipinapakita ng `F3` ang mga byte.

Ang right-click menu ng isang panel (sa ilalim ng *Mga plugin*) ay may *Impormasyon ng binary* sa isang executable file
o library, na nagbubukas ng puno kahit nakatakda ang `F3` na ipakita ang mga byte.

## Mga Setting

`Mga opsyon > Mga Setting > Mga binary`:

| Setting | Ano ang ginagawa |
|---|---|
| *Binubuksan ng F3 ang impormasyon ng executable* | Kapag naka-off, ipinapakita ng `F3` ang mga byte ng isang binary gaya ng sa anumang file; binubuksan pa rin ng right-click menu (sa ilalim ng *Mga plugin*) ang puno |
| *Pinakamaikling string* | Ang pinakakaunting magkakasunod na character na itinuturing na string (6 sa simula) |
| *Pinakamaraming string na ililista* | Ang pinakamaraming string na hawak ng puno (50000 sa simula); walang inililista ang 0 at mas mabilis itong magbasa |
