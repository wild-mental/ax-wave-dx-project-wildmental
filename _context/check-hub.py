"""자료실 점검: 상대 링크와 금지어."""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = [p for p in ROOT.rglob('*.md') if '_context' not in p.parts and '_private' not in p.parts and p.name != 'CLAUDE.md']
BANNED = [r'\b4-[1-8]\b', '칸반 차트', '칸반차트', '학[습]자', r'\bT[0-9]+\b', '강사 가이드', 'GRIP', '짝 체크인', '일차', '데일리 체크인', '아침 체크인', '마감 체크인', '점검 지점', '상태 화면', '빈 상태', '시연 경로', '현황 점검', '강사 중간 검토', '전달 문서', '용어집', '01-project-plan', '02-research-plan', '03-research-summary', '05-journey-map', '06-domain-model', '07-requirements.md', '08-user-flow.md', '09-usability-test', '10-handoff', '11-demo-presentation', '03-research-affinity', '친화도 분석']
# 강사 판서 원문을 글자 그대로 옮긴 문구는 금지어 점검에서 뺍니다(RULES.md 2절 마지막 줄).
ALLOW = ['4일차 프로토타입 v1 도출', '4일차 오후 미션', '5일차 - 프로토타입 개선하기']
fail = 0
for p in PAGES:
    text = p.read_text(encoding='utf-8')
    for m in re.finditer(r'\]\(([^)#\s]+)(#[^)]*)?\)', text):
        target = m.group(1)
        if re.match(r'[a-z]+:', target):
            continue
        if not (p.parent / target).resolve().exists():
            print(f'NG 링크  {p.relative_to(ROOT)} → {target}'); fail += 1
    scan = text
    for a in ALLOW:
        scan = scan.replace(a, ' ' * len(a))
    for pat in BANNED:
        for m in re.finditer(pat, scan):
            line = text.count('\n', 0, m.start()) + 1
            print(f'NG 금지어 {p.relative_to(ROOT)}:{line} {m.group(0)}'); fail += 1
print(f'점검한 파일 {len(PAGES)}개')
print('결과: 통과' if fail == 0 else f'결과: 실패 {fail}건')
sys.exit(1 if fail else 0)
