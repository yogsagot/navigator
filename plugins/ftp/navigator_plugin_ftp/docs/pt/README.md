# FTP

O plugin FTP abre num painel os arquivos de um servidor FTP ou FTPS: navegue por eles, veja e edite arquivos, e copie-os para dentro e para fora com `F5`. Não precisa de nada instalado: o FTP faz parte do Python.

## Abrir um servidor

`Utilitários > Conexão > FTP...` (ou *FTP* em *Conexão* na lista de `Alt+F1`/`Alt+F2`) abre um gerenciador de conexões como o dos outros protocolos (a página de ajuda *Conexões*), com uma linha a mais:

- *Criptografar com TLS (FTPS)*: marcada, a sessão e os dados passam por TLS (`ftps://`); desmarcada, é FTP simples (`ftp://`). Uma conexão nova começa desmarcada.

Com *Usuário* vazio, o login é feito como anônimo. A senha é pedida quando o servidor quer uma, e pode ser guardada no chaveiro da área de trabalho.

Da linha de comando: `nav ftp://user@host/dir` ou `nav ftps://host/`.

## O que funciona

Listar, ver, editar, copiar para dentro e para fora, criar diretórios, renomear, excluir e mudar permissões funcionam como no disco. Um servidor que lista os seus arquivos com `MLSD` dá os horários exatos deles; o `LIST` de um servidor mais antigo é lido da melhor forma possível. Uma conexão que o servidor derruba é refeita.
