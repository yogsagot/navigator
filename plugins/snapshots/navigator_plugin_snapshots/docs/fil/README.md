# Mga Snapshot

Ipinapakita ng plugin na snapshots ang mga naunang bersyon ng isang direktoryo o file, mula sa mga snapshot na itinatago na ng iyong file system:

| Uri | Saan nanggagaling |
|---|---|
| snapper | Mga Btrfs snapshot na ginawa ng snapper (openSUSE, Fedora at iba pa), kasama ang mga petsa at paglalarawan nila |
| Timeshift | Mga snapshot ng Timeshift, sa Btrfs mode at sa rsync mode (pati sa ibang disk) |
| ZFS | Mga snapshot ng isang ZFS dataset |
| `.snapshot` | Mga snapshot na iniaalok ng isang NetApp o ibang file server sa pamamagitan ng NFS o SMB |

Walang binabago: binabasa lamang ang mga snapshot, at ang pagbawi ng anuman ay isang karaniwang pagkopya.

## Mga naunang bersyon

Inililista ng `Disk > Mga plugin > Mga naunang bersyon...` ang mga snapshot na naglalaman ng direktoryo ng aktibong panel, pinakabago muna, ayon sa petsa, uri, pangalan at paglalarawan. Ang snapshot na kinuha bago umiral ang direktoryo ay nagsasabing *(wala pa noon)*. Pumili ng isa: pupunta ang aktibong panel sa direktoryo gaya noong nasa snapshot na iyon, at ang isa pang panel sa direktoryo gaya ngayon. Para ibalik ang isang file, kopyahin ito sa kabila gamit ang `F5`.

Kapag nasa loob na ng isang snapshot ang panel, nagsisimula ang listahan sa *Kasalukuyang bersyon*, na nagbabalik sa panel sa direktoryo gaya ngayon.

## Ihambing sa snapshot

Humihingi ng snapshot ang `Disk > Mga plugin > Ihambing sa snapshot...` sa parehong paraan, pinagtatabi ang mga panel, at binubuksan ang window na *I-sync*: bawat file na magkaiba sa pagitan ng snapshot at ngayon, hanggang sa kailaliman ng dalawang puno. Kinokopya ng `F5` ng window na ito ang napiling panig sa kabila, gaya sa `Ihambing ang mga direktoryo`.

## Mga bersyon ng isang file

Inililista ng *Mga bersyon ng file na ito*, sa right-click menu ng isang file (sa ilalim ng *Mga Plugin*), ang kopya ng file na iyon sa bawat snapshot na mayroon nito, pinakabago muna. Ipinapakita ng mga laki at petsa nila kung alin ang magkaiba. Tinitingnan ng `F3` ang isa, kinokopya ito pabalik ng `F5`, at bumabalik sa direktoryo ang `..`.

## Kapag walang nahanap

- Nasa file system na walang snapshot ang direktoryo (ext4, XFS na walang LVM snapshot): walang maipapakita.
- Pag-aari ng root ang mga snapshot. Sa openSUSE, root lamang ang makababasa ng `/.snapshots`, at sinasabi iyon ng plugin sa halip na walang mahanap. Para makita ang mga ito, patakbuhin ang Navigator bilang root, o payagan ang iyong user na basahin ang mga snapshot.
- Inililista ang mga ZFS snapshot ayon sa pangalan nang hindi sinisilip ang loob, kaya ang snapshot na kinuha bago umiral ang direktoryo ay malalaman lamang kapag binuksan mo ito.
