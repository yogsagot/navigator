# Binarī faili

Binarū failu spraudnis parōda, kas ir izpyldams fails voi biblioteka. `F3` iz taida tū attaisa kai kūku, taipat kai
`F3` parōda JSON faila datus: zoru attaisa ar `Enter` voi `Right`, meklej ar `F7`, vierteibu kopej ar `Ctrl+Shift+C`.
`Shift+F3` puorslādz iz faila baitim, i `Alt+F3` iz reizis parōda baitus.

Failu pazeist piec juo pyrmajim baitim, na piec nūsaukuma, tod attaisuos ari programa bez paplašynuojuma:

| Veids | Nu kurīnis tys nuok |
|---|---|
| ELF | Linux, BSD sistemys i vairums cytu Unix sistemu: programys, `.so` bibliotekys, `.o` objekti, kūdula moduli |
| PE | Windows i EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS i iOS, īskaitūt universalūs failus, kuruos ir vairuokys arhitekturys |

## Kas ir kūkā

- **Fails**: ceļš, izmārs i veids.
- **Viersroksts**: 32 voi 64 biti, baitu secteiba, procesors, tips (programa, biblioteka, objekts), īejis punkts. ELF
  failam ari programys interpretators (dinamiskais saisteituojs).
- **Programys viersroksti**, **Sadaļys** (ELF, PE), **Īluodis komandys** i **Segmenti** (Mach-O): kur kotra daļa ir
  failā i atmiņā.
- **Dinamiskuo sadaļa** (ELF): bibliotekys, kurys jam vajadzeigys, juo poša soname i palaisšonys ceļi.
- **Vajadzeigys bibliotekys**: kotra biblioteka, kū tys īluodej, i kur jei itymā datorā byutu atrosta, voi *nav
  atrosta*. ELF failam tys ir tys, kū dareitu dinamiskais saisteituojs: palaisšonys ceļi, `LD_LIBRARY_PATH`,
  `/etc/ld.so.cache` i nūklusiejuos direktorejis, jemūt tik taidys pošys procesora i izmāra biblioteku. **Vysys
  īluodātuos bibliotekys** seko ari pošu biblioteku vajadzeibom, kai tū dora `ldd`, nikuo napalaižūt. Windows failam
  meklej tik juo pošā direktorejā.
- **Simboli**, **Dinamiskī simboli** (ELF, Mach-O), **Importi** i **Eksporti** (PE): kotrs nūsaukums, juo veids i
  adress, voi *nadefināts*, jo tū dūd cyta biblioteka.
- **Virknis**: lasama teksta posmi failā, kai tūs atrūn `strings`, kotrs zam sovys nūbeidis.
- **Problemys**: tys, kū navareja nūlaseit, jo fails ir bojuots voi nūgrīzts. Tys, kū vareja nūlaseit, vīn tik teik
  ruodeits.

Lelu failu lasa ar lūgu *Lasa failu*, kū `Esc` atsauc. Itai lasa tik diskā esūšus failus; cytā diskā `F3` parōda
baitus.

Paneļa lobuos pūgys izvieļnē (zam *Spraudni*) iz izpyldama faila voi bibliotekys ir *Binarūs failu informaceja*, kas
attaisa kūku ari tod, jo `F3` ir īstateits ruodeit baitus.

## Īstatejumi

`Īstatejumi > Parametri > Binarī faili`:

| Īstatejums | Kū tys dora |
|---|---|
| *F3 attaisa izpyldama faila informaceju* | Jo izslēgts, `F3` ruoda binarū faila baitus taipat kai jebkuram failam; lobuos pūgys izvieļne (zam *Spraudni*) kūku vīn tik attaisa |
| *Eisuokuo virkne* | Mozuokais piec kuortys esūšu rakstzeimu skaits, kū uzskota par virkni (suokumā 6) |
| *Leluokais ruodamū virkņu skaits* | Leluokais virkņu skaits, kū kūks satur (suokumā 50000); 0 naruoda nivīnys i lasa uotruok |
