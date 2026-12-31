# AI 논문 작성 프롬프트 · 한국어

**[한국어 프롬프트](paper-writing-ko/references/PROMPTS.md)** · **[English prompts](paper-writing-en/references/PROMPTS.md)** · [한영 번호 대조표](paper-writing-en/references/PROMPTS.md#prompt-index) · [English overview](README.md) · [출처 전체 표](sources/catalog.csv) · [검증 사례](examples/CHECKS.md)

CVPR · ICCV · AAAI · NeurIPS · ICLR · ICML 원고를 준비할 때 근거를 대조하고 문장을 다듬는 도구 모음입니다. **63개 항목 모두 한국어와 영어로 제공**하며 같은 번호로 같은 작업을 찾을 수 있습니다. 설명은 선택한 언어로 받고, 요청하고 허용된 경우에만 영어 원고 문장을 제안합니다.

**[Claude Code·Codex CLI 스킬 설치와 사용](#스킬-설치와-사용)** · [프롬프트 직접 복사](#프롬프트-직접-복사) · [학회별 AI 규정](paper-writing-ko/references/PROMPTS.md#학회별-ai-사용-규정) · [출처별 반응 수](paper-writing-ko/references/PROMPTS.md#출처) · [활용·업데이트 방법](GUIDE.md)

**[작업별 추천 모델](#chatgpt-작업별-추천-모델)** · [근거 논문과 결과](#연구에서-측정한-결과)

## 지금 필요한 작업 고르기

| 지금 가진 자료 | 추천 순서 | 결과 |
|---|---|---|
| 논문 PDF 몇 편 | [A4 정독](paper-writing-ko/references/PROMPTS.md#a4-논문-정독) → [A9 선행 연구 판정](paper-writing-ko/references/PROMPTS.md#a9-선행-연구가-실제로-한-일-판별) → [B4 관련 연구](paper-writing-ko/references/PROMPTS.md#b4-관련-연구) | 기존 연구가 실제로 다룬 범위 |
| 실험 로그와 결과표 | [A10 비교 조건](paper-writing-ko/references/PROMPTS.md#a10-비교-실험과-체크포인트-선택-근거) → [D12 강건성](paper-writing-ko/references/PROMPTS.md#d12-열화-조건의-절대-성능과-하락폭) → [A7 주장](paper-writing-ko/references/PROMPTS.md#a7-결과에서-쓸-주장-정하기) | 직접 비교할 행, 본문에서 쓸 수 있는 주장 |
| 그림과 초록 | [B15 그림 먼저 읽기](paper-writing-ko/references/PROMPTS.md#b15-그림만-읽은-독자의-결론-확인) → [D13 과장 점검](paper-writing-ko/references/PROMPTS.md#d13-초록과-결론에서-넓어진-주장-찾기) | 빠진 정보와 과장된 표현 |
| 한국어·영어 초안 | [C1 번역](paper-writing-ko/references/PROMPTS.md#c1-한국어-초안을-영어로) → [C8 교정 분류](paper-writing-ko/references/PROMPTS.md#c8-문법-오류와-학회-규정-구분) | 최소 변경안과 저자에게 확인할 부분 |
| 짝지은 측정값 | [B6 실험 분석](paper-writing-ko/references/PROMPTS.md#b6-실험-분석) | 한 쌍을 빼면 평균 차이의 방향이 바뀌는지 확인 |
| 결과를 다시 계산한 로그 | [D15 수치 추적표](paper-writing-ko/references/PROMPTS.md#d15-논문-수치를-다시-계산하는-추적표) | 분모 차이와 수치가 생략된 우위 주장까지 점검 |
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

## ChatGPT 작업별 추천 모델

**실무 추천 · 2026-12-31**

원고 전체를 다룰 때는 **GPT-6.3 Astra의 High**, 문장을 다듬을 때는 **GPT-6.2 Sol의 Medium**으로 시작해 보세요. 여러 자료를 대조할 때는 Astra를, 범위가 좁고 빠른 교정이 필요할 때는 Sol을 권합니다. [아래 연구](#연구에서-측정한-결과)는 이 설정을 직접 비교하거나 이 저장소의 프롬프트를 시험하지 않았습니다.

| 작업 | 추천 모델 | 추론 수준 | 프롬프트 |
|---|---|---|---|
| 아이디어와 신규성 검토 | GPT-6.3 Astra | Extra High | [A5](paper-writing-ko/references/PROMPTS.md#a5-아이디어-심사) · [A6](paper-writing-ko/references/PROMPTS.md#a6-새로움-확인) |
| 실험 설계와 비교 조건 점검 | GPT-6.3 Astra | Extra High | [A3](paper-writing-ko/references/PROMPTS.md#a3-실험-계획-점검) · [A10](paper-writing-ko/references/PROMPTS.md#a10-비교-실험과-체크포인트-선택-근거) |
| 주장 정리와 논문 구성 | GPT-6.3 Astra | High | [A1](paper-writing-ko/references/PROMPTS.md#a1-이야기-뼈대와-주장-표) · [A8](paper-writing-ko/references/PROMPTS.md#a8-개요와-쪽수-배분) |
| 초록과 서론 작성 | GPT-6.3 Astra | High | [B2](paper-writing-ko/references/PROMPTS.md#b2-초록) · [B3](paper-writing-ko/references/PROMPTS.md#b3-서론) |
| 관련 연구 작성 | GPT-6.3 Astra | High | [B4](paper-writing-ko/references/PROMPTS.md#b4-관련-연구) |
| 방법론 작성과 수식·증명 검토 | GPT-6.3 Astra | Extra High | [B5](paper-writing-ko/references/PROMPTS.md#b5-방법) · [D11](paper-writing-ko/references/PROMPTS.md#d11-증명-검사) |
| 한국어 초안의 영어 번역 | GPT-6.2 Sol | Medium | [C1](paper-writing-ko/references/PROMPTS.md#c1-한국어-초안을-영어로) |
| 영문 교정과 모호한 표현 확인 | GPT-6.2 Sol | Medium | [C2](paper-writing-ko/references/PROMPTS.md#c2-영어-다듬기) · [C8](paper-writing-ko/references/PROMPTS.md#c8-문법-오류와-학회-규정-구분) |
| 실험 결과와 강건성 분석 | GPT-6.3 Astra | Extra High | [B6](paper-writing-ko/references/PROMPTS.md#b6-실험-분석) · [D12](paper-writing-ko/references/PROMPTS.md#d12-열화-조건의-절대-성능과-하락폭) |
| 내 원고의 모의 심사와 수정본 대조(D5 두 번째 블록) | GPT-6.3 Astra | 가능한 최고 단계 (지원 시 Pro) | [D5](paper-writing-ko/references/PROMPTS.md#d5-모의-심사) · [D6](paper-writing-ko/references/PROMPTS.md#d6-가장-센-거절-논거) |
| 수치·인용·동시기 연구(D4 두 번째 블록)·주장 검증 | GPT-6.3 Astra | Extra High | [D3](paper-writing-ko/references/PROMPTS.md#d3-수치와-주장-감사) · [D4](paper-writing-ko/references/PROMPTS.md#d4-인용-감사) · [D13](paper-writing-ko/references/PROMPTS.md#d13-초록과-결론에서-넓어진-주장-찾기) · [D15](paper-writing-ko/references/PROMPTS.md#d15-논문-수치를-다시-계산하는-추적표) |
| 반박 근거 선별과 답변 작성 | GPT-6.3 Astra | Extra High | [E1](paper-writing-ko/references/PROMPTS.md#e1-리뷰-분석) · [E9](paper-writing-ko/references/PROMPTS.md#e9-답변에-넣을-수-있는-근거-선별) · [E2](paper-writing-ko/references/PROMPTS.md#e2-rebuttal-쓰기) |

### 모델과 추론 단계 선택

[OpenAI 모델 선택 안내](https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt)와 [릴리스 노트](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)에 따르면 요금제와 워크스페이스에 따라 선택지가 다릅니다. 기본 슬라이더를 움직이면 모델도 바뀔 수 있으니 모델을 이름으로 선택한 뒤 추론 단계를 확인하세요. Chat과 Work 탭이 분리된 화면에서는 Work에서 GPT-6.3 Astra를 찾을 수 있습니다. ChatGPT Pro 통합 화면에서 기본 슬라이더의 **Pro**는 GPT-6.3 Astra의 최고 추론 단계입니다. 별도 Chat 탭의 **6 Pro**는 GPT-6 Pro 모델입니다. 추천 단계가 없으면 선택한 모델에서 가장 가까운 단계를 사용하세요.

**공식 제품 정보 · 2026-12-31 확인.** OpenAI는 12월 11일 대상 Plus·Pro·Business·Enterprise·Edu 계정에 GPT-6.3 Astra 제공을 발표했습니다. 현재 대화의 선택값은 입력창에서 확인하세요. 탭이 분리된 Plus의 Work 기본 화면에는 Astra의 Light와 Medium만 보일 수 있습니다. 모델 이름을 선택해 High나 Extra High가 있는지 확인하세요. 조직의 역할에 따라 선택지가 제한될 수 있습니다. Free와 Go에서는 메시지별로 더 오래 생각하도록 요청할 수 있습니다. ChatGPT Pro의 최고 단계 Pro를 Codex에서는 Ultra로 표시합니다. [API 릴리스 노트](https://help.openai.com/en/articles/9624314-model-release-notes)는 별도 환경을 다룹니다. 실제 사용한 화면·모델·추론 단계·날짜를 기록하세요.

12월 23일 [종료 안내](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)는 적용 대상 유료 계정의 Chat에서 GPT-5.6 Sol, Work에서 GPT-5.6 Sol과 Terra를 다룹니다. 예외가 있으므로 이전 대화를 열 때 선택 모델을 다시 확인하세요. 이 변경은 API에 적용되지 않았습니다.

### 모델별 사용 시 주의사항

- **GPT-6.3 Astra** — 결과표와 실험 조건, 원문 발췌를 함께 주고 지적마다 근거가 되는 표의 행이나 수식 번호를 요청하세요. 재실험 뒤에는 D15로 “항상 앞선다”와 같은 표현을 조건별로 대조하세요. 모의 심사는 새 대화에서 진행하고, 원고를 고치기 전에 문제점만 먼저 받으세요. 점수 변화를 보기 전에 원본과 수정본의 근거를 먼저 확인하세요. 인용은 원논문과 대조하고 모의 점수를 채택 확률로 해석하지 마세요.
- **GPT-6.2 Sol** — 번역과 교정에는 용어집을 주고 원래 주장의 강도를 유지하도록 요청하세요. 교정과 모의 심사를 분리하세요. 빠진 제한 조건과 원문에 없던 실험도 표시하세요. 수치, 단위, 부정 표현, LaTeX과 인용 키를 원문과 대조하세요. 상대 변화율 2%와 절대 차이 2%p처럼 단위가 모호하면 저자에게 먼저 묻도록 하세요.

원고 작성이나 번역 전에 [해당 연도와 트랙의 학회 규정](paper-writing-ko/references/PROMPTS.md#학회별-ai-사용-규정)을 확인하고, 공유 권한이 있는 자료만 사용하세요.

## 연구에서 측정한 결과

**연구 결과 · 2026-12-31 확인**

아래 수치는 각 연구가 시험한 모델 버전과 조건에 한정됩니다. 같은 AI 학회 원고에서 GPT-6.3 Astra와 GPT-6.2 Sol을 위의 추천 추론 단계로 직접 비교한 독립 연구는 찾지 못했습니다.

| 근거 논문과 실험 조건 | 연구에서 보고한 결과 | 해석 범위 |
|---|---|---|
| **논문 작성** · Miyai 외, [PaperRecon](https://arxiv.org/html/2604.01128v2), ICLR 2027, v2, 표 4. 제공된 자료로 Codex가 논문 72편을 재구성했습니다. | GPT-5.6-terra에 더 자세한 연구 개요를 주자 내용 반영 점수는 5점 만점에 **3.54점에서 3.71점**으로 올랐고, 원문과 모순되는 주장은 편당 **1.9개에서 1.5개**로 줄었습니다. | 같은 모델에 주는 개요를 바꾼 실험이며 재구성한 원고를 자동 평가했습니다. |
| **연쇄 수정** · Garvin Kruthof, [EditPropBench](https://arxiv.org/html/2605.02083v2), 사전공개 v2, §5.1과 부록 D. 합성 원고 89편 중 암묵적 표현과 자유 서술에 해당하는 어려운 사례 461건을 평가했습니다. | 논문에서 `opus`로 표기한 시스템이 변경에 따라 수정해야 할 대목을 정확히 고친 비율(ERA)은 직접 수정할 때 **0.705**, 계획 후 수정할 때 **0.555**였습니다. | 부록 G의 직접 수정 모델은 `claude-opus-4-7`이지만 AI 사용 명세에는 Opus 4.6이 기재돼 버전은 미확정입니다. 채점에 LLM을 썼고 삭제 사례 17건은 점수를 받지 못했습니다. D15는 평가하지 않았습니다. |
| **문장 교정** · Junchi Liao, [Defensive Writing in GPT Models](https://arxiv.org/html/2610.11355v2), 사전공개 v2, 표 2(원문 최종 확인 2026-12-27, 최신 판본 미확인). 컴퓨터과학 논문 20편에서 77개 문단을 추출했습니다. | 첫 수정에서 GPT-6-astra가 원문 주장을 명시적으로 철회한 비율은 교정만 할 때 **0.2%**, 자체 심사 후 수정할 때 **25.3%**였습니다. GPT-5.6-sol은 각각 **0.2%**, **18.3%**였습니다. | LLM이 원래 주장의 변화를 분류했습니다. 이 비율은 주장 철회 빈도를 나타내며 사실 오류율과는 구별됩니다. |
| **오류 검출** · Zubeldia 외, [Auditing AI peer reviewers](https://arxiv.org/html/2611.17052v1), NeurIPS 2026, v1, 표 2. 머신러닝 사전공개 논문 15편에 오류 180개를 삽입했습니다. | GPT-5.5의 검출률은 한 문장 지시에서 **63.9%**, 상세 지시에서 **81.1%**였습니다. 상세 지시에서 인용 오류는 **57.8%**, 수치 오류와 수학 오류는 각각 **91.1%**를 검출했습니다. | 의도적으로 넣은 오류를 얼마나 찾았는지 측정했습니다. 모델이 지적한 문제 중 실제 오류의 비율은 이 수치로 알 수 없습니다. |
| **수정 후 모의 심사** · Jie Ying, [AIRBench](https://arxiv.org/html/2612.41229v1), v1, §3·4, 표 1. 저자는 AAAI 2027 채택으로 표기했습니다. DeepSeek-V4-Flash-Preview-0423으로 ICLR 2022 논문 117편의 보관본을 고쳐 DeepSeek-V4-Pro, GLM-5.2, Kimi-K2.6, MiniMax-M3, Qwen3.5-397B가 판본별로 따로 평가했습니다. | 원본 대비 승률은 중립적 교정본 **53.4%**, 과학적 내용까지 바꾸도록 허용한 실험용 재작성본 **55.9%**였습니다. 비교별 585쌍에서 동점은 0.5승으로 계산했습니다. 두 승률 차이는 p=0.088입니다. | 선별된 본문 TeX를 쓰고 내용 변화를 자동 판정했습니다. ChatGPT 심사 모델은 없었습니다. 점수로 사실의 정확성이나 채택 여부를 판단할 수 없습니다. |
| **모의 심사 점수** · Yang 외, [Can We Believe AI Peer Review?](https://arxiv.org/abs/2610.19339), 사전공개 논문(원문 최종 확인 2026-12-26, 최신 판본 미확인), §4.1, 표 1. ICLR 2025·2026 공개 투고작 200편을 모델별로 편당 10회 채점했습니다. | 인간 심사 점수와의 Spearman 순위상관계수는 GPT-6-Sol **0.409**, GPT-5.6-Sol **0.378**, GPT-6-Luna **0.346**이었습니다. 실제 채택 여부에 대한 AUROC는 같은 순서로 0.7138, 0.7134, 0.6484였습니다. | 두 지표는 여러 논문을 대상으로 측정한 값입니다. 개별 논문의 채택 확률은 알 수 없습니다. |

4일마다 모델 제공 여부, 작업별 추천, 주의사항과 근거 논문을 함께 점검합니다. 실질적인 변경이 있을 때 두 언어판에 함께 반영합니다.

## 자료와 출처

4일마다 새 자료와 기존 출처를 점검하고, 확인된 변경은 한국어판과 영어판에 함께 반영합니다.

2026-12-31 개정판은 프롬프트 63개와 [GitHub 등록표](sources/github.csv) 84곳, [Reddit](paper-writing-ko/references/PROMPTS.md#reddit-게시글과-댓글) 7건, [X](paper-writing-ko/references/PROMPTS.md#x-글) 14건을 포함합니다. 출처에는 실제 프롬프트와 저자 팁, 도구, 실패 사례가 함께 들어 있습니다.

- 각 항목의 근거와 사용법을 함께 읽습니다. 별점과 글·댓글 점수는 플랫폼별로 구분합니다.
- 외부 프롬프트의 전문과 실행 코드는 배포하지 않습니다. 원문의 재사용 조건은 각 출처에서 확인합니다.
- [변경 기록](paper-writing-ko/references/PROMPTS.md#변경-기록)과 [업데이트 절차](GUIDE.md)를 따라 새 출처와 사례를 보탭니다. 원고, 리뷰 원문, 토큰과 비공개 실험 자료는 이 저장소에 넣지 않습니다.
