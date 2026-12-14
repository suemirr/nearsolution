"""Final: Asiana IDT tone (values read from asianaidt.com), left tree menu, card layout, compressed type scale.
usage: restyle_final.py <converted_dir> <out_dir>   then: node finalize.js <out_dir>"""
import re, sys, pathlib
src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)

NAVY, BLUE = '#051469', '#1E64DC'          # Hanjin Dark Blue (CI rule) / site "current" blue
INK, MUTED, LINE, BG = '#16181D', '#6B6F7B', '#E3E5EC', '#F4F5F7'
FONT = "'Pretendard Variable', Pretendard, 'Noto Sans KR', -apple-system, 'Malgun Gothic', sans-serif"
NUM = FONT + "; font-variant-numeric: tabular-nums; letter-spacing: -0.02em"

SPECIFIC = [
    ('border-top: 2px solid #16202B', f'border-top: 1px solid {LINE}'),
    ('border-bottom: 1px solid #16202B', 'border-bottom: 1px solid #C9CCD6'),
    ('border: 2px solid #16202B', f'border: 2px solid {NAVY}'),
    ('stroke="#D5DAD9"', 'stroke="#ECEEF3"'),
    ('background: #F4F5F2; color: #16202B; display: flex', f'background: {BG}; color: #16202B; display: flex'),
    ('color: #FFFFFF; background: #16202B; border: 1px solid #16202B', f'color: #FFFFFF; background: {NAVY}; border: 1px solid {NAVY}'),
]
COLORS = {
    '#16202B': INK, '#55616F': MUTED, '#D5DAD9': LINE, '#0B6FA4': NAVY,
    '#B9C2CC': '#9AA0AE', '#4F93B1': '#8FA3E3', '#F2B705': '#F5A524', '#7C8791': '#B4B8C4',
    '#E4E8E6': '#ECEEF3', '#B3261E': '#D92D20', '#F4F5F2': '#F7F8FA',
    'hsl(200, 70%, 93%)': '#EBEEF9', 'hsl(200, 70%, 82%)': '#CBD3F0', 'hsl(200, 70%, 71%)': '#9DABE3',
    'hsl(200, 70%, 40%)': '#3D57C4', 'hsl(200, 70%, 29%)': NAVY,
    '#C9DDE6': '#DDE3F6', '#E6EEF1': '#EEF1FA', '#D3E0E5': '#E4E8F7',
}
# source px -> final px. Smallest 13, largest 40 (was 11..84)
SIZE = {11: 13, 12: 13, 13: 13, 14: 14, 15: 15, 16: 15, 17: 16, 18: 16, 19: 17, 20: 17, 22: 20, 24: 22, 26: 22, 30: 24, 34: 28, 38: 32, 46: 32, 84: 40}

CSS = f"""<style>
@font-face{{font-family:'Pretendard Variable';src:url('assets/fonts/PretendardVariable.woff2') format('woff2-variations');font-weight:45 920;font-display:swap}}
body{{margin:0;background:{BG};-webkit-font-smoothing:antialiased}}
.side{{flex:0 0 220px;box-sizing:border-box;background:{NAVY};color:#FFFFFF;display:flex;flex-direction:column;padding:22px 0 18px}}
.side .brand{{padding:0 22px 18px;border-bottom:1px solid rgba(255,255,255,0.14)}}
.side .brand img{{display:block;width:150px;height:auto}}
.side .sys{{padding:16px 22px 14px}}
.side .sys b{{display:block;font-size:15px;font-weight:650;letter-spacing:-0.01em}}
.side .sys span{{display:block;font-size:13px;color:rgba(255,255,255,0.62);margin-top:2px}}
.nav{{display:flex;flex-direction:column;gap:2px;padding:0 12px}}
.nav-g{{display:flex;align-items:center;justify-content:space-between;padding:10px 12px;border-radius:6px;font-size:15px;font-weight:500;color:rgba(255,255,255,0.78);text-decoration:none}}
.nav-g:hover{{background:rgba(255,255,255,0.07);color:#FFFFFF}}
.nav-g svg{{width:14px;height:14px;flex:none;opacity:.6}}
.nav-g.open{{color:#FFFFFF;font-weight:650}}
.nav-g.open svg{{transform:rotate(90deg);opacity:1}}
.nav-g.on{{background:{BLUE};color:#FFFFFF;font-weight:650}}
.nav-sub{{display:flex;flex-direction:column;gap:1px;margin:2px 0 8px 23px;padding-left:10px;border-left:1px solid rgba(255,255,255,0.22)}}
.nav-s{{padding:7px 10px;border-radius:6px;font-size:14px;color:rgba(255,255,255,0.66);text-decoration:none}}
.nav-s:hover{{color:#FFFFFF;background:rgba(255,255,255,0.07)}}
.nav-s.on{{color:#FFFFFF;font-weight:600;background:{BLUE}}}
.side .foot{{margin-top:auto;padding:0 22px;font-size:13px;line-height:1.6;color:rgba(255,255,255,0.6)}}
main{{padding:22px 28px 22px !important;gap:14px !important}}
main a{{color:{BLUE}}}
h1{{font-weight:700 !important;letter-spacing:-0.025em}}
h2{{font-weight:650 !important;letter-spacing:-0.015em}}
button{{border-radius:5px !important;cursor:pointer;min-height:36px !important}}
main > div:nth-child(n+2){{display:flex;flex-wrap:wrap;gap:14px !important;padding-top:0 !important;border-top:0 !important}}
main > .kpi{{background:#FFFFFF;border:1px solid {LINE} !important;border-radius:10px;padding:16px 22px !important;gap:14px 0 !important}}
main > div.kpi:nth-child(n+2){{padding-top:16px !important}}
main > div:has(> section), main > section{{flex:1 1 auto}}
main section{{background:#FFFFFF;border:1px solid {LINE};border-radius:10px;padding:16px 20px 18px;box-sizing:border-box}}
main section section{{border:0;padding:0;border-radius:0}}
.t{{border-collapse:separate;border-spacing:0;overflow:clip}}
.t tbody tr:last-child td,.t tbody tr:last-child th{{border-bottom:0}}
.t tbody tr:hover td,.t tbody tr:hover th{{background:#F7F8FA}}
svg text{{font-family:inherit}}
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

def build_side(cur):
    h = ['<aside class="side"><div class="brand"><img src="assets/img/asiana-idt-white.svg" alt="아시아나IDT"></div>',
         '<div class="sys"><b>스마트 화물터미널</b><span>물류통계와 자원 관리</span></div><nav class="nav" aria-label="주 메뉴">']
    for label, href, kids in MENU:
        if not kids:
            on = href == cur
            h.append(f'<a class="nav-g{" on" if on else ""}" href="{href}"' + (' aria-current="page"' if on else '') + f'>{label}</a>')
            continue
        op = any(k == cur for k, _ in kids)
        h.append(f'<a class="nav-g{" open" if op else ""}" href="{kids[0][0]}" aria-expanded="{"true" if op else "false"}"><span>{label}</span>{CHEV}</a>')
        if op:
            h.append('<div class="nav-sub">')
            for k, kl in kids:
                on = k == cur
                h.append(f'<a class="nav-s{" on" if on else ""}" href="{k}"' + (' aria-current="page"' if on else '') + f'>{kl}</a>')
            h.append('</div>')
    h.append('</nav><div class="foot">공사 운영자<br>예시 데이터로 구성한 화면</div></aside>')
    return ''.join(h)

def fix(t, name):
    t = re.sub(r'<link href="https://fonts.googleapis.com[^>]*>\s*', '', t)
    t = re.sub(r'<style>.*?</style>', lambda m: CSS, t, count=1, flags=re.S)
    t = t.replace("font-family: 'Barlow Condensed', 'IBM Plex Sans KR', sans-serif", 'font-family: ' + NUM)
    t = t.replace("font-family: 'IBM Plex Sans KR', 'Malgun Gothic', sans-serif", 'font-family: ' + FONT)
    t = re.sub(r'<aside .*?</aside>', lambda m: build_side(name), t, count=1, flags=re.S)
    t = re.sub(r'<div style="([^"]*border-top: 2px solid #16202B)', r'<div class="kpi" style="\1', t)
    for a, b in SPECIFIC: t = t.replace(a, b)
    for a, b in COLORS.items(): t = re.sub(re.escape(a), b, t, flags=re.I)
    t = re.sub(r'font-size: (\d+)px', lambda m: f'font-size: {SIZE.get(int(m.group(1)), int(m.group(1)))}px', t)
    t = re.sub(r'border-radius: [23]px', 'border-radius: 5px', t)
    t = re.sub(r'(background: #FFFFFF; border: [12](?:\.5)?px solid #[0-9A-F]{6}; border-radius: )5px', r'\g<1>8px', t)
    return t

for f in [f for f in src.glob('*.html') if f.name != 'index.html']:
    (out / f.name).write_text(fix(f.read_text(encoding='utf-8'), f.name), encoding='utf-8')
print('ok')
