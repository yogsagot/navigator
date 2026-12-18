# Control de versións

O complemento de control de versións marca os ficheiros nos paneis para as copias de traballo de Mercurial, Subversion
e Jujutsu, igual que o complemento git os marca para git. Nun directorio dunha copia de traballo, cada entrada cambiada
leva unha letra despois do seu nome, coas cores das entradas *VCS* de `Opcións > Cores`:

| Letra | Significado |
|---|---|
| `M` | Modificado |
| `A` | Engadido |
| `D` | Eliminado, ou ausente do disco |
| `R` | Renomeado, ou substituído |
| `U` | En conflito |
| `?` | Sen seguimento (Mercurial e Subversion; Jujutsu segue todos os ficheiros) |
| `!` | Ignorado, cando así se pide na configuración |

Un directorio toma a letra máis forte do que cambiou debaixo del, así que pode seguir un cambio desde arriba cara abaixo.

As letras lense executando `hg status`, `svn status` ou `jj diff --summary` en segundo plano cando o panel le o seu
directorio: o panel non as espera, e aparecen un momento despois. Vólvense ler sempre que se le o panel (`Ctrl+R`,
despois dunha copia, ao gardar un ficheiro). Non se escribe nada na copia de traballo nin se lle pide nada a ningún
servidor: o estado de Subversion é só o da copia de traballo. Jujutsu rexistra primeiro os cambios da copia de traballo,
como fai toda orde `jj`.

A orde de cada tipo ten que estar instalada (`hg`, `svn`, `jj`); sen ela, as copias de traballo dese tipo simplemente
non mostran letras.

## Jujutsu e git xuntos

Un repositorio de Jujutsu creado con `jj git init --colocate` tamén é un repositorio git, e nel aparecen as letras do
complemento git. O complemento deixa un repositorio así a git, agás se *colocated_jj* está activado: entón tamén se
mostra a letra de Jujutsu, á esquerda da de git.

## Configuración

En `navigator.ini`, baixo `[plugin_vcs]`:

| Opción | Que fai |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Cada tipo activado ou desactivado (todos activados ao principio) |
| `colocated_jj` | As letras de Jujutsu nun repositorio que tamén é de git (desactivado ao principio) |
| `show_ignored` | Marca os ficheiros ignorados con `!` (desactivado ao principio: é máis lento en copias de traballo grandes) |
