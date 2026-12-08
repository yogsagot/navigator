<!-- source: a9fdce2f5141 -->
# 프로그래밍 가이드

각 가이드는 설명이 짧고 코드가 깁니다. 처음에는 순서대로 읽으십시오. 각 가이드는 앞의 가이드를 바탕으로 합니다.
이름은 [라이브러리 레퍼런스](../../reference/README.md)로 연결됩니다.

## navkit: 애플리케이션 코어

1. [개요](01-overview.md) -- 세 계층, 저장소, 첫 애플리케이션
2. [이벤트 루프](02-event-loop.md) -- 하나의 asyncio 루프, 배치, 이펙트, 프레임, 태스크와 스레드
3. [위젯](03-widgets.md) -- 지오메트리, 그리기, 포커스, 입력, 위젯 트리와 그 생명 주기
4. [반응형 값](04-reactive.md) -- `reactive`, `computed`, `effect`와 바인딩
5. [이벤트, 명령, 키](05-events-commands-keys.md) -- 이벤트 내보내기, 명령, 키 테이블, 키 막대
6. [스타일시트](06-stylesheets.md) -- `.nss`, 캐스케이드, 파트와 스타일 프로퍼티

## navml: 마크업과 위젯 라이브러리

7. [`.nml` 언어](07-nml-syntax.md) -- 문서 하나를 처음부터 끝까지
8. [컴포넌트](08-components.md) -- 마크업 절반과 Python 절반, `navml build`, 믹스인
9. [대화 상자와 컨트롤](09-dialogs-and-controls.md) -- 대화 상자를 만들고, 실행하고, 그 응답을 읽기
10. [창과 메뉴](10-windows-and-menus.md) -- 데스크톱, 창, 메뉴 막대, 컨텍스트 메뉴
11. [Python에서 위젯 다루기](11-widgets-from-python.md) -- 코드로 만들고, 바꾸고, 바인딩하고, 제거하고, 닫기
12. [데이터베이스](12-database.md) -- 모델, 쿼리와 모델 문서
13. [번역과 오른쪽에서 왼쪽으로 쓰는 텍스트](13-i18n.md) -- `tr`, 카탈로그, bidi에 안전하게 텍스트 그리기

## Navigator: 파일 관리자

14. [Navigator의 내부](14-navigator-app.md) -- 애플리케이션, 패널, 명령, 설정, 파일 작업, 드라이브
15. [플러그인 작성하기](15-plugins.md) -- `plugin.toml`부터 등록된 명령까지, 플러그인 하나
16. [테스트](16-testing.md) -- 애플리케이션을 헤드리스로 실행하고 그 결과를 단언하기
