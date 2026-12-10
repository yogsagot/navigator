# Criptografia

*Arquivo > Codificação > Criptografia* criptografa e descriptografa arquivos com o GnuPG (`gpg`) ou o `age`. Um
programa que não está instalado aparece esmaecido.

![A caixa Criptografar arquivos: o programa, uma frase-senha ou as chaves dos destinatários, e duas opções](shots/encryption.svg)

*Criptografar* atua sobre os arquivos marcados e tudo o que há dentro de um diretório marcado. Cada arquivo é gravado
ao lado de si mesmo como `NAME.gpg` ou `NAME.age`.

- *Programa* é *GnuPG (gpg)* ou *age*.
- *Criptogr. com* uma *Frase-senha*, digitada duas vezes, ou com as *Chaves dos destinatários*. Os destinatários são
  separados por espaços: IDs ou impressões digitais de chaves para o gpg, chaves ou arquivos de chaves para o age.
  *Chaves* escolhe entre as chaves do gpg.
- *Armadura ASCII* grava os arquivos criptografados como texto; o gpg os chama de `NAME.asc`.
- *Excluir originais* remove cada arquivo depois que sua cópia criptografada é gravada.

*Descriptografar* atua sobre os arquivos criptografados marcados, ou o que está sob o cursor, e grava cada um de
volta ao lado de si mesmo, com o nome sem a terminação. Uma frase-senha é pedida só quando um arquivo precisa de uma,
e uma única vez para todos.
