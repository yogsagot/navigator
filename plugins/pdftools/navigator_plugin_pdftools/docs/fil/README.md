# Mga tool sa PDF

Gumagana ang mga tool sa PDF sa mga PDF file na napili sa panel: ang mga may marka, o ang nasa ilalim ng cursor. Nasa `Mga Utility > Mga plugin > Mga tool sa PDF` ang mga ito; nasa right-click menu rin ng isang PDF (sa ilalim ng *Mga Plugin*) ang *Paikutin ang mga pahina* at *Kunin ang mga pahina*.

Inilalagay ang bawat bagong file sa tabi ng orihinal, sa parehong direktoryo, at hindi kailanman pinapatungan ang isang umiiral na file: nilalagyan ng numero ang pangalang may gumagamit na, gaya ng `merged (2).pdf`. Ang tanging eksepsiyon ay ang *Paikutin ang mga pahina* na may *Palitan ang orihinal*. Isinusulat ang isang file nang buo o hindi talaga, at ipinapakita ng isang mahabang operasyon ang progreso nito at maaari itong ihinto.

## Pagsamahin

Inilalagay ng `Pagsamahin...` ang mga pahina ng mga napiling PDF (dalawa o higit pa) nang sunud-sunod sa isang bagong file. Inililista sila ng kahon sa ayos na susundan ng kanilang mga pahina: ilipat ang isa gamit ang *Iakyat pataas* at *Ibaba*, at bigyan ng pangalan ang bagong file (`merged.pdf` sa simula).

## Hatiin sa mga pahina

Nagiging sariling file ang bawat pahina ng bawat napiling PDF: nagbibigay ang `report.pdf` ng `report-001.pdf`, `report-002.pdf` at iba pa.

## Kunin ang mga pahina

Itinatanong kung aling mga pahina, saka isinusulat ang mga ito, sa ayos ng pagkakasulat, sa isang bagong file na ipinangalan sa kanila: `report-p1-3,5.pdf`. Isinusulat ang mga pahina gaya ng sa isang print dialog: ang `1-3, 5, 8-` ay ang mga pahina 1 hanggang 3, pahina 5, at pahina 8 hanggang sa dulo; inilalagay ng `3,1` ang pahina 3 bago ang pahina 1.

## Paikutin ang mga pahina

Itinatanong kung aling mga pahina (lahat sa simula) at saang direksiyon: 90 degree pakanan, 180 degree, o 90 degree pakaliwa. Napupunta ang resulta sa `report-rotated.pdf`, o, kapag may *Palitan ang orihinal*, sa mismong file.

## I-encrypt at i-decrypt

Humihingi ang `I-encrypt...` ng password nang dalawang beses at isinusulat ang `report-encrypted.pdf`, na humihingi ng password na iyon kapag binubuksan. Gumagamit ito ng AES-256 kapag naka-install ang Python package na `cryptography`; kung wala ito, ginagamit ang mas mahinang RC4 at sinasabi ito sa iyo.

Humihingi ang `I-decrypt...` ng password ng mga napiling naka-encrypt na PDF at isinusulat ang `report-decrypted.pdf` nang walang password.

Hindi maaaring pagsamahin, hatiin, kunan ng mga pahina o paikutin ang isang PDF na nangangailangan ng password: i-decrypt muna ito.
