# Snapshots

O plugin de snapshots mostra versões anteriores de um diretório ou de um arquivo, a partir dos snapshots que o seu
sistema de arquivos já guarda:

| Tipo | De onde vêm |
|---|---|
| snapper | Snapshots Btrfs feitos pelo snapper (openSUSE, Fedora e outros), com suas datas e descrições |
| Timeshift | Os snapshots do Timeshift, no modo Btrfs e no modo rsync (também em outro disco) |
| ZFS | Os snapshots de um dataset ZFS |
| `.snapshot` | Os snapshots que um NetApp ou outro servidor de arquivos oferece por NFS ou SMB |

Nada é alterado: os snapshots são apenas lidos, e recuperar algo é uma cópia comum.

## Versões anteriores

`Disco > Plugins > Versões anteriores...` lista os snapshots que contêm o diretório do painel ativo, do mais novo para
o mais antigo, por data, tipo, nome e descrição. Um snapshot feito antes de o diretório existir diz
*(não existia então)*. Escolha um: o painel ativo vai para o diretório como era naquele snapshot, e o outro painel para
o diretório como é agora. Para restaurar um arquivo, copie-o para o outro lado com `F5`.

Quando o painel já está dentro de um snapshot, a lista começa com *Versão atual*, que o leva de volta ao diretório como
é agora.

## Comparar com snapshot

`Disco > Plugins > Comparar com snapshot...` pede um snapshot da mesma forma, põe os painéis lado a lado e abre a
janela *Sincronizar*: cada arquivo que difere entre o snapshot e agora, descendo pelas duas árvores. O seu `F5` copia o
lado escolhido para o outro, como em `Comparar diretórios`.

## Versões de um arquivo

*Versões deste arquivo*, no menu de clique direito de um arquivo (em *Plugins*), lista a cópia desse arquivo em cada
snapshot que tem uma, da mais nova para a mais antiga. Os tamanhos e as datas mostram quais diferem. `F3` exibe uma,
`F5` a copia de volta, e `..` retorna ao diretório.

## Quando nada é encontrado

- O diretório está em um sistema de arquivos sem snapshots (ext4, XFS sem snapshots LVM): não há nada a mostrar.
- Os snapshots pertencem ao root. No openSUSE, `/.snapshots` só pode ser lido pelo root, e o plugin diz isso em vez de
  não encontrar nada. Execute o Navigator como root, ou permita que o seu usuário leia os snapshots, para vê-los.
- Os snapshots ZFS são listados pelo nome sem que se olhe dentro deles, então um snapshot feito antes de o diretório
  existir só é descoberto quando você o abre.
