# Serpe

Guíe unha serpe polo campo ata a súa comida. Cada bocado faina un anaco máis longa e suma puntos; chocar contra a
parede ou contra si mesma remata a partida. Escolla `≡ > Xogos > Serpe`.

## Xogar

O xogo agarda pola primeira tecla de frecha. Despois a serpe segue avanzando na dirección á que se virou por última
vez:

| Tecla | Que fai |
|---|---|
| Frechas | Xira. Dous xiros rápidos gárdanse os dous, así que un cambio de sentido axustado funciona; xirar directamente cara atrás ignórase |
| `Space`, `F3` | Pausa, ou continúa (unha frecha tamén continúa) |
| `F2` | Un xogo novo |
| `F4` | As mellores puntuacións |
| `F5` | Configurar |
| `Esc` | Pecha a xanela |

O xogo ponse en pausa por si só sempre que vostede cambie a outra xanela. Os puntos, a lonxitude da serpe, a
velocidade e a mellor puntuación ata agora móstranse enriba do campo. Encha o campo enteiro e gañará.

## Puntuación

Un bocado suma tantos puntos como a velocidade (de 1 a 9), o dobre coas paredes activadas: os xogos máis rápidos e
máis difíciles puntúan máis.

## Mellores puntuacións

Gárdanse as dez mellores partidas, por separado con paredes e sen elas. Unha partida o bastante boa para entrar na
lista pídelle o seu nome.

## Configurar

| Opción | Que fai |
|---|---|
| Velocidade | De 1 (a máis lenta) a 9 |
| Paredes | Con elas, o bordo do campo remata a partida. Sen elas: a serpe sae polo outro lado (e puntúa a metade) |

Aceptar comeza un xogo novo. Gárdanse ambas en `navigator.ini` en `[plugin_snake]` (`speed`, `walls`).
