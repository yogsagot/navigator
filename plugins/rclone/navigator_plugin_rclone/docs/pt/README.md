# rclone

O plugin rclone abre num painel qualquer remoto que o `rclone` conheça — Google Drive, OneDrive, Dropbox, Box, pCloud, Mega, Backblaze B2, um servidor WebDAV e uns setenta outros: navegue por eles, veja e edite arquivos, e copie-os para dentro e para fora com `F5`. Ele precisa do comando `rclone`; sem ele, a sua entrada fica acinzentada.

## Abrir um remoto

`Utilitários > Conexão > Remoto do rclone...` (ou *Remoto do rclone* em *Conexão* na lista de `Alt+F1`/`Alt+F2`) abre um gerenciador de conexões como o dos outros protocolos (a página de ajuda *Conexões*). Abaixo das suas conexões salvas, ele lista todos os remotos que o `rclone config` configurou, com o seu tipo; escolha um e *Conectar*. `Ctrl+R` lê a lista de novo.

- *Remoto* é o nome do remoto, exatamente como o `rclone config` o nomeou.
- *Diretório* é onde o painel começa; vazio é a raiz do remoto.
- *Configurar...* executa o `rclone config` numa janela, para configurar remotos, alterá-los ou removê-los.

Uma configuração do rclone mantida criptografada pede a sua senha uma vez, e ela pode ser guardada no chaveiro da área de trabalho.

Da linha de comando: `nav rclone://REMOTE/dir`.

## O que funciona

Listar, ver, editar, copiar para dentro e para fora, criar diretórios, renomear e excluir funcionam como no disco, até onde o serviço permite: num remoto que não consegue renomear um diretório, o diretório é copiado e o original é excluído.
