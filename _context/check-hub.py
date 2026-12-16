"""자료실 점검: 상대 링크와 금지어."""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = [p for p in ROOT.rglob('*.md') if '_context' not in p.parts and p.name != 'CLAUDE.md']
BANNED = [r'\b4-[1-8]\b', '칸반 차트', '칸반차트', '학[습]자', r'\bT[0-9]+\b', '강사 가이드', 'GRIP', '짝 체크인', '일차']
fail = 0
for p in PAGES:
    text = p.read_text(encoding='utf-8')
    for m in re.finditer(r'\]\(([^)#\s]+)(#[^)]*)?\)', text):
        target = m.group(1)
        if re.match(r'[a-z]+:', target):
            continue
        if not (p.parent / target).resolve().exists():
            print(f'NG 링크  {p.relative_to(ROOT)} → {target}'); fail += 1
    for pat in BANNED:
        for m in re.finditer(pat, text):
            line = text.count('\n', 0, m.start()) + 1
            if pat in ('짝 체크인', '일차') and text.splitlines()[line - 1].startswith('| 20'):
                continue  # 고침 이력 행은 예전 이름을 그대로 둠
            print(f'NG 금지어 {p.relative_to(ROOT)}:{line} {m.group(0)}'); fail += 1
print(f'점검한 파일 {len(PAGES)}개')
print('결과: 통과' if fail == 0 else f'결과: 실패 {fail}건')
sys.exit(1 if fail else 0)
