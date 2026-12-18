# Kutxa gotorrak

Kutxa gotorren osagarriak kutxa gotor zifratuak panel batean irekitzen ditu: pasahitza ematen duzu, eta panelak barruko fitxategiak erakusten ditu, deszifratuta, edozein karpetarekin bezala lan egiteko. Kutxa gotorra blokeatzean berriro ixten da.

| Mota | Zer den kutxa gotor bat | Behar duena |
|---|---|---|
| gocryptfs | `gocryptfs.conf` duen karpeta bat | `gocryptfs` eta FUSE |
| CryFS | `cryfs.config` duen karpeta bat | `cryfs` eta FUSE |
| VeraCrypt | Bolumen-fitxategi bat, `.hc` (edo TrueCrypt-en `.tc`) | `veracrypt`, eta muntatzeko baimena (sudo bidez eskatzen du) |

Programa instalatuta ez duen motak zer instalatu behar den esaten du.

## Irekitzea

- `Enter` kutxa gotor baten `gocryptfs.conf` edo `cryfs.config` fitxategian, edo VeraCrypt bolumen batean.
- `Diskoa > Osagarriak > Kutxa gotor zifratuak > Ireki kutxa gotorra...`: kurtsorearen azpiko kutxa gotorra, edo panela dagoen kutxa gotorraren karpeta.
- *Ireki kutxa gotorra...* kutxa gotor baten eskuineko klikeko menuan (*Osagarriak* azpian).

Pasahitza koadro batean eskatzen da (berriro, okerra bazen) eta tresnari modu pribatuan ematen zaio: ez da inoiz agertzen beste erabiltzaileek ikus dezaketen komando-lerro batean. Kutxa gotorra Navigator-en karpeta pribatu batean irekitzen da, eta panela hara joaten da. Irekitako kutxa gotorrak `Alt+F1`/`Alt+F2` koadroan zerrendatzen dira.

## Blokeatzea

`Diskoa > Osagarriak > Kutxa gotor zifratuak > Blokeatu kutxa gotorra` aukerak panela dagoen kutxa gotorra blokeatzen du (edo zein galdetzen du, hainbat irekita daudenean), eta *Blokeatu denak* aukerak guztiak blokeatzen ditu. Barruan dagoen panel bakoitza lehenik kutxa gotorra dagoen karpetara itzultzen da, ezerk irekita eduki ez dezan; une batez oraindik lanpetuta dagoen kutxa gotorra blokeatzen berriro saiatzen da Navigator.

Navigator ixten denean, berak irekitako kutxa gotorrak blokeatzen dira. Behar bezala amaitu ez zen saio batek irekita utzitako kutxa gotorra hurrengo abiaraztean txukuntzen da.

## Ezarpenak

`navigator.ini` fitxategian, `[plugin_vaults]` atalean:

| Ezarpena | Zer egiten du |
|---|---|
| `enter_opens_vault` | `Enter` teklak kutxa gotor baten konfigurazio-fitxategian edo bolumenean kutxa gotorra irekitzen du (hasieran aktibatuta); desaktibatuta, `Enter` teklak edozein fitxategi bezala irekitzen du |
| `lock_on_exit` | Irekitako kutxa gotorrak blokeatzen ditu Navigator ixten denean (hasieran aktibatuta) |
