# DX 프로젝트 · 사용자·서비스를 위한 웹 UI UX 디자인 · 온라인 자료실

2026년 12월 17일부터 29일까지 7일 동안 진행하는 DX 프로젝트의 온라인 자료실입니다. 이 첫 화면에서 **날마다 할 일, 쓰는 양식, 점검 지점**을 찾습니다.

- **개인 프로젝트가 기본입니다.** 지향하는 도메인·직무 방향이 잘 맞는 사람끼리는, 1일차에 각자 개인 주제를 정한 뒤 강사가 팀 통합을 제안합니다.
- **팀은 "개발자, 디자이너, 기획자, PM, 리서처" 등의 전통적인 직무명칭으로 역할을 나누지 않습니다.** 개인과 팀의 산출물은 같고, 팀은 모든 단계의 작업을 함께 합니다. 개인별 역량이 더 뛰어난 부분들을 활용해서 세부 태스크를 나누어 수행하는 것은 좋습니다.
- **할 일과 진행 상황은 칸반 보드에 기록합니다.** 개인은 2~3명이 한 조가 되어 하루 두 번 데일리 체크인을 하고, 팀은 하루 두 번 팀 스크럼을 합니다. 그 기록도 칸반 보드에 남깁니다.
- **OpenAI API를 쓸 수 있습니다.** 쓰고 싶은 사람은 프로젝트 주제와 관련하여 어떻게 사용할지를 적어 요청합니다(「[OpenAI API 사용 요청 가이드](guides/openai-api-request-guide.md)」).
- **1일차 11:30까지 저장소 README에 프로젝트 주제를 정확히 설명합니다.** 강사는 모든 저장소의 README를 모아 총괄 공개 페이지 「[진행 중인 프로젝트 전체 리스트 및 요약](PROJECT_SUMMARY_LIST.md)」 한 곳에서 관리합니다. 이 페이지에서 서로의 프로젝트 타이틀과 간략 설명을 보고, 상세 내용은 서로 초대를 요청해서 열람합니다.
- 양식은 모두 `[여기에 ○○을 입력]` 자리표시 형태입니다. 자리표시를 내 내용으로 바꿔 씁니다.

## 처음 오셨다면

1. 이 자료실 주소 `https://wild-mental.github.io/ax-wave-dx-project-wildmental/`를 즐겨찾기에 넣습니다.
2. 1일차에 「[작업 저장소와 칸반 보드 준비 가이드](guides/repo-board-setup-guide.md)」를 따라 다음을 준비합니다.
   - 비공개(Private) 저장소 `dx-project`를 만들고, README에 프로젝트 타이틀과 간략 설명을 씁니다. 타이틀과 간략 설명은 「[진행 중인 프로젝트 전체 리스트 및 요약](PROJECT_SUMMARY_LIST.md)」에 실립니다.
   - 같은 이름의 칸반 보드를 만듭니다.
   - 저장소와 보드 모두에 강사 GitHub 아이디 `wild-mental`을 초대합니다. 보드에는 체크인 조원(팀이면 팀원)도 초대하고, 보드 초대는 모두 **Write** 권한으로 합니다. 데일리 체크인 기록은 조원이 내 보드에 씁니다.
3. [칸반 보드 기록 예시](https://github.com/users/wild-mental/projects/27)를 열어 기록이 어떤 모양인지 봅니다. 2일차 오후의 보드 모습입니다.
4. 매일 아침과 마감에 「[칸반 보드 기록과 점검 가이드](guides/kanban-board-guide.md)」대로 기록하고 점검합니다.

## 하루의 흐름

| 시간 | 개인 | 팀 |
|---|---|---|
| 09:00~09:15 | 데일리 체크인 (아침, 체크인 조 2~3명) | 팀 스크럼 (아침) |
| 09:15~12:00 | 미니 레슨(15~20분) → 작업 | 미니 레슨(15~20분) → 함께 작업 |
| 13:00~17:40 | 작업, 점검 지점이 있는 날은 review-wild로 보내기 | 같음 |
| 17:40~18:00 | 데일리 체크인 (마감), 저장소에 파일 올리기 | 팀 스크럼 (마감), 저장소에 파일 올리기 |

## 일차별 할 일과 양식

「오늘의 완료 기준」은 그날이 끝났다고 볼 최소한의 상태입니다. 아침 체크인에서 내 말로 한 줄 더 구체적으로 적습니다.

| 일차 | 주제 | 오늘의 완료 기준 | 양식 · 가이드 |
|---|---|---|---|
| 1일차 12/17 (목) | 주제 정하기 · 조사 계획 | 개인 주제와 서비스 한 줄이 정해지고, 인터뷰·설문 문항이 준비됨. 11:30까지 저장소 README에 프로젝트 타이틀과 간략 설명을 올림. 저장소와 보드에 `wild-mental` 초대, 보드에 체크인 조원을 Write로 초대 완료. **점검 지점 ① 주제** | [프로젝트 계획서](templates/01-project-plan.md) · [조사 설계](templates/02-research-plan.md) · [준비 가이드](guides/repo-board-setup-guide.md) |
| 2일차 12/18 (금) | 사용자 조사 · 분석 | 수강생끼리 서로 인터뷰·설문을 마치고, 친화도 분석으로 인사이트를 묶어 문제정의문을 확정함 | [조사 결과 요약](templates/03-research-summary.md) · [문제정의문](templates/04-problem-statement.md) |
| 3일차 12/21 (월) | 여정 · IA · 요구사항 | 고객여정 개선안, 도메인 모델(개념 스키마)과 용어집, MoSCoW 요구사항표가 서로 같은 이름으로 이어짐. **점검 지점 ② IA** | [고객여정 개선안](templates/05-journey-map.md) · [도메인 모델과 용어집](templates/06-domain-model.md) · [요구사항표](templates/07-requirements.md) |
| 4일차 12/22 (화) | 프로토타입 v1 | 유저플로우가 확정되고, 핵심 흐름 하나가 클릭으로 처음부터 끝까지 이어짐. **점검 지점 ③ 프로토타입 v1** | [유저플로우](templates/08-user-flow.md) · [프로토타입 단계별 목표와 검토 기준](guides/prototype-criteria-guide.md) |
| 5일차 12/23 (수) | UI 고도화 · v2 | 색 · 글자 · 컴포넌트 규칙이 적용되고, 상태 화면(빈 상태 · 오류 · 완료)이 보강됨. 칸반 보드에 **재가동 카드** 남김 | [프로토타입 단계별 목표와 검토 기준](guides/prototype-criteria-guide.md) · [칸반 보드 기록과 점검 가이드](guides/kanban-board-guide.md)의 「연휴 전 마감」 |
| 6일차 12/28 (월) | 사용성 테스트 · v3 | 수강생끼리 서로 교차 사용성 테스트를 하고, 1·2순위 이슈를 고친 v3와 개선 이력이 남음 | [사용성 테스트 기록표](templates/09-usability-test.md) · [프로토타입 단계별 목표와 검토 기준](guides/prototype-criteria-guide.md) |
| 7일차 12/29 (화) | 전달 · 시연 발표 | 전달 문서를 완성하고, 5분 시연 발표를 마침 | [전달 문서](templates/10-handoff.md) · [5분 시연 발표 구성](templates/11-demo-presentation.md) |

12/24(목)부터 12/27(일)까지 4일은 수업이 없습니다. 5일차 마감 체크인에서 6일차 아침 첫 할 일과 연휴 중 과제(선택)를 칸반 보드에 카드로 남겨 두고, 6일차 첫 체크인에서 그 카드부터 이어 갑니다.

## 점검 지점

점검 지점은 세 곳입니다. 해당 날 오후에 산출물 파일 링크를 Claude Code의 `/review-wild`로 보내면 강사가 확인합니다. 보내는 법과 7일차 5분 시연 발표 진행은 「[점검 지점 제출과 5분 시연 발표 가이드](guides/checkpoint-demo-guide.md)」에 있습니다.

| 점검 지점 | 날 | 보내는 파일 |
|---|---|---|
| ① 주제 | 1일차 | `01-project-plan.md` |
| ② IA | 3일차 | `06-domain-model.md` |
| ③ 프로토타입 v1 | 4일차 | 프로토타입 공유 링크를 적은 `08-user-flow.md` |

## 양식 전체

양식은 이 자료실에서 읽고, 자료실 원본(GitHub 화면)의 [templates 폴더][templates]에서 파일을 열어 **Download raw file**로 내려받거나 **Copy raw file**로 복사해 씁니다. 파일 이름은 그대로 둡니다.

| 파일 | 양식 | 쓰는 날 |
|---|---|---|
| `01-project-plan.md` | [프로젝트 계획서](templates/01-project-plan.md) | 1일차 |
| `02-research-plan.md` | [조사 설계 (인터뷰 · 설문 문항)](templates/02-research-plan.md) | 1~2일차 |
| `03-research-summary.md` | [조사 결과 요약 (친화도 분석)](templates/03-research-summary.md) | 2일차 |
| `04-problem-statement.md` | [문제정의문](templates/04-problem-statement.md) | 2일차 |
| `05-journey-map.md` | [고객여정 개선안](templates/05-journey-map.md) | 3일차 |
| `06-domain-model.md` | [도메인 모델과 용어집](templates/06-domain-model.md) | 3일차 |
| `07-requirements.md` | [요구사항표 (MoSCoW)](templates/07-requirements.md) | 3일차 |
| `08-user-flow.md` | [유저플로우와 길찾기 진입점](templates/08-user-flow.md) | 4일차 |
| `09-usability-test.md` | [사용성 테스트 기록표와 개선 이력](templates/09-usability-test.md) | 6일차 |
| `10-handoff.md` | [전달 문서](templates/10-handoff.md) | 7일차 |
| `11-demo-presentation.md` | [5분 시연 발표 구성](templates/11-demo-presentation.md) | 7일차 |

프로토타입 v1 · v2 · v3는 양식이 아니라 「[프로토타입 단계별 목표와 검토 기준](guides/prototype-criteria-guide.md)」으로 확인합니다.

## 온라인 가이드

| 가이드 | 언제 |
|---|---|
| [작업 저장소와 칸반 보드 준비 가이드](guides/repo-board-setup-guide.md) | 1일차 오전 |
| [진행 중인 프로젝트 전체 리스트 및 요약](PROJECT_SUMMARY_LIST.md) | 1일차 11:30 이후 언제나 (다른 프로젝트 찾기) |
| [칸반 보드 기록과 점검 가이드](guides/kanban-board-guide.md) | 매일 아침 · 마감 |
| [프로토타입 단계별 목표와 검토 기준](guides/prototype-criteria-guide.md) | 4~6일차 |
| [점검 지점 제출과 5분 시연 발표 가이드](guides/checkpoint-demo-guide.md) | 1 · 3 · 4 · 7일차 |
| [OpenAI API 사용 요청 가이드](guides/openai-api-request-guide.md) | OpenAI API를 쓰고 싶을 때 (1일차 점검 지점 ①에서 함께 요청) |

## 가이드 고침 이력

가이드를 고치면 여기에 날짜와 한 줄로 적습니다.

| 날짜 | 바뀐 것 |
|---|---|
| 2026-12-11 | 자료실을 열었습니다. 하루의 흐름, 일차별 할 일과 양식 11개, 가이드 4개, 칸반 보드 기록 예시를 올렸습니다 |
| 2026-12-11 | 「작업 저장소와 칸반 보드 준비 가이드」의 보드 설정 위치를 실제 화면에 맞게 고쳤습니다(Danger zone의 Visibility, 왼쪽 메뉴 Manage access · Fields, Short description) |
| 2026-12-11 | 「작업 저장소와 칸반 보드 준비 가이드」에 예시 보드를 복사해서 시작하는 방법과 보드 소개(Short description · README) 쓰는 법을 더했습니다 |
| 2026-12-11 | 「칸반 보드 기록과 점검 가이드」의 Status update 남기는 순서를 실제 화면에 맞게 고쳤습니다(Add status update 버튼 위치, Status · Start date 버튼, Save update) |
| 2026-12-11 | 보드에 강사와 짝을 **Write** 권한으로 초대하도록 바꿨습니다. 짝 체크인 기록은 짝이 내 보드에 씁니다(준비 가이드 · 칸반 보드 가이드) |
| 2026-12-16 | 짝 체크인을 **데일리 체크인**으로 바꿨습니다. 개인 프로젝트끼리 2~3명이 체크인 조가 되고, 조원끼리 서로의 보드에 Write로 초대합니다(준비 가이드 · 칸반 보드 가이드 · 프로토타입 검토 기준 · 시연 발표) |
| 2026-12-16 | 1일차 11:30까지 저장소 README에 프로젝트 주제를 설명하도록 했습니다. README의 타이틀과 간략 설명은 총괄 공개 페이지에 실리고, 상세 내용은 서로 초대를 요청해 열람합니다(준비 가이드 1절 · 6절) |
| 2026-12-16 | 팀이 역할을 나누지 않는다는 뜻을 보강했습니다. 직무명칭으로 나누지 않고, 개인별로 더 뛰어난 역량을 살려 세부 태스크를 나누는 것은 좋습니다(첫 화면 · 칸반 보드 가이드 · 프로토타입 검토 기준) |
| 2026-12-16 | 총괄 공개 페이지 「진행 중인 프로젝트 전체 리스트 및 요약」을 열었습니다 |
| 2026-12-16 | 「OpenAI API 사용 요청 가이드」를 더하고, 프로젝트 계획서에 「8. OpenAI API 사용 요청」을 넣었습니다 |

[templates]: https://github.com/wild-mental/ax-wave-dx-project-wildmental/tree/main/templates
