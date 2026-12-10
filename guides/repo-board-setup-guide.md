# 작업 저장소와 칸반 보드 준비 가이드

1일차 오전에 한 번 합니다. 끝나면 내 GitHub 계정에 다음 두 가지가 생깁니다.

- 산출물을 올리는 **비공개 저장소** `dx-project`
- 할 일과 진행 상황을 기록하는 **칸반 보드** `dx-project`

두 곳 모두 강사 GitHub 아이디 `wild-mental`을 초대합니다. 팀으로 진행한다면 **팀에서 한 사람만** 저장소와 보드를 만들고, 팀원과 `wild-mental`을 함께 초대합니다.

## 1. 비공개 저장소 만들기

1. github.com에 로그인하고, 오른쪽 위 **+** → **New repository**를 누릅니다.
2. **Repository name**에 `dx-project`를 적습니다.
3. 공개 범위는 **Private**을 고릅니다.
4. **Add a README file**을 켜고 **Create repository**를 누릅니다.
5. 저장소의 **Settings → Collaborators → Add people**에서 `wild-mental`을 초대합니다. 팀이라면 팀원도 여기서 초대합니다.

## 2. 내 컴퓨터의 작업 폴더

1. 내 컴퓨터에 `dx-project` 폴더를 만듭니다.
2. 그날 쓸 양식을 자료실 원본의 [templates 폴더](https://github.com/wild-mental/ax-wave-dx-project-wildmental/tree/main/templates)에서 열고, **Download raw file**로 작업 폴더에 내려받습니다. 파일 이름은 바꾸지 않습니다.
3. 하루를 마칠 때 저장소에서 **Add file → Upload files**로 작업 폴더의 파일을 올립니다. 같은 이름의 파일은 새 내용으로 바뀝니다.
4. 프로토타입은 내가 고른 도구로 만듭니다. 도구는 「[프로토타입 단계별 목표와 검토 기준](prototype-criteria-guide.md)」의 「만드는 도구」에서 고릅니다. 로그인 없이 열리는 공유 링크를 해당 양식에 적습니다. 코드로 만든 프로토타입은 파일도 저장소에 올립니다.

양식은 Claude Code 같은 AI 도구로 함께 채워도 됩니다. AI가 쓴 내용은 초안이므로, 근거와 출처는 직접 확인합니다.

## 3. 칸반 보드 만들기

1. github.com 오른쪽 위 내 사진 → **Your projects** → **New project**를 누릅니다.
2. 처음부터 만드는 보기 가운데 **Board**를 고릅니다. 이름은 `dx-project`로 적고 **Create project**를 누릅니다.
3. 열 세 개(Todo · In Progress · Done)가 생깁니다. 열 이름은 그대로 둡니다.
4. 보드 오른쪽 위 **…** → **Settings**를 엽니다. Project settings 화면에서 다음을 합니다.
   - 맨 아래 **Danger zone**의 **Visibility**가 **Private**인지 확인합니다.
   - 왼쪽 메뉴 **Manage access**에서 `wild-mental`을 초대합니다. 팀이라면 팀원도 초대하고, 팀원의 권한은 **Write**로 둡니다.
   - **Short description**에 한 줄 소개를 적고 **Save changes**를 누릅니다. 예: `[여기에 서비스 한 줄 입력] · DX 프로젝트 칸반 보드`
5. 같은 Settings 화면 왼쪽 메뉴 **Fields** 옆 **+**를 눌러 새 칸을 만듭니다.
   - 이름은 `일차`, 종류는 **Single select**로 합니다.
   - 선택지는 `1일차 12/17` · `2일차 12/18` · `3일차 12/21` · `4일차 12/22` · `5일차 12/23` · `6일차 12/28` · `7일차 12/29` 일곱 개입니다.
6. 보드로 돌아와 오른쪽 위 **View** → **Fields**에서 `일차`를 켭니다. 카드마다 일차가 보입니다.
7. 저장소 `dx-project`의 **Projects** 탭 → **Link a project**에서 이 보드를 연결합니다. 저장소에서 보드로 바로 갈 수 있습니다.

화면의 메뉴 이름과 위치는 바뀔 수 있습니다. 메뉴가 보이지 않으면 보드 오른쪽 위 **…**부터 찾아봅니다.

## 4. 첫 카드 넣기

1. **Todo** 열 맨 아래 **+ Add item**을 누르고, 할 일을 한 줄로 적은 뒤 Enter를 누릅니다.
2. 카드를 눌러 본문에 완료 기준을 적고, `일차`를 고릅니다.
3. 1일차 카드부터 넣습니다. 어떤 카드를 넣을지는 [칸반 보드 기록 예시](https://github.com/users/wild-mental/projects/27)와 자료실 첫 화면의 「일차별 할 일과 양식」을 참고합니다.

카드를 쓰고 옮기는 방법은 「[칸반 보드 기록과 점검 가이드](kanban-board-guide.md)」에 있습니다.

## 확인

- [ ] 저장소 `dx-project`가 **Private**이고, Collaborators에 `wild-mental`이 있습니다 (팀이면 팀원도)
- [ ] 보드 `dx-project`가 **Private**이고, Manage access에 `wild-mental`이 있습니다 (팀이면 팀원도)
- [ ] 보드에 `일차` 칸이 있고, 카드에 보입니다
- [ ] 저장소의 Projects 탭에 보드가 연결되어 있습니다
- [ ] 1일차 카드가 Todo 열에 들어 있습니다

## 막혔을 때

| 증상 | 할 일 |
|---|---|
| `wild-mental`을 찾을 수 없음 | 아이디의 철자와 가운데 하이픈(-)을 확인합니다 |
| 초대했는데 강사가 못 본다고 함 | 저장소 Collaborators와 보드 Manage access에 **둘 다** 초대했는지 확인합니다 |
| 팀원이 카드를 옮기지 못함 | 보드 Manage access에서 팀원의 권한이 Write인지 확인합니다 |
| 실수로 Public으로 만듦 | 저장소는 Settings 맨 아래 **Change visibility**, 보드는 Settings 맨 아래 Danger zone의 **Visibility**에서 Private으로 바꿉니다 |
