# Buscaminas

O xogo do campo de minas: algunhas celas do campo agochan minas. Abra todas as celas que non sexan mina; unha cela
aberta indica cantas minas ten ao seu arredor. Se abre unha mina, perde a partida. Escolla `≡ > Xogos > Buscaminas`.

## Xogar

A primeira cela nunca é unha mina, e abre unha zona desde a que comezar. Unha cela sen minas arredor abre tamén as
súas veciñas. Marque cunha bandeira unha cela da que estea seguro; o contador enriba do campo mostra as minas que
quedan, menos as súas bandeiras.

| Rato | Que fai |
|---|---|
| Botón esquerdo | Abre a cela. Sobre un número aberto que xa ten todas as súas bandeiras, abre todas as demais celas arredor |
| Botón dereito | Pon unha bandeira nunha cela; outra vez, un signo de interrogación (vexa Configurar); outra vez, nada |
| Botón central | Abre arredor dun número aberto, como fai o botón esquerdo sobre el |

| Tecla | Que fai |
|---|---|
| Frechas, `Home`, `End`, `PgUp`, `PgDn` | Moven o cursor |
| `Space`, `Enter` | Abre a cela, ou arredor dun número aberto |
| `F`, `Ins` | Bandeira, signo de interrogación, nada |
| `F2` | Un xogo novo |
| `F4` | Os mellores tempos |
| `F5` | Configurar |
| `Esc` | Pecha a xanela |

O reloxo arranca coa primeira cela e detense mentres vostede estea noutra xanela.

## Mellores tempos

Gárdanse os dez mellores tempos de cada campo. Un tempo o bastante bo para entrar na lista pídelle o seu nome.

## Configurar

| Opción | Que fai |
|---|---|
| Campo | Principiante (9 × 9, 10 minas), Intermedio (16 × 16, 40 minas), Experto (30 × 16, 99 minas) ou Personalizado |
| Anchura, Altura, Minas | O campo personalizado: de 5 a 30 de ancho, de 5 a 16 de alto, polo menos unha mina e unha cela libre |
| Signos de interrogación | O segundo clic dereito sobre unha bandeira pon un signo de interrogación; desactivado, quita a bandeira |

Aceptar comeza un xogo novo. Gárdanse en `navigator.ini` en `[plugin_mines]`.
