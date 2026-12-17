# Bînerî

Pêveka binaries nîşan dide ka pelekî xebatbar an pirtûkxaneyek çi ye. `F3` li ser yekê wê wekî darekê vedike, bi heman
awayî ku `F3` daneyên pelekî JSON nîşan dide: çiqilekê bi `Enter` an `Right` vekin, bi `F7` lê bigerin, nirxekê bi
`Ctrl+Shift+C` kopî bikin. `Shift+F3` derbasî baytên pelê dibe, û `Alt+F3` ji destpêkê ve baytan nîşan dide.

Pel bi baytên xwe yên pêşîn tê naskirin, ne bi navê xwe, ji ber vê yekê bernameyek bê dirêjkirin jî vedibe:

| Cure | Ji ku tê |
|---|---|
| ELF | Linux, BSD û piraniya pergalên din ên Unix: bername, pirtûkxaneyên `.so`, objeyên `.o`, modulên kernelê |
| PE | Windows û EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS û iOS, pelên gerdûnî yên ku çend mîmariyan dihewînin jî di nav de |

## Dar çi dihewîne

- **Pel**: rê, mezinahî û cure.
- **Serî**: 32 an 64 bit, rêza baytan, pêvajoker, cure (bername, pirtûkxane, obje), xala têketinê. Ji bo ELF,
  wergêrê bernameyê jî (girêdera dînamîk).
- **Seriyên bernameyê**, **Beş** (ELF, PE), **Fermanên barkirinê** û **Segment** (Mach-O): her beş di pelê de û di
  bîrê de li ku ye.
- **Dînamîk** (ELF): pirtûkxaneyên ku jê re pêwîst in, soname ya wê ya xwe û rêyên wê yên xebitandinê.
- **Pirtûkxaneyên pêwîst**: her pirtûkxaneya ku ew bar dike, û ew ê li ser vê komputerê li ku were dîtin, an *nehat
  dîtin*. Ji bo ELF ev ew e ku girêdera dînamîk dê bike: rêyên xebitandinê, `LD_LIBRARY_PATH`, `/etc/ld.so.cache` û
  pelrêçên standard, û tenê pirtûkxaneyek bi heman pêvajoker û mezinahiyê tê girtin. **Hemû pirtûkxaneyên barkirî**
  hewcedariyên pirtûkxaneyan ên wan bi xwe jî dişopîne, wekî `ldd`, bêyî ku tiştekî bixebitîne. Ji bo pelekî Windows
  tenê li pelrêça wî ya xwe tê nihêrtin.
- **Sembol**, **Sembolên dînamîk** (ELF, Mach-O), **Hawirde** û **Hinarde** (PE): her nav, cureya wî û navnîşana
  wî, an *nediyarkirî* gava pirtûkxaneyeke din wî peyda dike.
- **Rêzik**: rêzên nivîsa xwendbar di pelê de, wekî ku `strings` wan dibîne, her yek di bin offseta xwe de.
- **Pirsgirêk**: tiştê ku nehat xwendin, gava pel xera be an nîvco mabe. Tiştê ku hat xwendin dîsa jî tê nîşandan.

Pelekî mezin di bin qutiyeke *Pel tê xwendin* de tê xwendin, ku `Esc` wê betal dike. Tenê pelên li ser dîskê bi vî
awayî tên xwendin; li ser ajokereke din `F3` baytan nîşan dide.

Menuya klîka rast a panelekê (di bin *Pêvek* de) li ser pelekî xebatbar an pirtûkxaneyekê *Agahiyên bînerî* heye, ku
darê vedike jî gava `F3` ji bo nîşandana baytan hatibe mîhengkirin.

## Mîheng

`Vebijark > Mîheng > Bînerî`:

| Mîheng | Çi dike |
|---|---|
| *F3 agahiyên pelê xebatbar vedike* | Girtî be, `F3` baytên pelekî bînerî nîşan dide wekî yên her pelî; menuya klîka rast (di bin *Pêvek* de) dîsa jî darê vedike |
| *Rêzika herî kurt* | Hejmara herî kêm a tîpên li pey hev ku wekî rêzikek tên hesibandin (di destpêkê de 6) |
| *Herî zêde rêzikên lîstekirî* | Hejmara herî zêde ya rêzikan ku dar dihewîne (di destpêkê de 50000); 0 tu yekê nalîste û zûtir dixwîne |
