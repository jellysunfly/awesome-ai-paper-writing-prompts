# AI 논문 작성 프롬프트 · 한국어

**[한국어 프롬프트](paper-writing-ko/references/PROMPTS.md)** · **[English prompts](paper-writing-en/references/PROMPTS.md)** · [한영 번호 대조표](paper-writing-en/references/PROMPTS.md#prompt-index) · [English overview](README.md) · [출처 전체 표](sources/catalog.csv) · [검증 사례](examples/CHECKS.md)

CVPR · ICCV · AAAI · NeurIPS · ICLR · ICML 원고를 준비할 때 근거를 대조하고 문장을 다듬는 도구 모음입니다. **63개 항목 모두 한국어와 영어로 제공**하며 같은 번호로 같은 작업을 찾을 수 있습니다. 설명은 선택한 언어로 받고, 요청하고 허용된 경우에만 영어 원고 문장을 제안합니다.

**[Claude Code·Codex CLI 스킬 설치와 사용](#스킬-설치와-사용)** · [프롬프트 직접 복사](#프롬프트-직접-복사) · [학회별 AI 규정](paper-writing-ko/references/PROMPTS.md#학회별-ai-사용-규정) · [출처별 반응 수](paper-writing-ko/references/PROMPTS.md#출처) · [활용·업데이트 방법](GUIDE.md)

## 지금 필요한 작업 고르기

| 지금 가진 자료 | 추천 순서 | 결과 |
|---|---|---|
| 논문 PDF 몇 편 | [A4 정독](paper-writing-ko/references/PROMPTS.md#a4-논문-정독) → [A9 선행 연구 판정](paper-writing-ko/references/PROMPTS.md#a9-선행-연구가-실제로-한-일-판별) → [B4 관련 연구](paper-writing-ko/references/PROMPTS.md#b4-관련-연구) | 기존 연구가 실제로 다룬 범위 |
| 실험 로그와 결과표 | [A10 비교 조건](paper-writing-ko/references/PROMPTS.md#a10-비교-실험과-체크포인트-선택-근거) → [D12 강건성](paper-writing-ko/references/PROMPTS.md#d12-열화-조건의-절대-성능과-하락폭) → [A7 주장](paper-writing-ko/references/PROMPTS.md#a7-결과에서-쓸-주장-정하기) | 직접 비교할 행, 본문에서 쓸 수 있는 주장 |
| 그림과 초록 | [B15 그림 먼저 읽기](paper-writing-ko/references/PROMPTS.md#b15-그림만-읽은-독자의-결론-확인) → [D13 과장 점검](paper-writing-ko/references/PROMPTS.md#d13-초록과-결론에서-넓어진-주장-찾기) | 빠진 정보와 과장된 표현 |
| 한국어·영어 초안 | [C1 번역](paper-writing-ko/references/PROMPTS.md#c1-한국어-초안을-영어로) → [C8 교정 분류](paper-writing-ko/references/PROMPTS.md#c8-문법-오류와-학회-규정-구분) | 최소 변경안과 저자에게 확인할 부분 |
| 결과를 다시 계산한 로그 | [D15 수치 추적표](paper-writing-ko/references/PROMPTS.md#d15-논문-수치를-다시-계산하는-추적표) | 분모 차이와 다시 확인할 문장·표 |
| 제출 직전 PDF | [D3 수치](paper-writing-ko/references/PROMPTS.md#d3-수치와-주장-감사) → [D4 인용](paper-writing-ko/references/PROMPTS.md#d4-인용-감사) → [D8 요건](paper-writing-ko/references/PROMPTS.md#d8-제출-요건) → [D9 명세](paper-writing-ko/references/PROMPTS.md#d9-ai-사용-명세) → [D14 재검사](paper-writing-ko/references/PROMPTS.md#d14-제출-파일을-고친-뒤-재검사) | 제출을 막는 문제와 미검사 범위 |
| 내 논문에 대한 의견 | [E1 분해](paper-writing-ko/references/PROMPTS.md#e1-리뷰-분석) → [E9 근거 선별](paper-writing-ko/references/PROMPTS.md#e9-답변에-넣을-수-있는-근거-선별) → [E2 답변](paper-writing-ko/references/PROMPTS.md#e2-rebuttal-쓰기) | 규정에 맞춘 쟁점별 대응 |

## 스킬 설치와 사용

언어별로 스킬 하나를 설치하면 63개 항목을 모두 사용할 수 있습니다. 아래 예시는 한국어로 설명을 받는 [paper-writing-ko](paper-writing-ko/SKILL.md)를 기준으로 합니다. 영어로 설명을 받으려면 설치 명령과 호출 예시에서 `paper-writing-ko`를 [paper-writing-en](paper-writing-en/SKILL.md)으로 바꾸세요. 두 언어를 함께 설치해도 됩니다. 각 폴더 안에 `SKILL.md`와 `references/PROMPTS.md`가 모두 있어야 합니다.

### 설치 위치 선택

여러 논문에서 쓰려면 개인용 경로를, 특정 논문에서만 쓰려면 프로젝트용 경로를 선택하세요. 중복을 피하려면 도구별로 같은 언어의 스킬을 한 위치에만 설치하세요.

| 로컬 도구 | 개인용 | 논문 프로젝트 최상위 폴더 기준 | 대화창에서 호출 |
|---|---|---|---|
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `.claude/skills/` | `/paper-writing-ko` |
| [Codex CLI](https://learn.chatgpt.com/docs/build-skills) | `~/.agents/skills/` | `.agents/skills/` | `$paper-writing-ko` |

**macOS, Linux, WSL에서 개인용으로 설치하기**

Git과 사용할 도구가 설치된 환경에서 터미널에 다음 명령을 한 번 입력합니다. 이미 저장소를 복제했다면 이 단계는 건너뛰고 아래 명령에 기존 저장소의 절대 경로를 사용하세요.

```bash
git clone https://github.com/jellysunfly/awesome-ai-paper-writing-prompts.git "$HOME/awesome-ai-paper-writing-prompts"
```

**Claude Code**를 사용하면 다음 위치에 스킬 폴더를 연결합니다.

```bash
mkdir -p "$HOME/.claude/skills"
ln -s "$HOME/awesome-ai-paper-writing-prompts/paper-writing-ko" "$HOME/.claude/skills/"
```

**Codex CLI**를 사용하면 다음 위치에 연결합니다.

```bash
mkdir -p "$HOME/.agents/skills"
ln -s "$HOME/awesome-ai-paper-writing-prompts/paper-writing-ko" "$HOME/.agents/skills/"
```

**Windows 또는 특정 프로젝트에 폴더를 복사해 설치하기**

저장소를 복제하거나 GitHub에서 ZIP을 받아 압축을 풉니다. 표에서 선택한 경로를 만들고 그 바로 아래에 `paper-writing-ko` 폴더 전체를 복사하세요. Windows 탐색기에서 개인용 경로는 `%USERPROFILE%\.claude\skills\` 또는 `%USERPROFILE%\.agents\skills\`입니다. 예를 들어 Codex 프로젝트용으로 설치하면 논문 저장소 안의 `.agents/skills/paper-writing-ko/SKILL.md`에 파일이 있어야 합니다. WSL에서 도구를 실행한다면 위의 Linux 경로를 사용하세요.

### 스킬 호출 예시

터미널에서 논문 폴더로 이동해 `claude` 또는 `codex`를 실행합니다. 도구 안에서 `/skills`를 입력해 `paper-writing-ko`가 보이는지 확인하세요. **아래 예시는 도구의 대화창에 입력합니다.** `/` 또는 `$`로 스킬을 선택하고 그 뒤에 작업 번호를 붙이면 공통 규칙 P0도 함께 읽습니다.

**Claude Code**에서 원고 파일 없이 시험할 수 있습니다.

```text
/paper-writing-ko D12 평가 조건은 같다. 원본·열화 정확도(%)가 각각 A=(90,70), B=(95,72)다. B가 열화 정확도를 높이면서 하락폭도 줄였다는 주장이 맞는지 진단해 줘.
```

**Codex CLI**에서 같은 사례를 시험할 수 있습니다.

```text
$paper-writing-ko D12 평가 조건은 같다. 원본·열화 정확도(%)가 각각 A=(90,70), B=(95,72)다. B가 열화 정확도를 높이면서 하락폭도 줄였다는 주장이 맞는지 진단해 줘.
```

열화 정확도는 **2%p 상승**했지만 하락폭은 **20%p에서 23%p로 확대**됐습니다. 두 번째 주장의 오류를 짚는지 확인하세요.

**내 원고에 적용할 때**는 학회와 기관의 기밀·AI 사용 규정을 확인한 뒤, 도구가 읽어도 되는 파일의 경로로 바꿔 입력하세요.

```text
/paper-writing-ko C8 main.tex의 초록을 검토해 줘. 문법 오류와 의미가 모호한 주장을 구분하고 LaTeX을 보존해 줘. 수정안만 보여 주고 파일은 변경하지 마.
```

```text
$paper-writing-ko D15 main.tex의 표 2 수치를 results.csv에서 추적해 줘. 분모가 다른 행과 근거를 확인할 수 없는 주장을 표시하고 파일은 변경하지 마.
```

### 업데이트와 문제 해결

저장소의 4일 주기 점검은 개인 컴퓨터에 설치한 스킬을 자동으로 갱신하지 않습니다. 위 명령으로 폴더를 연결했다면 복제한 저장소를 그대로 두고 터미널에서 다음 명령으로 최신판을 받으세요.

```bash
git -C "$HOME/awesome-ai-paper-writing-prompts" pull --ff-only
```

폴더를 복사해 설치했다면 직접 수정한 내용을 백업하고 최신 스킬 폴더를 다시 복사하세요. 스킬이 보이지 않으면 `skills/` 바로 아래에 언어별 폴더가 있고 그 안에 두 파일이 모두 있는지 확인하세요. Claude Code에서는 `/reload-skills`를 입력하고, Codex에서는 도구를 다시 시작한 뒤 `/skills`로 확인하세요.

## 프롬프트 직접 복사

일반 채팅에서는 [P0 공통 규칙](paper-writing-ko/references/PROMPTS.md#p0-공통-규칙)과 위 항목 하나를 함께 붙여 넣고 `{ }`를 채웁니다. 먼저 자신의 원고와 자료에 적용되는 기밀·AI 사용 정책을 확인합니다.

Python 3.9 이상이면 복제한 프롬프트 저장소의 최상위 폴더에서 별도 패키지 설치 없이 복사용 텍스트를 출력할 수 있습니다.

```bash
python3 tools/manage.py list --lang ko
python3 tools/manage.py prompt D12 --lang ko
python3 tools/manage.py prompt D12 --lang en
python3 tools/export_catalog.py
```

`--lang`을 생략하면 기존처럼 한국어로 출력합니다. 마지막 명령은 출처와 반응 수를 필터링할 수 있는 CSV를 `sources/catalog.csv`에 만듭니다.

D4처럼 두 단계로 구성된 항목은 `python3 tools/manage.py prompt D4 --lang ko --block 2`로 두 번째 블록을 출력하고 해당 항목의 안내에 따라 사용하세요. [다른 시험 사례](examples/CHECKS.md)도 제공합니다.

## 자료와 출처

4일마다 새 자료와 기존 출처를 점검하고, 확인된 변경은 한국어판과 영어판에 함께 반영합니다.

2026-12-23 개정판은 프롬프트 63개와 [GitHub 등록표](sources/github.csv) 83곳, [Reddit](paper-writing-ko/references/PROMPTS.md#reddit-게시글과-댓글) 7건, [X](paper-writing-ko/references/PROMPTS.md#x-글) 14건을 포함합니다. 출처에는 실제 프롬프트와 저자 팁, 도구, 실패 사례가 함께 들어 있습니다.

- 각 항목의 근거와 사용법을 함께 읽습니다. 별점과 글·댓글 점수는 플랫폼별로 구분합니다.
- 외부 프롬프트의 전문과 실행 코드는 배포하지 않습니다. 원문의 재사용 조건은 각 출처에서 확인합니다.
- [변경 기록](paper-writing-ko/references/PROMPTS.md#변경-기록)과 [업데이트 절차](GUIDE.md)를 따라 새 출처와 사례를 보탭니다. 원고, 리뷰 원문, 토큰과 비공개 실험 자료는 이 저장소에 넣지 않습니다.
