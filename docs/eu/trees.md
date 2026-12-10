# Karpeta-zuhaitzak

Zuhaitz batek karpetak erakusten ditu, barruko karpetak azpian koskatuta.

| Tekla | Zer egiten duen |
|---|---|
| `Up`, `Down` | Kurtsorea mugitzen dute |
| `Right` | Karpeta irekitzen du eta barrura sartzen da |
| `Left` | Dagoen karpetara joaten da |
| `+`, `-` edo `Space` | Karpeta irekitzen edo ixten du |
| `*` | Karpeta guztiak irekitzen ditu |
| `Enter` | Karpeta hautatzen du |
| `Ctrl+S` | Bilatzen du: idatzi izen baten hasiera; `/` teklak aurkitutako karpetaren barruan jarraitzen du |

Zuhaitz batek karpeta ezkutuak erakusten ditu panelak erakusten dituenean (`Ctrl+H`).

## Panel baten aldameneko zuhaitza

`Ctrl+T` teklak zuhaitz bat jartzen du aktibo ez dagoen panelaren lekuan. Panel aktiboa jarraitzen du, eta panelak
hura: zuhaitzean kurtsorea karpeta batean uzteak karpeta hori panelean erakusten du. [Fitxategi-panelak](settings.md#fitxategi-panelak)
ezarpen-orrian *Karpeta automatikoki aldatu* markatu gabe badago, `Enter` teklak soilik egiten du.

![Karpeta-zuhaitza panel baten lekuan, karpetaren bide-izenarekin eta azpian zenbatutako fitxategiekin](shots/tree-panel.svg)

## Aldatu karpeta

`Alt+T` teklak zuhaitz bat irekitzen du koadro batean, panel aktiboaren karpeta hautatzeko. *MkDir* aukerak karpeta
bat sortzen du kurtsorearen azpian, eta *Irakurri* aukerak zuhaitza berriro irakurtzen du.

![Aukeratu karpeta koadroa: zuhaitza ezkerrean kurtsorea src gainean duela, eta bere botoiak eskuinean](shots/change-directory.svg)

## Zuhaitz-leihoa

![Karpeta-zuhaitza leihoa: proiektuaren karpetak, src irekita eta kurtsorearen azpian, eta azpian bertako fitxategi-kopurua eta tamaina](shots/tree-window.svg)

*Diskoa > Karpeta-zuhaitza* aukerak zuhaitza mahaigaineko bere leiho batean irekitzen du, eta irekita jarraitzen du
beste nonbait lan egiten duzun bitartean. Karpeta baten gainean `Enter` sakatuz, fitxategi-kudeatzaile aktiboaren
panel aktiboa hara bidaltzen da. Leihoak bere *Zuhaitza* menua du, *Irakurri* (`Ctrl+R`), *Bilaketa azkarra*
(`Ctrl+S`) eta *Itxi* aukerekin; `Esc` teklak ere ixten du.
