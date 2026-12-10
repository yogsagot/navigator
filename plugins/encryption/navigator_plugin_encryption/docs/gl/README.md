# Cifrado

*Ficheiro > Codificación > Cifrado* cifra e descifra ficheiros con GnuPG (`gpg`) ou `age`. Un programa que non
está instalado aparece en gris.

![A caixa Cifrar ficheiros: o programa, unha frase de paso ou as claves dos destinatarios, e dúas opcións](shots/encryption.svg)

*Cifrar* actúa sobre os ficheiros marcados, e sobre todo o que hai dentro dun directorio marcado. Cada ficheiro
escríbese xunto a si mesmo como `NAME.gpg` ou `NAME.age`.

- *Programa* é *GnuPG (gpg)* ou *age*.
- *Cifrar para* unha *Frase de paso*, escrita dúas veces, ou para as *Claves dos destinatarios*. Os destinatarios
  sepáranse con espazos: ID de clave ou pegadas dixitais para gpg, claves ou ficheiros de claves para age.
  *Claves* escolle entre as claves de gpg.
- *Armadura ASCII* escribe os ficheiros cifrados como texto; gpg chámaos `NAME.asc`.
- *Eliminar orixinais* elimina cada ficheiro unha vez escrita a súa copia cifrada.

*Descifrar* actúa sobre os ficheiros cifrados marcados, ou o que está baixo o cursor, e escribe cada un de novo
xunto a si mesmo co seu nome sen a terminación. Só se pide unha frase de paso cando un ficheiro a necesita, e unha
soa vez para todos.
