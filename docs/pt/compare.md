# Comparação

## Comparar diretórios

*Painel > Comparar diretórios* compara pelo nome os arquivos dos dois painéis.

![A caixa Comparar diretórios: o que comparar e o que fazer com os arquivos que diferem](shots/compare-directories.svg)

- *Comparar tamanho*, *Comparar data*, *Comparar atributos* e *Comparar conteúdo* escolhem o que faz dois arquivos de
  mesmo nome contarem como iguais. Só *Comparar conteúdo* lê os arquivos, e demora mais.
- *Selecionar* marca, em cada painel, os arquivos sem correspondente no outro. Copiar os arquivos marcados para o
  outro lado atualiza o outro diretório.
- *Desselecionar* tira a marcação desses arquivos em vez disso.
- *Janela, recursivo* compara os diretórios com tudo o que há dentro deles e abre a janela Sincronizar.

## Sincronizar

A janela Sincronizar lista todos os arquivos que estão só de um lado ou que diferem, com o diretório do painel
esquerdo à esquerda. Cada linha tem uma ação: copiar para a direita, copiar para a esquerda, excluir ou ignorar. A
janela propõe uma, e o menu *Sincronizar* a altera para a linha sob o cursor ou para todas as linhas de uma vez.

![A janela Sincronizar: três arquivos que diferem, cada um com a direção em que seria copiado, e os tamanhos e datas dos dois lados](shots/synchronize.svg)

- *Sincronizar*, `F5`, executa as ações, perguntando primeiro.
- *Comparar arquivos*, `Enter` ou `F3`, mostra lado a lado os dois arquivos da linha.
- *Comparar novamente*, `Ctrl+R`, lê os dois diretórios de novo.
- *Mostrar só à esquerda*, *Mostrar só à direita*, *Mostrar diferentes* e *Mostrar idênticos* escolhem quais linhas
  são listadas.
- *Vista em árvore*, `Ctrl+T`, lista as linhas como uma árvore de diretórios.
- *Opções* define como os arquivos são comparados, e uma [máscara de arquivos](panels.md#máscaras-de-arquivo) para os
  arquivos que são considerados.

### Opções

*Opções* na janela Sincronizar define o que é comparado e como. *OK* compara os dois diretórios de novo.

- *Máscara* escolhe os arquivos que são considerados; vazia, compara tudo. Os padrões são separados por `;`. Um `-`
  antes de um padrão deixa os arquivos dele de fora, e uma `/` depois de um indica diretórios: `*.py;-.git/`.
- *Datas iguais* diz quão próximas duas datas precisam estar: *Exatamente, ao segundo*, *Até 2 segundos (FAT)* ou
  *Até um minuto (FTP)*.
- *Ou exatamente 1 hora a mais* também considera iguais datas com uma hora de diferença, que é o que uma mudança de
  horário de verão faz num disco FAT.
- *Assimétrico: a direita copia a esquerda* propõe excluir o que só o lado direito tem e copiar para a direita todo
  arquivo que difere, seja qual for o mais novo.

## Comparar arquivos

*Arquivo > Comparar arquivos* mostra dois arquivos lado a lado com as diferenças marcadas. Usa os dois arquivos
marcados do painel ativo. Sem nenhum marcado, usa o arquivo sob o cursor e o arquivo de mesmo nome no outro painel,
ou, quando não há nenhum com esse nome, o arquivo sob o cursor do outro painel.

![Duas versões de um arquivo lado a lado, com as linhas alteradas e acrescentadas marcadas](shots/compare-files.svg)
