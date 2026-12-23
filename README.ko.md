# AI 논문 작성 프롬프트 · 한국어

**[한국어 프롬프트](paper-writing-ko/references/PROMPTS.md)** · **[English prompts](paper-writing-en/references/PROMPTS.md)** · [한영 번호 대조표](paper-writing-en/references/PROMPTS.md#prompt-index) · [English overview](README.md) · [출처 전체 표](sources/catalog.csv) · [검증 사례](examples/CHECKS.md)

CVPR · ICCV · AAAI · NeurIPS · ICLR · ICML 원고를 준비할 때 근거를 대조하고 문장을 다듬는 도구 모음입니다. **63개 항목 모두 한국어와 영어로 제공**하며 같은 번호로 같은 작업을 찾을 수 있습니다. 설명은 선택한 언어로 받고, 요청하고 허용된 경우에만 영어 원고 문장을 제안합니다.

[학회별 AI 규정](paper-writing-ko/references/PROMPTS.md#학회별-ai-사용-규정)　[출처별 반응 수](paper-writing-ko/references/PROMPTS.md#출처)　[활용·업데이트 방법](GUIDE.md)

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

## 처음 사용하기

일반 채팅에서는 [P0 공통 규칙](paper-writing-ko/references/PROMPTS.md#p0-공통-규칙)과 위 항목 하나를 함께 붙여 넣고 `{ }`를 채웁니다. 에이전트에서는 [한국어 스킬](paper-writing-ko/SKILL.md) 또는 [영어 스킬](paper-writing-en/SKILL.md)을 선택해 해당 폴더의 `references/`와 함께 사용합니다. 먼저 자신의 원고와 자료에 적용되는 기밀·AI 사용 정책을 확인합니다.

Python 3.9 이상이면 설치할 패키지 없이 아래처럼 복사용 텍스트를 꺼낼 수 있습니다.

```bash
python3 tools/manage.py list --lang ko
python3 tools/manage.py prompt D12 --lang ko
python3 tools/manage.py prompt D12 --lang en
python3 tools/export_catalog.py
```

`--lang`을 생략하면 기존처럼 한국어로 출력합니다. 마지막 명령은 출처와 반응 수를 필터링할 수 있는 CSV를 `sources/catalog.csv`에 만듭니다.

**D12를 써 볼 때** 아래 예시를 입력합니다.

> 두 모델의 평가 조건과 시드 집합은 같다. 원본과 열화 정확도는 각각 A가 90%, 70%이고 B가 95%, 72%이다. B가 열화 정확도를 높이면서 하락폭도 줄였다고 쓸 수 있는지 판단하라.

열화 정확도는 2%p 높아졌고 하락폭은 20%p에서 23%p로 커졌습니다. 두 주장을 구분했는지 확인합니다. [다른 시험 사례](examples/CHECKS.md)도 제공합니다.

## 자료와 출처

4일마다 새 자료와 기존 출처를 점검하고, 확인된 변경은 한국어판과 영어판에 함께 반영합니다.

2026-12-23 개정판은 프롬프트 63개와 [GitHub 등록표](sources/github.csv) 83곳, [Reddit](paper-writing-ko/references/PROMPTS.md#reddit-게시글과-댓글) 7건, [X](paper-writing-ko/references/PROMPTS.md#x-글) 14건을 포함합니다. 출처에는 실제 프롬프트와 저자 팁, 도구, 실패 사례가 함께 들어 있습니다.

- 각 항목의 근거와 사용법을 함께 읽습니다. 별점과 글·댓글 점수는 플랫폼별로 구분합니다.
- 외부 프롬프트의 전문과 실행 코드는 배포하지 않습니다. 원문의 재사용 조건은 각 출처에서 확인합니다.
- [변경 기록](paper-writing-ko/references/PROMPTS.md#변경-기록)과 [업데이트 절차](GUIDE.md)를 따라 새 출처와 사례를 보탭니다. 원고, 리뷰 원문, 토큰과 비공개 실험 자료는 이 저장소에 넣지 않습니다.
