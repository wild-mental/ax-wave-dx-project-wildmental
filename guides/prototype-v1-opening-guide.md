# 프로토타입 v1 버전 시작 가이드: 첫 화면의 인상과 앱리스 생태계에서 남을 것

12/22 (화) 오전, 프로토타입 v1 버전을 만들기 전에 봅니다. 프로토타입 v1 버전을 만들 때 무엇에 집중하고 무엇을 생각할지 정리한 판서와, 생각할 거리를 담은 자료 「앱 생태계의 진화와 하이브리드 AIOS의 부상」을 함께 둡니다. 오후 미션과 사전 · 사후 Grip-it은 「[12/22 (화) 오후 미션](prototype-v1-afternoon-grip-it-guide.md)」에 있습니다. 버전마다 무엇을 만들고 어떻게 스스로 확인하는지는 「[프로토타입 버전별 제작 목표와 자가 검토 기준](prototype-criteria-guide.md)」에 있습니다.

## 판서 원문

```
4일차 프로토타입 v1 도출

1. 첫 화면의 인상에 집중하기
  - 슬로건
  - 룩앤필
  - 어포던스 & 넛지

2. 프로토타입 도출 시 생각할 것
  - GenUI 트렌드에서 AI 가 제공할 수 있는 유연성
  - 앱리스 생태계에서도 본질적으로 남을 부분 (위젯이나 본질적인 동작의 흐름 등)
```

## 함께 보는 자료: 앱 생태계의 진화와 하이브리드 AIOS의 부상

판서 2번(프로토타입 도출 시 생각할 것)을 생각할 때 봅니다. 고정된 앱 화면이 생성형 UI(GenUI)와 AI 에이전트로 바뀌는 흐름을 한 장 요약 이미지와 슬라이드로 정리했습니다.

| 자료 | 형태 | 무엇을 보나 |
|---|---|---|
| [고정된 앱에서 지능형 AIOS로의 컴퓨팅 패러다임 전환 한 장 요약](../resources/aios-paradigm-shift-overview.png) | 이미지 1장 | 인터페이스 및 앱의 구조적 재편, 차세대 AIOS 및 생태계 구도를 한눈에 봅니다 |
| [앱 생태계의 진화와 하이브리드 AIOS의 부상](../resources/app-ecosystem-hybrid-aios-slides-ko.pdf) | 한국어 슬라이드 12쪽 (PDF) | 흐름을 한 쪽씩 따라갑니다 |

![고정된 앱에서 지능형 AIOS로의 컴퓨팅 패러다임 전환 한 장 요약](../resources/aios-paradigm-shift-overview.png)

판서 2번의 두 항목은 슬라이드에서 다음 쪽과 이어집니다.

| 판서 2번 항목 | 슬라이드 |
|---|---|
| GenUI 트렌드에서 AI 가 제공할 수 있는 유연성 | 2~4쪽: 고정된 타일에서 실시간 생성 화면으로, 화면의 해체와 역할의 이동(조작자 Operator → 관리자 Manager), 생성형 UI(GenUI)를 구현하는 두 가지 표준 |
| 앱리스 생태계에서도 본질적으로 남을 부분 | 5~6쪽: '앱리스(App-less)'의 실체는 소멸이 아닌 헤드리스(Headless) 분해, 백엔드로 이동하는 해자(Moat)와 감사 인터페이스(Audit UI)의 부상 |

### 자료의 출처

1. Google Pixel 'Create My Widget' (OS 레벨 생성형 위젯): 9to5Google, *Hands-on: Google's 'Create My Widget' beta on Pixel* (2026.11.16) — <https://9to5google.com/2026/11/16/pixel-create-my-widget-beta/>
2. Google A2UI 1.0 (선언적 GenUI 프로토콜): Google Developers Blog, *A2UI 1.0: Build delightful, fast, reliable, agentic experiences* (2026.11.11) — <https://developers.googleblog.com/a2ui-10-build-delightful-fast-reliable-agentic-experiences/>
3. MCP Apps (샌드박스 임베디드 GenUI 표준): Model Context Protocol Official Docs, *MCP Apps Overview* — <https://modelcontextprotocol.io/extensions/apps/overview>
4. MCP Apps 설계 배경: Model Context Protocol Blog, *MCP Apps: Bringing UI Capabilities To MCP Clients* (2026.01.26) — <https://blog.modelcontextprotocol.io/posts/2026-01-26-mcp-apps/>
5. Apple App Intents (iOS 26 시스템 에이전트 통합): Apple Developer, *WWDC26 iOS Guide* — <https://developer.apple.com/wwdc26/guides/ios/>
6. AAIF & Agent Skills (개방형 에이전트 인프라 수렴): The Linux Foundation, *Agentic AI Foundation Announces Four New Projects* (2026.10.22) — <https://www.linuxfoundation.org/press/agentic-ai-foundation-announces-four-new-projects-agent-skills-open-responses-openenv-and-opensandbox>
7. AIOS 아키텍처 개념: Kai Mei et al., *AIOS: LLM Agent Operating System* (arXiv / COLM 2025) — <https://arxiv.org/abs/2403.16971>
