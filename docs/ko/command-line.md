# Navigator 시작하기

명령은 `nav`입니다.

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT`와 `RIGHT`는 두 패널이 열릴 디렉터리입니다. 하나만 주면 두 패널이 모두 그곳에서 열리고, 하나도 주지
않으면 둘 다 현재 디렉터리에서 열립니다. 어느 쪽이든 `sftp://user@host/dir`, `ftp://host/`,
`smb://host/share`, `s3://s3.amazonaws.com/bucket`처럼 디스크가 아닌 곳의 주소를 줄 수 있습니다.
[디스크가 아닌 곳](drives.md)을 참조하십시오.

명령줄에서 준 옵션은 그 세션에만 적용됩니다. 이 옵션은 [설정](settings.md)보다 우선하며, 설정에 다시 기록되지
않습니다.

## 파일과 위치

| 옵션 | 동작 |
|---|---|
| `-e FILE`, `--edit FILE` | 시작할 때 파일을 [편집기](editor.md)에서 엽니다. 여러 파일을 열려면 여러 번 줍니다. 아직 없는 이름은 저장할 때 만들어집니다 |
| `--config PATH` | 설정을 `~/.config/navigator/navigator.ini`가 아닌 다른 파일에서 읽고 그 파일에 저장합니다 |
| `--database PATH` | 기록과 책갈피를 `~/.local/state/navigator/navigator.db`가 아닌 다른 파일에 보관합니다 |
| `--version` | 버전과 설치된 Navigator 사본이 어느 것인지 출력하고 끝냅니다 |

`navigator.ini` 옆에 있는 파일들, 곧 [사용자 메뉴와 파일 연결](user-menu.md), 키 바인딩, 팔레트는 `--config`를
따라 옮겨 가지 않고 `~/.config/navigator`에 그대로 있습니다.

## 색과 문자

| 옵션 | 동작 |
|---|---|
| `--theme NAME` | 다른 색 구성표를 씁니다 |
| `--list-themes` | 색 구성표의 이름을 출력하고 끝냅니다 |
| `--palette dos` | 터미널 자체의 색 구성표와 상관없이 각 색을 DOS Navigator의 VGA 카드가 보여 주던 대로 보여 줍니다 |
| `--palette terminal` | 16색을 터미널 자체의 색 구성표에 맡깁니다 |
| `--reprogram-palette` | Navigator가 실행되는 동안 터미널의 16색을 DOS의 색으로 설정합니다. 다른 방법으로는 색을 지정할 수 없는 터미널을 위한 것입니다 |
| `--colors DEPTH` | 터미널이 보여 주는 색의 수: `mono`, `8`, `16`, `256`, `truecolor`. `auto`는 `$COLORTERM`과 `$TERM`에 따릅니다 |
| `--glyphs SET` | 터미널의 글꼴이 그리는 문자: `ascii`는 테두리를 `+`와 `-`로 그리고, `unicode`는 상자 문자로 그리며, `nerd`는 Nerd Font용으로 파일 이름마다 옆에 아이콘을 붙입니다. `auto`는 추측합니다 |
| `--marks LOOK` | 확인란과 라디오 단추의 모양: `dos`는 `[X]`와 `(•)`, `brackets`는 `[✓]`와 `(●)`, `boxes`는 괄호가 없습니다 |
| `--charset NAME` | UTF-8이 아닌 터미널의 문자 집합. 예: `koi8-r`, `cp866`, `iso8859-2`. 없으면 로캘의 문자 집합을 씁니다 |
| `--graphics HOW` | 뷰어가 그림을 그리는 방법: `kitty`, `sixel`, 또는 바이트를 보여 주는 `none`. 없으면 터미널에 물어봅니다 |
| `--no-dim-modal` | 대화 상자 뒤에 있는 것을 흐리게 하지 않고 원래 색으로 둡니다. `--dim-modal`은 다시 흐리게 합니다 |

테마에 대해서는 [키와 색](customizing.md#색)에 더 있습니다.

## 언어와 방향

| 옵션 | 동작 |
|---|---|
| `--language CODE` | 캡션과 메시지의 언어. 예: `lv`, `ru`, `ja`, `en`. 없으면 설정의 *언어*를, 그것도 없으면 `$LANG`을 씁니다 |
| `--direction auto` | 히브리어나 아랍어처럼 오른쪽에서 왼쪽으로 쓰는 언어이면 화면을 좌우로 뒤집습니다. 옵션이 없으면 설정의 *글자 방향*을 쓰며, 그 처음 값이 이것입니다 |
| `--direction rtl` | 언어와 상관없이 화면을 뒤집어 오른쪽에서 왼쪽으로 읽히게 합니다 |
| `--direction ltr` | 화면을 절대 뒤집지 않습니다 |
| `--bidi app` | 오른쪽에서 왼쪽으로 쓰는 텍스트를 Navigator가 직접 배치한 뒤에 보냅니다. 옵션이 없으면 터미널을 알아보고 알맞은 방법을 고릅니다 |
| `--bidi words` | 오른쪽에서 왼쪽으로 쓰는 단어를 하나씩 뒤집어 보냅니다. kitty처럼 그것을 다시 돌려놓는 터미널을 위한 것입니다 |

같은 선택지가 설정의 [인터페이스](settings.md#인터페이스) 페이지에도 있습니다.

## 문제가 생겼을 때

| 옵션 | 동작 |
|---|---|
| `--on-error dialog` | 예기치 않은 오류가 나면 그 자세한 내용을 상자에 보여 주며, 계속할 수 있습니다 |
| `--on-error crash` | 예기치 않은 오류가 나면 Navigator를 끝내고 그 자세한 내용을 출력합니다 |

어느 쪽이든 오류는 데이터베이스 옆의 `errors.log`에 덧붙여집니다. 그 위치는 `~/.local/state/navigator`, 또는
`--database`가 가리키는 디렉터리입니다. 설정의 [시스템](settings.md#시스템) 페이지에도 같은 선택지가 있습니다.

## Navigator 안에서

Navigator 자체의 명령줄에서 `nav`를 입력해도 두 번째 사본이 시작되지 않습니다. Navigator가 이미 실행 중이며
`Ctrl+O` 키로 돌아갈 수 있다고 알려 줍니다.
