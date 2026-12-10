# Cifrado

*Archivo > Codificación > Cifrado* cifra y descifra archivos con GnuPG (`gpg`) o `age`. Un programa que no está
instalado aparece en gris.

![El cuadro Cifrar archivos: el programa, una frase de paso o las claves de los destinatarios, y dos opciones](shots/encryption.svg)

*Cifrar* actúa sobre los archivos marcados y todo lo que hay dentro de un directorio marcado. Cada archivo se
escribe junto a sí mismo como `NAME.gpg` o `NAME.age`.

- *Programa* es *GnuPG (gpg)* o *age*.
- *Cifrar para* una *Frase de paso*, escrita dos veces, o para *Claves de destinatarios*. Los destinatarios se
  separan con espacios: ID de clave o huellas para gpg, claves o archivos de claves para age. *Claves* elige entre
  las claves de gpg.
- *Armadura ASCII* escribe los archivos cifrados como texto; gpg los llama `NAME.asc`.
- *Eliminar originales* quita cada archivo una vez escrita su copia cifrada.

*Descifrar* actúa sobre los archivos cifrados marcados, o sobre el que está bajo el cursor, y escribe cada uno
junto a sí mismo con su nombre sin la terminación. La frase de paso solo se pide cuando un archivo la necesita, y
una sola vez para todos.
