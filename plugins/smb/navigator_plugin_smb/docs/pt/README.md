# SMB (compartilhamento Windows)

O plugin SMB abre num painel os arquivos de um compartilhamento Windows ou Samba: navegue por eles, veja e edite arquivos, e copie-os para dentro e para fora com `F5`. Ele precisa do pacote Python `smbprotocol`, que é instalado junto com o plugin.

## Abrir um compartilhamento

`Utilitários > Conexão > SMB (compartilhamento Windows)...` (ou *SMB* em *Conexão* na lista de `Alt+F1`/`Alt+F2`) abre um gerenciador de conexões como o dos outros protocolos (a página de ajuda *Conexões*). O primeiro nome da linha *Compart./pasta* é o compartilhamento, e o que vem depois dele, um diretório dentro dele: `public/docs`. Se a linha ficar vazia, o painel lista os compartilhamentos do servidor.

A senha é pedida quando o servidor quer uma, e pode ser guardada no chaveiro da área de trabalho. Sem *Usuário*, o Navigator se conecta como convidado, ou com um tíquete Kerberos que você já tenha.

Da linha de comando: `nav smb://user@server/share/dir`.

## O que funciona

Listar, ver, editar, copiar para dentro e para fora, criar diretórios, renomear e excluir funcionam como no disco. As permissões do Windows não são mostradas nem alteradas.
