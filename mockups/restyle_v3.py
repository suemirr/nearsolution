"""v3: Asiana IDT homepage tone. Hanjin Dark Blue (RGB 5,20,105), top GNB + dropdown bar instead of side menu.
usage: restyle_v3.py <converted_dir> <out_dir> [zoom]"""
import re, sys, pathlib
src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
Z = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
INNER = round((1719 - 72) * Z)

NAVY, BLUE = '#051469', '#4A63D3'
FONT = "'Pretendard Variable', Pretendard, -apple-system, 'Malgun Gothic', sans-serif"
NUM = FONT + "; font-variant-numeric: tabular-nums; letter-spacing: -0.02em"

SPECIFIC = [
    ('border-top: 2px solid #16202B', f'border-top: 2px solid {NAVY}'),
    ('border-bottom: 1px solid #16202B', 'border-bottom: 1px solid #111111'),
    ('stroke="#D5DAD9"', 'stroke="#EEEEEE"'),
    ('background: #F4F5F2; color: #16202B; display: flex', 'background: #FFFFFF; color: #16202B; display: flex'),
]
COLORS = {
    '#16202B': '#111111', '#55616F': '#6B6B6B', '#D5DAD9': '#E5E5E5', '#0B6FA4': NAVY,
    '#B9C2CC': '#999999', '#4F93B1': '#8D9BE0', '#F2B705': '#F5A524', '#7C8791': '#B5B5B5',
    '#E4E8E6': '#EEEFF4', '#B3261E': '#D92D20', '#F4F5F2': '#F7F7F9',
    'hsl(200, 70%, 93%)': '#E9ECF8', 'hsl(200, 70%, 82%)': '#C6CDEE', 'hsl(200, 70%, 71%)': '#98A5E2',
    'hsl(200, 70%, 40%)': BLUE, 'hsl(200, 70%, 29%)': NAVY,
    '#C9DDE6': '#DDE2F5', '#E6EEF1': '#EEF0FA', '#D3E0E5': '#E3E7F7',
}
SIZE = {11: 12, 17: 16, 19: 18, 20: 18, 22: 24, 26: 24, 34: 32, 38: 40, 46: 40, 84: 56}

CSS = f"""<style>
@font-face{{font-family:'Pretendard Variable';src:url('assets/fonts/PretendardVariable.woff2') format('woff2-variations');font-weight:45 920;font-display:swap}}
body{{margin:0;min-height:1080px;background:#FFFFFF;font-family:{FONT};-webkit-font-smoothing:antialiased}}
#root{{display:block !important;min-height:0 !important}}
main{{zoom:{Z};max-width:1719px;margin:0 auto;padding:24px 36px 20px !important}}
main a{{color:{BLUE}}}
h1{{font-weight:700 !important;letter-spacing:-0.025em}}
h2{{font-weight:650 !important;letter-spacing:-0.015em}}
button{{border-radius:6px !important;cursor:pointer}}
.t{{border-collapse:separate;border-spacing:0;overflow:clip}}
.t tbody tr:last-child td,.t tbody tr:last-child th{{border-bottom:0}}
.t tbody tr:hover td,.t tbody tr:hover th{{background:#F7F7F9}}
svg text{{font-family:inherit}}
.gnb{{border-bottom:1px solid #E5E5E5;background:#FFFFFF}}
.gnb-in{{max-width:{INNER}px;margin:0 auto;height:72px;display:flex;align-items:center;gap:56px}}
.gnb .logo img{{display:block;height:26px;width:auto}}
.gnb-menu{{display:flex;gap:34px;font-size:18px}}
.gnb-menu a{{color:#A0A0A0;text-decoration:none;padding:24px 0;letter-spacing:-0.01em;white-space:nowrap}}
.gnb-menu a:hover{{color:#111111}}
.gnb-menu a.on{{color:{NAVY};font-weight:600;box-shadow:inset 0 -2px 0 {NAVY}}}
.gnb-right{{margin-left:auto;display:flex;align-items:center;gap:14px;font-size:14px;color:#6B6B6B;white-space:nowrap}}
.gnb-right .chip{{background:#111111;color:#FFFFFF;border-radius:6px;padding:6px 12px;font-weight:600}}
.lnb{{background:{NAVY};color:#FFFFFF}}
.lnb-in{{max-width:{INNER}px;margin:0 auto;height:52px;display:flex;align-items:stretch;border-left:1px solid rgba(255,255,255,0.18)}}
.lnb-home{{display:flex;align-items:center;padding:0 18px;color:#FFFFFF;border-right:1px solid rgba(255,255,255,0.18)}}
.lnb-home svg{{width:20px;height:20px}}
.lnb-dd{{position:relative;border-right:1px solid rgba(255,255,255,0.18)}}
.lnb-btn{{all:unset;box-sizing:border-box;height:100%;min-width:240px;padding:0 20px;display:flex;align-items:center;justify-content:space-between;gap:24px;font-size:16px;font-weight:500;color:#FFFFFF;cursor:pointer;border-radius:0 !important}}
.lnb-btn svg{{width:14px;height:14px;transition:transform .15s}}
.lnb-dd.on .lnb-btn{{background:{BLUE}}}
.lnb-dd:hover .lnb-btn svg,.lnb-dd:focus-within .lnb-btn svg{{transform:rotate(180deg)}}
.lnb-panel{{display:none;position:absolute;top:100%;left:0;right:0;margin:0;padding:10px 20px 14px;list-style:none;background:#FFFFFF;box-shadow:0 16px 36px rgba(5,20,105,0.16);z-index:20}}
.lnb-dd:hover .lnb-panel,.lnb-dd:focus-within .lnb-panel{{display:block}}
.lnb-panel li+li{{border-top:1px solid #E5E5E5}}
.lnb-panel a{{display:block;padding:12px 0;font-size:16px;color:#111111;text-decoration:none}}
.lnb-panel a:hover,.lnb-panel a.on{{color:{BLUE}}}
.lnb-note{{margin-left:auto;display:flex;align-items:center;font-size:13px;color:rgba(255,255,255,0.7)}}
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
CHEV = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 6 8 10.5 12.5 6" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
HOME = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M3 9.2 10 3l7 6.2V17h-4.6v-4.8H7.6V17H3Z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg>'

def first(href, kids): return href or kids[0][0]

def build_header(cur):
    g = next(m for m in MENU if m[1] == cur or any(k == cur for k, _ in m[2]))
    h = ['<header class="gnb"><div class="gnb-in"><a class="logo" href="Main.html"><img src="assets/img/asiana-idt-navy.svg" alt="아시아나IDT"></a><nav class="gnb-menu" aria-label="주 메뉴">']
    for label, href, kids in MENU:
        on = label == g[0]
        h.append(f'<a href="{first(href, kids)}"' + (' class="on" aria-current="true"' if on else '') + f'>{label}</a>')
    h.append('</nav><div class="gnb-right"><span>스마트 화물터미널 · 물류통계와 자원 관리</span><span class="chip">공사 운영자</span></div></div></header>')
    h.append(f'<div class="lnb"><div class="lnb-in"><a class="lnb-home" href="Main.html" aria-label="통합 현황으로">{HOME}</a>')
    h.append(f'<div class="lnb-dd{"" if g[2] else " on"}"><button class="lnb-btn" type="button" aria-haspopup="true"><span>{g[0]}</span>{CHEV}</button><ul class="lnb-panel">')
    for label, href, kids in MENU:
        h.append(f'<li><a href="{first(href, kids)}"' + (' class="on"' if label == g[0] else '') + f'>{label}</a></li>')
    h.append('</ul></div>')
    if g[2]:
        cl = dict(g[2])[cur]
        h.append(f'<div class="lnb-dd on"><button class="lnb-btn" type="button" aria-haspopup="true"><span>{cl}</span>{CHEV}</button><ul class="lnb-panel">')
        for k, kl in g[2]:
            h.append(f'<li><a href="{k}"' + (' class="on" aria-current="page"' if k == cur else '') + f'>{kl}</a></li>')
        h.append('</ul></div>')
    h.append('<span class="lnb-note">예시 데이터로 구성한 화면</span></div></div>')
    return ''.join(h)

def fix(t, name):
    t = re.sub(r'<link href="https://fonts.googleapis.com[^>]*>\s*', '', t)
    t = re.sub(r'<style>.*?</style>', lambda m: CSS, t, count=1, flags=re.S)
    t = t.replace("font-family: 'Barlow Condensed', 'IBM Plex Sans KR', sans-serif", 'font-family: ' + NUM)
    t = t.replace("font-family: 'IBM Plex Sans KR', 'Malgun Gothic', sans-serif", 'font-family: ' + FONT)
    t = re.sub(r'<aside .*?</aside>', '', t, count=1, flags=re.S)
    t = t.replace('<div id="root"', build_header(name) + '<div id="root"', 1)
    for a, b in SPECIFIC: t = t.replace(a, b)
    for a, b in COLORS.items(): t = re.sub(re.escape(a), b, t, flags=re.I)
    t = re.sub(r'font-size: (\d+)px', lambda m: f'font-size: {SIZE.get(int(m.group(1)), int(m.group(1)))}px', t)
    t = re.sub(r'border-radius: [23]px', 'border-radius: 6px', t)
    t = re.sub(r'(background: #FFFFFF; border: [12](?:\.5)?px solid #[0-9A-F]{6}; border-radius: )6px', r'\g<1>12px', t)
    return t

for f in [f for f in src.glob('*.html') if f.name != 'index.html']:
    (out / f.name).write_text(fix(f.read_text(encoding='utf-8'), f.name), encoding='utf-8')
print('ok', Z, INNER)
