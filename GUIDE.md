# 사용과 관리 방법

[한국어 안내](README.ko.md) · [English overview](README.md) · [한국어 프롬프트](paper-writing-ko/references/PROMPTS.md) · [English prompts](paper-writing-en/references/PROMPTS.md) · [한영 대조표](paper-writing-en/references/PROMPTS.md#prompt-index) · [출처 전체 표](sources/catalog.csv)

## 필요한 항목만 사용하기

일반 채팅에서는 P0과 필요한 항목 한 개를 복사한다. 중괄호의 예시를 연구 자료로 바꾸고 진단·교정·초안 중 목적을 지정한다. 기본값은 진단이다. 모의 심사는 직접 작성한 원고에만 사용한다.

에이전트에서는 [한국어 스킬](paper-writing-ko/SKILL.md) 또는 [영어 스킬](paper-writing-en/SKILL.md)과 각 폴더의 `references/`를 함께 둔다. 예를 들어 “paper-writing-ko/SKILL.md를 읽고 A10으로 다음 표를 검토해 줘”라고 요청할 수 있다. 에이전트별 자동 인식 경로는 해당 도구의 안내에서 확인한다.

Python 3.9 이상이면 프로젝트 최상위 폴더에서 다음 명령으로 프롬프트를 출력할 수 있다. 아래 명령은 로컬 파일만 읽는다.

```bash
python3 tools/manage.py list --lang en
python3 tools/manage.py prompt D15 --lang ko
python3 tools/manage.py prompt D15 --lang en
python3 tools/manage.py prompt D4 --block 2
python3 tools/manage.py prompt C8 --without-p0
```

`list`와 `prompt`의 `--lang` 기본값은 `ko`다. `en`을 지정하면 P0부터 설명 언어가 영어로 바뀐다. `prompt`는 공통 규칙과 선택한 항목의 첫 코드 블록을 출력한다. D4, D5, D6, D7, E4처럼 여러 블록이 있는 절은 설명에 따라 순서대로 사용한다.

## 출처와 반응 수

- [전체 출처](sources/catalog.csv)에서 플랫폼별로 필터링할 수 있다. 기본 출처와 학회 지침·개별 파일·제외 기록을 구분한다. ‘본문 직접 연결 ID’는 해당 출처 키나 원문 링크가 근거에 직접 등장하는 프롬프트 번호다. 같은 공식 지침이 프롬프트와 학회 표에 함께 나와도 URL 하나로 관리한다.
- [GitHub 원본 표](sources/github.csv)는 저장소별 Star와 확인일을 관리한다. `original_stars`는 초판의 표기다. API 값에는 정수, 웹 값에는 표시된 반올림 단위를 사용한다. 정렬용 숫자는 표시값을 숫자로 바꾼 것이다.
- Reddit은 글과 댓글을 구분한다. 점수는 확인한 시점의 공개 표시값이다. X의 조회 수, 좋아요, 재게시와 GitHub Star는 서로 합산하지 않는다. 읽을 수 없는 지표는 비워 두며 0은 실제로 확인한 값이다.
- 숫자가 작아도 입력과 출력이 구체적이고, 기존 항목에서 놓치던 오류를 찾는 근거가 있으면 포함한다. 저장소의 Star는 전체 프로젝트에 대한 반응이다.

## 자료를 보탤 때

1. 원문, 작성자, 파일 위치, 날짜와 재사용 조건을 확인한다. 원저자와 포크·번역·재게시의 관계를 확인해 중복 집계를 피한다. 가능하면 검토한 버전의 고정 링크를 쓴다.
2. 기존 항목을 먼저 검색한다. 중복이면 근거를 보강하고, 새로운 작업이면 묶음 끝에 다음 번호를 붙인다. P0, A1 등 기존 번호를 보존한다. 두 언어의 `references/PROMPTS.md`에 같은 ID와 순서로 직접 작성한다. 제목, 용도, 입력 칸, 모든 복사 블록과 단계, 근거 키와 직접 링크, 예시, 수치·단위, 출력 조건을 대조한다. 같은 항목과 출처는 한 번만 집계한다.
3. GitHub 자료는 `sources/github.csv`에 등록한다. `id`는 고유 약칭, `repo`는 `owner/repository`, `use`는 활용 ID와 이유다. 새 행에는 초판 열을 비운다. 라이선스를 판별하지 못하면 미확인으로 둔다. `<!-- github:start -->`와 `<!-- github:end -->` 사이의 표와 링크는 아래 명령이 만든다.
4. Reddit과 X는 한국어판의 공용 출처 표에 원문 링크, 작성자, 지표와 **행별 확인일**을 기록한다. 문서 하단에 `[R8]: https://...` 형태로 URL을 정의한다. X 좋아요나 재게시 수를 추가하면 내보내기 도구에도 같은 열을 반영한다.
5. [한국어 예시](examples/CHECKS.md)와 [영어 예시](examples/CHECKS.en.md)를 참고해 두 언어로 각각 오답을 잡는지와 정상 사례를 잘못 지적하는지 확인한다. 실행하지 않은 예시는 구분한다. 사용자 원고나 심사 의견을 사례로 올리지 않는다.
6. 두 판의 목차, 사용법, SKILL.md 색인, README의 개수와 변경 기록을 함께 갱신한다. 한쪽만 바뀌었거나 검증에 실패하면 게시 전에 고치고 두 판을 같은 커밋에 담는다. 새 스킬이나 외부 코드는 실행하지 않고 원문을 자료로만 검토한다.

## 표를 다시 만들고 검사하기

```bash
python3 tools/manage.py build
python3 tools/export_catalog.py
python3 tools/manage.py check
git diff --stat
```

`build`는 GitHub 등록표를 한국어판에 반영하고 영어판의 한영 대조표와 출처 링크 정의를 다시 만든다. 영어판의 `index`와 `references` 주석 사이는 직접 편집하지 않는다. `export_catalog.py`는 필터링 가능한 UTF-8 CSV를 `sources/catalog.csv`에 만든다. 생성된 CSV는 직접 편집하지 않는다. `check`는 두 판의 ID와 순서, 블록 수, 중괄호 수, 출처 키와 URL, 내부 링크와 GitHub 표의 일치를 검사한다. 바뀐 본문은 `--lang ko`와 `--lang en`으로 각각 출력해 내용과 조건이 일치하는지 읽고, 외부 링크의 유효성은 별도로 확인한다.

## GitHub Star를 직접 갱신하기

선택 사항이다. [GitHub CLI](https://cli.github.com/)로 로그인한 환경에서 다음 명령을 사용한다. 첫 명령은 두 건을 미리 보고, 두 번째 명령은 전체 저장소의 확인된 값을 저장한다.

```bash
python3 tools/manage.py stars JLGuo Reviewability
python3 tools/manage.py stars --write
python3 tools/export_catalog.py
python3 tools/manage.py check
```

조회에 실패한 행은 이전 수치와 확인일을 유지한다. 일부 실패 시 종료 코드가 1이므로 적용된 행을 확인한다. 정기 점검에서는 실제 변경을 반영하고 날짜만 바뀐 커밋은 만들지 않는다.

## 참고 문서

[저장소 API](https://docs.github.com/en/rest/repos/repos) · [API 요청 제한](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api) · [gh api](https://cli.github.com/manual/gh_api) · [Agent Skills 규격](https://agentskills.io/specification)
