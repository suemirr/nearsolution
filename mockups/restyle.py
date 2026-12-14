"""Restyle converted mockup screens: tokens, type scale, fonts. Input dir -> output dir."""
import re, sys, pathlib
src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)

FONT = "'Pretendard Variable', Pretendard, -apple-system, 'Malgun Gothic', sans-serif"
NUM = FONT + "; font-variant-numeric: tabular-nums; letter-spacing: -0.02em"

# specific replacements first (order matters)
SPECIFIC = [
    ('box-shadow: inset 4px 0 0 #F2B705', 'background: rgba(255,255,255,0.08); box-shadow: inset 3px 0 0 #60A5FA'),
    ('box-shadow: inset 4px 0 0 #16202B', 'box-shadow: none'),
    ('border-top: 2px solid #16202B', 'border-top: 1px solid #E2E8F0'),
    ('border-bottom: 1px solid #16202B', 'border-bottom: 1px solid #CBD5E1'),
    ('stroke="#D5DAD9"', 'stroke="#EEF1F5"'),
    ('background: #F4F5F2; color: #16202B; display: flex', 'background: #FFFFFF; color: #16202B; display: flex'),
]
COLORS = {
    '#16202B': '#0F172A', '#55616F': '#64748B', '#D5DAD9': '#E2E8F0', '#0B6FA4': '#2563EB',
    '#B9C2CC': '#94A3B8', '#4F93B1': '#93B4F5', '#F2B705': '#F59E0B', '#7C8791': '#A3AEBD',
    '#E4E8E6': '#EEF2F7', '#B3261E': '#DC2626', '#F4F5F2': '#F8FAFC',
    'hsl(200, 70%, 93%)': '#DBEAFE', 'hsl(200, 70%, 82%)': '#BFDBFE', 'hsl(200, 70%, 71%)': '#93C5FD',
    'hsl(200, 70%, 40%)': '#3B82F6', 'hsl(200, 70%, 29%)': '#1D4ED8',
    '#C9DDE6': '#DBEAFE', '#E6EEF1': '#EFF6FF', '#D3E0E5': '#E0EAFE',
}
SIZE = {11: 12, 17: 16, 19: 18, 20: 18, 22: 24, 26: 24, 34: 32, 38: 40, 46: 40, 84: 56}

CSS = """<style>
@font-face{font-family:'Pretendard Variable';src:url('assets/fonts/PretendardVariable.woff2') format('woff2-variations');font-weight:45 920;font-display:swap}
body{margin:0;-webkit-font-smoothing:antialiased}
a{color:#94A3B8}a:hover{color:#FFFFFF}
main a{color:#2563EB}
.brand{padding:2px 20px 18px;margin-bottom:-4px;border-bottom:1px solid rgba(148,163,184,0.18)}.brand img{display:block;width:148px;height:auto}
.nav{display:flex;flex-direction:column;gap:2px;padding:0 12px}
.nav-g{display:flex;align-items:center;justify-content:space-between;padding:10px 12px;border-radius:8px;font-size:15px;font-weight:500;color:#CBD5E1;text-decoration:none}
.nav-g:hover{background:rgba(255,255,255,0.05);color:#FFFFFF}
.nav-g svg{width:14px;height:14px;flex:none;opacity:.55;transition:transform .15s}
.nav-g.open{color:#FFFFFF;font-weight:650}
.nav-g.open svg{transform:rotate(90deg);opacity:.9}
.nav-g.on{background:rgba(96,165,250,0.16);color:#FFFFFF;font-weight:650}
.nav-sub{display:flex;flex-direction:column;margin:2px 0 8px 23px;padding-left:12px;border-left:1px solid rgba(148,163,184,0.28)}
.nav-s{position:relative;padding:7px 10px;border-radius:6px;font-size:14px;color:#94A3B8;text-decoration:none}
.nav-s:hover{color:#FFFFFF;background:rgba(255,255,255,0.05)}
.nav-s.on{color:#FFFFFF;font-weight:600;background:rgba(96,165,250,0.16)}
.nav-s.on::before{content:'';position:absolute;left:-13px;top:6px;bottom:6px;width:2px;border-radius:2px;background:#60A5FA}
h1{font-weight:700 !important;letter-spacing:-0.025em}
h2{font-weight:650 !important;letter-spacing:-0.015em}
button{border-radius:6px !important;cursor:pointer}
.t{border-collapse:separate;border-spacing:0;overflow:clip}
.t tbody tr:last-child td,.t tbody tr:last-child th{border-bottom:0}
.t tbody tr:hover td,.t tbody tr:hover th{background:#F8FAFC}
svg text{font-family:inherit}
</style>"""

MENU = [
    ('통합 현황', 'Main.html', []),
    ('추적 · 통계', None, [('S02-TP-Tracking.html','화물 추적'),('S03-Event-Alerting.html','알림'),('S04-Statistics.html','통계 리포트'),('S05-Bottleneck.html','병목 분석'),('S06-KPI-Baseline.html','운영 KPI'),('S07-3D-Scan.html','3D 스캔')]),
    ('수요예측', None, [('S08-Demand-Forecast.html','물동량 예측'),('S09-Congestion.html','혼잡도'),('S10-Model-Accuracy.html','모델 운영')]),
    ('예지보전', None, [('S11-Equipment-Status.html','설비 가동'),('S12-Failure-RUL.html','잔여수명'),('S13-MTBF.html','정지 이력')]),
    ('안전', None, [('S14-Safety.html','안전 현황'),('S15-Incident.html','사고 통계')]),
    ('정산', 'S16-Settlement.html', []),
    ('ULD', None, [('S17-ULD-Stock.html','재고'),('S18-ULD-Aging.html','보관 일수')]),
    ('생산성', None, [('S19-Productivity.html','생산성'),('S20-Resource-Plan.html','필요 자원')]),
]
CHEV = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M6 3.5 10.5 8 6 12.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def build_nav(cur):
    h = ['<nav class="nav" aria-label="주 메뉴">']
    for label, href, kids in MENU:
        if not kids:
            on = ' on' if href == cur else ''
            h.append(f'<a class="nav-g{on}" href="{href}"' + (' aria-current="page"' if on else '') + f'>{label}</a>')
            continue
        open_ = any(k == cur for k, _ in kids)
        h.append(f'<a class="nav-g{" open" if open_ else ""}" href="{kids[0][0]}"' + (' aria-expanded="true"' if open_ else ' aria-expanded="false"') + f'><span>{label}</span>{CHEV}</a>')
        if open_:
            h.append('<div class="nav-sub">')
            for k, kl in kids:
                on = ' on' if k == cur else ''
                h.append(f'<a class="nav-s{on}" href="{k}"' + (' aria-current="page"' if on else '') + f'>{kl}</a>')
            h.append('</div>')
    h.append('</nav>')
    return ''.join(h)

def fix(t, name=''):
    t = re.sub(r'<nav aria-label="주 메뉴".*?</nav>', lambda m: build_nav(name), t, count=1, flags=re.S)
    t = re.sub(r'<link href="https://fonts.googleapis.com[^>]*>\s*', '', t)
    t = re.sub(r'<style>.*?</style>', CSS, t, count=1, flags=re.S)
    t = t.replace("font-family: 'Barlow Condensed', 'IBM Plex Sans KR', sans-serif", 'font-family: ' + NUM)
    t = t.replace("font-family: 'IBM Plex Sans KR', 'Malgun Gothic', sans-serif", 'font-family: ' + FONT)
    t = re.sub(r'(<aside [^>]*>)', r'\1<div class="brand"><img src="assets/img/asiana-idt-white.png" alt="아시아나IDT"></div>', t, count=1)
    for a, b in SPECIFIC: t = t.replace(a, b)
    for a, b in COLORS.items(): t = re.sub(re.escape(a), b, t, flags=re.I)
    t = re.sub(r'font-size: (\d+)px', lambda m: f'font-size: {SIZE.get(int(m.group(1)), int(m.group(1)))}px', t)
    t = re.sub(r'border-radius: [23]px', 'border-radius: 6px', t)
    # cards: white boxes with border get a softer radius
    t = re.sub(r'(background: #FFFFFF; border: [12](?:\.5)?px solid #[0-9A-F]{6}; border-radius: )6px', r'\g<1>10px', t)
    return t

for f in [f for f in src.glob('*.html') if f.name != 'index.html']:
    (out / f.name).write_text(fix(f.read_text(encoding='utf-8'), f.name), encoding='utf-8')
print('ok')
