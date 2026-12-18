# Snapshot

Programu-jalizi ya snapshot huonyesha matoleo ya awali ya folda au faili, kutoka kwenye snapshot ambazo mfumo wako wa faili tayari unazihifadhi:

| Aina | Zinakotoka |
|---|---|
| snapper | Snapshot za Btrfs zinazotengenezwa na snapper (openSUSE, Fedora na nyinginezo), pamoja na tarehe na maelezo yake |
| Timeshift | Snapshot za Timeshift, katika hali ya Btrfs na katika hali ya rsync (hata kwenye diski nyingine) |
| ZFS | Snapshot za seti ya data ya ZFS |
| `.snapshot` | Snapshot ambazo NetApp au seva nyingine ya faili hutoa kupitia NFS au SMB |

Hakuna kinachobadilishwa: snapshot husomwa tu, na kurejesha kitu ni unakili wa kawaida.

## Matoleo ya awali

`Diski > Programu-jalizi > Matoleo ya awali...` huorodhesha snapshot zilizo na folda ya paneli inayotumika, mpya kwanza, kwa tarehe, aina, jina na maelezo. Snapshot iliyopigwa kabla folda haijakuwepo huonyesha *(haikuwepo wakati huo)*. Chagua moja: paneli inayotumika huenda kwenye folda jinsi ilivyokuwa katika snapshot hiyo, na paneli nyingine kwenye folda jinsi ilivyo sasa. Ili kurejesha faili, inakili kuvuka kwa `F5`.

Paneli ikiwa tayari iko ndani ya snapshot, orodha huanza na *Toleo la sasa*, ambalo huirudisha kwenye folda jinsi ilivyo sasa.

## Linganisha na snapshot

`Diski > Programu-jalizi > Linganisha na snapshot...` huuliza snapshot kwa njia hiyohiyo, huweka paneli kando kando, na hufungua dirisha la *Sawazisha*: kila faili inayotofautiana kati ya snapshot na sasa, hadi ndani kabisa ya miti yote miwili. `F5` yake hunakili upande uliochaguliwa kuvuka, kama katika `Linganisha folda`.

## Matoleo ya faili

*Matoleo ya faili hii*, katika menyu ya kubofya kulia ya faili (chini ya *Programu-jalizi*), huorodhesha nakala ya faili hiyo katika kila snapshot iliyo nayo, mpya kwanza. Ukubwa na tarehe zake huonyesha zipi zinatofautiana. `F3` huonyesha moja, `F5` huinakili kurudi, na `..` hurudi kwenye folda.

## Kisipopatikana chochote

- Folda iko kwenye mfumo wa faili usio na snapshot (ext4, XFS bila snapshot za LVM): hakuna cha kuonyesha.
- Snapshot ni mali ya root. Kwenye openSUSE, `/.snapshots` inaweza kusomwa na root pekee, na programu-jalizi husema hivyo badala ya kutopata chochote. Endesha Navigator kama root, au mruhusu mtumiaji wako asome snapshot, ili kuziona.
- Snapshot za ZFS huorodheshwa kwa jina bila kuchunguzwa ndani yake, kwa hiyo snapshot iliyopigwa kabla folda haijakuwepo hugundulika tu unapoifungua.
