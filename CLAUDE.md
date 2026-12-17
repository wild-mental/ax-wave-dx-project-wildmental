# ax-wave-dx-project-wildmental — 작업 안내

「[DX 프로젝트 S2] 사용자·서비스를 위한 웹 UI UX 디자인」(2026-12-17~29, 7일)의 **공개 온라인 자료실**입니다. 인쇄 교재는 없습니다. 이 파일은 사이트에 나오지 않습니다(`_config.yml` exclude). 일을 시작할 때 이 파일과 `_context/RULES.md`를 먼저 읽습니다.

- 운영 규칙의 원본: 상위 프로젝트 `../docs/4-4/OPERATING_SPEC.md` (비공개, 이 저장소에 두지 않음). 결정 기록: `../docs/grip/GRIP_REGISTER_4-4.md`.
- 칸반 보드 기록 예시: https://github.com/users/wild-mental/projects/27 (공개, gh로 만듦)
- 학생 저장소 · 보드 이름: `dx-project` (비공개, `wild-mental` 초대)

## 폴더

| 경로 | 무엇 |
|---|---|
| `README.md` | 첫 화면: 하루 일정, 일자별 할 일과 양식, 프로젝트 진행 단계별 제출물, 가이드 목록 |
| `project-flow.html` | 「DX 프로젝트 7일 작업 흐름」 단독 HTML 페이지. 날짜별 할 일과 단계별 제출물 전체 이름 · 양식 링크. 첫 화면에 iframe으로 임베딩(`_layouts/home.html` + `_includes/project-flow-embed.html`, README에는 `<!-- project-flow-embed -->` 자리표시만)하고, README에는 「작업 흐름 페이지 열기」 링크 한 줄을 둠. 일정 · 제출물 · 양식 이름이 바뀌면 이 페이지도 함께 고침 |
| `PROJECT_SUMMARY_LIST.md` | 총괄 공개 페이지 「진행 중인 프로젝트 전체 리스트 및 요약」. 학생 `dx-project` README의 타이틀 · 간략 설명을 모음. `python3 -I _context/build-project-summary.py`로 다시 씀(`--dry`는 미리 보기) |
| `guides/` | 가이드 6개 (프로젝트 주제 선정 기준 · 준비 · 칸반 보드와 조별 체크인 · 프로토타입 자가 검토 기준 · 프로젝트 진행 단계별 제출물과 시연 발표 · OpenAI API 사용 요청) |
| `resources/` | 프로젝트 주제 브레인스토밍 자료 (WEF Future of Jobs Report 2027 한 장 요약 이미지 · 한국어 요약 슬라이드). WEF 원문 PDF는 저작권 때문에 두지 않고 WEF 공식 페이지로 링크 |
| `templates/` | 산출물 양식 12개 (자리표시 형태, 끝에 완료 기준 체크리스트) |
| `_context/` | 작성 규칙과 점검 스크립트 (사이트에서 빠짐) |

## 절대 하지 않을 것

- 가이드 고침 이력을 자료실에 올리지 않습니다. 수강생이 볼 일이 없습니다. 바뀐 이력은 git 커밋으로 남깁니다(강사 결정 2026-12-16).

- 강사용 내용(피드백 운영, 설계 의도, 제작 이력), 실제 개인 데이터, 과목 코드(4-x)를 넣지 않습니다.
- 양식에 예시 내용을 채우지 않습니다. 자리표시 `[여기에 ○○을 입력]` 형태를 유지합니다(강사 결정 2026-12-11).
- 프로토타입 샘플을 만들지 않습니다. 버전별 제작 목표와 자가 검토 기준만 둡니다.
- 저장소 설정(Pages 포함)은 강사 확인 없이 바꾸지 않습니다.
