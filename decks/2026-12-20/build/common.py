import os, subprocess, datetime
SOP_JA = '契約内容とそれに基づく Site SOP に従う'
DEC = '指導教育責任者の決定（2026年12月12日）'
DEC14 = '指導教育責任者の決定（2026年12月14日）'
LOGO = '/_blob/0'
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
NAMES = {1:'基本原則', 2:'警備業法', 3:'権限と限界', 4:'通報と現場保存', 5:'出入管理',
         6:'巡回', 7:'不審者・不審物', 8:'警報装置その他の機器', 9:'コーポレートセキュリティ',
         10:'De-escalation', 11:'総合TTXと確認テスト'}
def out(d):
    name = f'{d.n:02d}_{d.n}限_{NAMES[d.n]}'
    src = os.path.join(ROOT, 'src', name)
    now = datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')
    ids = d.write(src, os.path.join(HERE, 'deck.css'), now)
    os.replace(os.path.join(src, 'project', 'deck.json'), os.path.join(src, 'deck.json'))
    os.replace(os.path.join(src, 'project', 'deck.css'), os.path.join(src, 'deck.css'))
    if os.path.isdir(os.path.join(src, 'slides')): subprocess.run(['rm', '-rf', os.path.join(src, 'slides')])
    os.replace(os.path.join(src, 'project', 'slides'), os.path.join(src, 'slides')); os.rmdir(os.path.join(src, 'project'))
    pptx = os.path.join(ROOT, 'pptx', name + '.pptx')
    r = subprocess.run(['node', os.path.join(HERE, 'html2pptx.js'), src, pptx, os.path.join(ROOT, '..', '..', 'assets', 'logo.png')], cwd=HERE, capture_output=True, text=True)
    print(len(ids), 'slides ->', pptx); print(r.stdout[-600:], r.stderr[-600:])
