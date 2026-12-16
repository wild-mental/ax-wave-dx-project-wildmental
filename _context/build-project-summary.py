"""총괄 공개 페이지 PROJECT_SUMMARY_LIST.md 만들기.

wild-mental이 collaborator로 초대받아 받아들인 저장소 가운데 이름이 dx-project인 것의
README를 읽어, 타이틀과 「간략 설명」 절만 모아 표로 씁니다.

    python3 -I _context/build-project-summary.py          # 파일을 다시 씀
    python3 -I _context/build-project-summary.py --dry    # 쓰지 않고 결과만 보여 줌

README가 없거나, 「간략 설명」이 없거나, 자리표시 [여기에 …]가 남은 저장소는 목록에 넣지 않고
화면에 '보류'로 알려 줍니다. 아직 받아들이지 않은 dx-project 초대도 화면에 알려 줍니다(받아들이지는 않음).
받아들이기: gh api -X PATCH user/repository_invitations/<id>
"""
import base64, datetime, json, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'PROJECT_SUMMARY_LIST.md'
REPO_NAME = 'dx-project'
MARK_START = '<!-- 목록 시작: _context/build-project-summary.py가 씁니다 -->'
MARK_END = '<!-- 목록 끝 -->'


def gh(*args):
    r = subprocess.run(['gh', 'api', '--paginate', *args], capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stderr.strip())
    return r.stdout


def gh_json_list(path):
    out = gh(path)
    # --paginate는 배열을 이어 붙여 내보내므로 하나로 합친다
    return json.loads('[' + out.strip().replace('][', '],[') + ']') if out.strip() else []


def cell(s):
    return ' '.join(s.split()).replace('|', '\\|')


def parse(readme):
    """README에서 (타이틀, 간략 설명, 진행 형태, 지향 도메인·직무)를 뽑는다."""
    m = re.search(r'^#\s+(.+)$', readme, re.M)
    title = m.group(1).strip() if m else ''
    sec = re.search(r'^##\s*간략 설명\s*$(.*?)(?=^##\s|\Z)', readme, re.M | re.S)
    if not title or not sec:
        return None
    body = sec.group(1)
    desc, kind, domain = [], '', ''
    for line in body.splitlines():
        s = line.strip()
        if not s:
            continue
        if s.startswith('- 진행 형태:'):
            kind = s.split(':', 1)[1].strip()
        elif s.startswith('- 지향하는 도메인·직무:'):
            domain = s.split(':', 1)[1].strip()
        elif not s.startswith('- '):
            desc.append(s)
    return title, ' '.join(desc), kind, domain


def main():
    dry = '--dry' in sys.argv
    pages = gh_json_list('user/repos?affiliation=collaborator&per_page=100')
    repos = [r for page in pages for r in page if r['name'] == REPO_NAME]
    rows, held = [], []
    for r in sorted(repos, key=lambda r: r['owner']['login'].lower()):
        owner = r['owner']['login']
        try:
            data = json.loads(gh(f"repos/{owner}/{REPO_NAME}/readme"))
            readme = base64.b64decode(data['content']).decode('utf-8')
        except Exception:
            held.append((owner, 'README 없음')); continue
        if '[여기에' in readme:
            held.append((owner, '자리표시가 남음')); continue
        got = parse(readme)
        if not got:
            held.append((owner, '타이틀 또는 「간략 설명」 절 없음')); continue
        title, desc, kind, domain = got
        rows.append(f'| {cell(title)} | {cell(desc)} | {cell(kind)} | {cell(domain)} | `{owner}` |')

    today = datetime.date.today().isoformat()
    if rows:
        table = '\n'.join([
            f'마지막 갱신: {today} · 프로젝트 {len(rows)}개', '',
            '| 프로젝트 타이틀 | 간략 설명 | 진행 형태 | 지향하는 도메인·직무 | 열람 요청 (GitHub 아이디) |',
            '|---|---|---|---|---|', *rows])
    else:
        table = '아직 올라온 프로젝트가 없습니다. 1일차(12/17) 11:30 이후에 목록이 올라옵니다.'

    text = OUT.read_text(encoding='utf-8')
    new = re.sub(re.escape(MARK_START) + r'.*?' + re.escape(MARK_END),
                 lambda _: f'{MARK_START}\n\n{table}\n\n{MARK_END}', text, flags=re.S)
    print(table)
    for owner, why in held:
        print(f'보류  {owner}: {why}')
    try:
        inv = json.loads(gh('user/repository_invitations'))
        for i in inv:
            if i['repository']['name'] != REPO_NAME:
                continue
            print(f"받지 않은 초대  {i['repository']['full_name']} (id {i['id']})")
    except Exception as e:
        print(f'초대 목록을 읽지 못함: {e}')
    if not dry:
        OUT.write_text(new, encoding='utf-8')
        print(f'썼음: {OUT.name}')


if __name__ == '__main__':
    main()
