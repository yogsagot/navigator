# Compartir na web

O complemento de compartir na web envía ficheiros a un teléfono, unha tableta ou outro ordenador da mesma rede, sen
cables, nube nin aplicacións: Navigator ofrece os ficheiros nunha páxina web temporal, e o outro dispositivo ábrea
escaneando un código QR.

## Compartir

Seleccione ficheiros (e directorios) e escolla `Utilidades > Complementos > Compartir na web...`, ou
*Compartir na rede...* no menú do botón dereito (en *Complementos*). Ábrese unha xanela con:

- un código QR: escanéeo coa cámara do teléfono para abrir a páxina;
- o enderezo, para escribilo no navegador doutro ordenador (*Copiar enderezo* pono no portapapeis);
- cantas veces se descargou algo, no título e xunto ao enderezo.

A páxina lista o que se comparte: cada ficheiro para descargar, cada directorio como un zip do que contén e, se hai
máis dun, todo xunto nun só zip. Peche a xanela, ou prema *Deter*, para rematar a compartición; tamén remata cando
Navigator se pecha. Pode seguir traballando en Navigator mentres comparte.

## O que convén saber sobre a seguridade

- O enderezo leva un código aleatorio. Un dispositivo sen el (ou cun código incorrecto) recibe *not found*, e nunca
  se ofrece nada máis: só o que vostede seleccionou, nunca outros ficheiros do ordenador. Unha ligazón dentro dun
  directorio compartido que leva fóra del queda fóra do seu zip.
- A compartición está só na rede local, e dura só mentres a súa xanela está aberta.
- A páxina é HTTP simple, non HTTPS: calquera persoa na mesma rede que vexa o enderezo podería descargar os
  ficheiros. Utilíceo nunha rede de confianza (a da casa, non a Wi-Fi dunha cafetaría).
- Un cortalumes neste ordenador pode impedir o acceso doutros dispositivos: permita o porto que se mostra no enderezo,
  ou fixe un porto (véxase abaixo) e permita ese.

## Recibir ficheiros

Con `allow_upload` activado, a páxina ten tamén *Send files here* (enviar ficheiros aquí): os ficheiros enviados
desde o teléfono chegan ao directorio do panel, cos seus propios nomes (numerados se o nome xa está ocupado), cada un
non máis grande ca o límite. Desactivado ao principio.

## Configuración

En `navigator.ini`, baixo `[plugin_share]`:

| Opción | Que fai |
|---|---|
| `allow_upload` | A páxina acepta ficheiros que se lle envían (desactivado ao principio) |
| `max_upload_mib` | O ficheiro máis grande que se pode enviar, en MiB (2048) |
| `address` | O enderezo no que compartir; baleiro, o enderezo deste ordenador na rede local |
| `port` | O porto; 0 (ao principio), calquera libre |

O código QR necesita o paquete de Python `segno`; sen el, a xanela mostra só o enderezo.
