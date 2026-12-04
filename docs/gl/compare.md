# Comparación

## Comparar directorios

*Panel > Comparar directorios* compara por nome os ficheiros dos dous paneis.

![A caixa Comparar directorios: que comparar e que facer cos ficheiros que difiren](shots/compare-directories.svg)

- *Comparar tamaño*, *Comparar hora*, *Comparar atributos* e *Comparar contido* escollen o que fai que dous
  ficheiros do mesmo nome contén como iguais. Só *Comparar contido* le os ficheiros, e leva máis tempo.
- *Seleccionar* marca, en cada panel, os ficheiros sen par no outro. Copiar os ficheiros marcados dun panel ao
  outro pon ao día o outro directorio.
- *Desmarcar* quita en cambio as marcas a eses ficheiros.
- *Xanela, recursivo* compara os directorios con todo o que hai dentro, e abre a xanela Sincronizar.

## Sincronizar

A xanela Sincronizar lista cada ficheiro que está só nun lado ou que difire, co directorio do panel esquerdo á
esquerda. Cada fila ten unha acción: copiar á dereita, copiar á esquerda, eliminar ou omitir. A xanela propón unha,
e o menú *Sincronizar* cámbiaa para a fila baixo o cursor ou para todas as filas á vez.

![A xanela Sincronizar: tres ficheiros que difiren, cada un coa dirección na que se copiaría, e os tamaños e datas dos dous lados](shots/synchronize.svg)

- *Sincronizar*, `F5`, executa as accións, preguntando primeiro.
- *Comparar ficheiros*, `Enter` ou `F3`, mostra lado a lado os dous ficheiros da fila.
- *Comparar de novo*, `Ctrl+R`, le outra vez os dous directorios.
- *Mostrar só á esquerda*, *Mostrar só á dereita*, *Mostrar distintos* e *Mostrar idénticos* escollen que filas se
  listan.
- *Vista en árbore*, `Ctrl+T`, lista as filas como unha árbore de directorios.
- *Opcións* establece como se comparan os ficheiros, e unha [máscara de ficheiros](panels.md#máscaras-de-ficheiros) que di
  que ficheiros se miran.

### Opcións

*Opcións* na xanela Sincronizar establece que se compara e como. *Aceptar* compara de novo os dous directorios.

- *Máscara* escolle os ficheiros que se miran; baleira, compara todo. Os patróns sepáranse con `;`. Un `-` diante
  dun patrón deixa fóra os seus ficheiros, e unha `/` detrás dun nomea directorios: `*.py;-.git/`.
- *As horas son iguais* di canto de preto han de estar dúas horas: *Exactamente, ao segundo*, *Dentro de 2 segundos
  (FAT)* ou *Dentro dun minuto (FTP)*.
- *Ou separadas exactamente unha hora* toma tamén como iguais as horas separadas por unha hora, que é o que fai un
  cambio de hora de verán nun disco FAT.
- *Asimétrico: a dereita copia a esquerda* propón eliminar o que só ten o lado dereito, e copiar á dereita cada
  ficheiro que difire, sexa cal sexa o máis novo.

## Comparar ficheiros

*Ficheiro > Comparar ficheiros* mostra dous ficheiros lado a lado coas súas diferenzas marcadas. Toma os dous
ficheiros marcados do panel activo. Se non hai ningún marcado, toma o ficheiro baixo o cursor e o ficheiro do mesmo
nome do outro panel, ou, cando non hai ningún con ese nome, o ficheiro baixo o cursor do outro panel.

![Dúas versións dun ficheiro lado a lado, coas liñas cambiadas e engadidas marcadas](shots/compare-files.svg)
