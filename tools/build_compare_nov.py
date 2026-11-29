# -*- coding: utf-8 -*-
"""مقارنة أسابيع نوفمبر الأربعة (1 إلى 28 نوفمبر 2026) بنفس تصميم weeks-compare.html (أكتوبر).
ميتا من حساب 1079250665078725، وسناب من Ads Manager (f6673f28-…)، بتوقيت الرياض.
من الأسبوع الثالث الأرقام شاملة فندق دورميرا (بدأ 18 نوفمبر)."""
import os, re, json

D = os.path.dirname(__file__)
SRC = os.path.join(D, '..', 'public', 'files', 'decks', 'weeks-compare.html')
OUT = os.path.join(D, '..', 'public', 'files', 'decks', 'weeks-compare-nov.html')
CALLS = os.path.join(D, 'data_calls_nov.json')  # اختياري: أرقام المكالمات من هاتف

head = open(SRC, encoding='utf-8').read()
head = head[:head.find('<body')]
head = re.sub(r'<title>.*?</title>', '<title>ذا كابيتال سويتس · مقارنة أسابيع نوفمبر الأربعة</title>', head)

F = "font-family:'IBM Plex Sans Arabic', Tahoma, sans-serif"
A = "font-family:'Alexandria', Tahoma, sans-serif"
W = lambda s: '‫' + s + '‬'
FOOT = W('مقارنة الأسابيع الأربعة · 1 إلى 28 نوفمبر 2026')

# ---- الأرقام ----
WEEKS = ['الأول', 'الثاني', 'الثالث', 'الرابع']
RANGES = ['1 إلى 7', '8 إلى 14', '15 إلى 21', '22 إلى 28']
spend = [472.37, 1420.84, 1873.59, 2350.70]
impr = [76647, 218940, 269172, 303067]
meta = [85, 363, 375, 456]
meta_dor = [0, 0, 98, 198]
meta_cpr = [3.07, 2.18, 2.83, 2.93]
snap = [533, 1740, 2831, 2672]
snap_dor = [0, 0, 386, 580]
snap_cpr = [0.40, 0.36, 0.29, 0.38]

fmt = lambda v, d=0: f'{v:,.{d}f}'

def footer(n):
    return (f'<p style="position:absolute;right:128px;bottom:64px;width:900px;font-size:24px;color:#737D86;text-align:right">{FOOT}</p>'
            f'<p style="position:absolute;left:128px;bottom:64px;width:200px;font-size:24px;color:#737D86;text-align:left">{n:02d}</p>')

def title(kicker, h2, dark=False):
    kc = '#D4AE67' if dark else '#8C6A1E'
    hc = ';color:#F6F2E8' if dark else ''
    return (f'<div style="display:flex;flex-direction:column;gap:16px"><p style="font-size:28px;color:{kc};text-align:right">{kicker}</p>'
            f'<h2 style="{A};font-size:64px;font-weight:700;line-height:1.2;text-align:right{hc}">{W(h2)}</h2></div>')

def section(id_, body, dark=False, gap=36):
    bg, fg = ('#15202B', '#ECE8DE') if dark else ('#F2F3EF', '#15202B')
    return (f'<section dir="ltr" id="{id_}" data-transition="fade" style="background:{bg};color:{fg};{F};'
            f'padding:104px 128px 160px;display:flex;flex-direction:column;gap:{gap}px">{body}</section>')

def notes(t):
    return f'<aside>{t}</aside>'

def table(rows, total_label='الإجمالي', total_sub='4 أسابيع'):
    hdr = '<div style="display:flex;flex-direction:row-reverse;border-bottom:2px solid #15202B"><div style="flex:1.6;padding:20px 16px"></div>'
    for i, (w, r) in enumerate(zip(WEEKS, RANGES)):
        c = '#8C6A1E' if i == 3 else '#4A5560'
        hdr += (f'<div style="flex:1;padding:20px 16px;font-size:26px;font-weight:600;text-align:center;color:{c}">الأسبوع {w}'
                f'<br><span style="font-size:21px;font-weight:400">{W(r)}</span></div>')
    hdr += (f'<div style="flex:1;padding:20px 16px;font-size:26px;font-weight:600;text-align:center;color:#4A5560">{total_label}'
            f'<br><span style="font-size:21px;font-weight:400">{W(total_sub)}</span></div></div>')
    out = hdr
    for label, vals, tot in rows:
        out += (f'<div style="display:flex;flex-direction:row-reverse;border-bottom:1px solid #D8DCD4;align-items:center">'
                f'<div style="flex:1.6;padding:18px 16px;font-size:28px;font-weight:600;text-align:right">{label}</div>')
        for i, v in enumerate(vals):
            if i == 3:
                st = 'font-size:36px;font-weight:700;color:#15202B;background:#FFFFFF'
            else:
                st = 'font-size:32px;font-weight:600;color:#4A5560;background:transparent'
            out += f'<div style="flex:1;padding:18px 12px;{A};{st};text-align:center">{v}</div>'
        out += f'<div style="flex:1;padding:18px 12px;{A};font-size:32px;font-weight:600;text-align:center;color:#8C6A1E">{tot}</div></div>'
    return '<div style="display:flex;flex-direction:column">' + out + '</div>'

def bars(caption, vals, part, costs, unit, color, color2):
    mx = max(vals)
    out = (f'<div style="flex:1;display:flex;flex-direction:column;gap:20px;background:#1E2C39;border-radius:16px;padding:36px 36px 28px">'
           f'<p style="font-size:30px;color:#D4AE67;text-align:right">{caption}</p>'
           f'<div style="display:flex;flex-direction:row-reverse;gap:12px;align-items:flex-end;height:500px">')
    for i, v in enumerate(vals):
        h = round(380 * v / mx)
        hp = round(380 * part[i] / mx)
        stack = ''
        if hp:
            stack += f'<div style="width:96px;height:{hp}px;background:{color2};border-radius:8px 8px 0 0"></div>'
            stack += f'<div style="width:96px;height:{h-hp}px;background:{color}"></div>'
        else:
            stack += f'<div style="width:96px;height:{h}px;background:{color};border-radius:8px 8px 0 0"></div>'
        out += (f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:10px">'
                f'<p style="{A};font-size:38px;font-weight:700;color:#F6F2E8">{fmt(v)}</p>'
                f'<div style="display:flex;flex-direction:column">{stack}</div>'
                f'<p style="font-size:24px;color:#C9CFD4">{WEEKS[i]}</p>'
                f'<p style="font-size:22px;color:#9AA4AC">{unit} {costs[i]:.2f}</p></div>')
    return out + '</div></div>'

slides = []

# 1 · الغلاف
slides.append(f'''<section dir="ltr" id="cover" data-transition="fade" style="background:#15202B;color:#ECE8DE;{F};padding:128px;display:flex;flex-direction:column;justify-content:space-between;align-items:stretch">
<p style="font-size:28px;color:#D4AE67;text-align:right;letter-spacing:1px">ذا كابيتال سويتس · الحملات الإعلانية</p>
<div style="display:flex;flex-direction:column;gap:32px">
<h1 style="{A};font-size:120px;font-weight:700;line-height:1.15;text-align:right;color:#F6F2E8">مقارنة الأسابيع الأربعة</h1>
<div style="display:flex;flex-direction:row-reverse"><div style="width:160px;height:6px;background:#D4AE67"></div></div>
<p style="font-size:44px;line-height:1.4;text-align:right;color:#C9CFD4">{W('من 1 إلى 28 نوفمبر 2026')}</p>
</div>
<p style="font-size:24px;color:#9AA4AC;text-align:right">ميتا (إنستغرام وفيسبوك) وسناب شات</p>
{notes('مقارنة نتائج أسابيع نوفمبر الأربعة لحملات ذا كابيتال سويتس وفندق دورميرا على ميتا وسناب شات، من 1 إلى 28 نوفمبر، من التقارير الأسبوعية.')}
</section>''')

# 2 · الأرقام جنب بعض
rows = [
    ('الصرف (ريال)', [fmt(v, 2) for v in spend], fmt(sum(spend), 2)),
    ('مرات الظهور', [fmt(v) for v in impr], fmt(sum(impr))),
    ('محادثات واتساب من ميتا', [fmt(v) for v in meta], fmt(sum(meta))),
    ('تكلفة المحادثة في ميتا (ريال)', [f'{v:.2f}' for v in meta_cpr], '—'),
    ('ضغطات واتساب من سناب', [fmt(v) for v in snap], fmt(sum(snap))),
    ('تكلفة الضغطة في سناب (ريال)', [f'{v:.2f}' for v in snap_cpr], '—'),
]
slides.append(section('table',
    title('الأرقام جنب بعض', '1,279 محادثة و7,776 ضغطة في أربعة أسابيع') + table(rows) +
    f'<p style="font-size:24px;color:#737D86;text-align:right">{W("الأسبوع الأول: الحملات وقفت من ظهر 2 لعصر 7 نوفمبر بعد انتهاء ميزانية أكتوبر. من الأسبوع الثالث الأرقام شاملة دورميرا (من 18 نوفمبر).")}</p>' +
    footer(2) + notes(f'في أربعة أسابيع صرفنا {fmt(sum(spend),2)} ريال، وإعلاناتنا ظهرت {fmt(sum(impr))} مرة. ميتا جابت {fmt(sum(meta))} محادثة واتساب، وسناب جاب {fmt(sum(snap))} ضغطة. محادثات ميتا زادت كل أسبوع من 85 لـ456. الأسبوع الأول كان قصير لأن الحملات وقفت من 2 لـ7 نوفمبر، ومن الأسبوع الثالث دخلت دورميرا.')
))

# 3 · التطور
legend = (f'<div style="display:flex;flex-direction:row-reverse;gap:32px;align-items:center">'
          f'<div style="display:flex;flex-direction:row-reverse;gap:10px;align-items:center"><div style="width:22px;height:22px;background:#D4AE67;border-radius:4px"></div><p style="font-size:24px;color:#C9CFD4">العماير (ميتا)</p></div>'
          f'<div style="display:flex;flex-direction:row-reverse;gap:10px;align-items:center"><div style="width:22px;height:22px;background:#8FB3C9;border-radius:4px"></div><p style="font-size:24px;color:#C9CFD4">العماير (سناب)</p></div>'
          f'<div style="display:flex;flex-direction:row-reverse;gap:10px;align-items:center"><div style="width:22px;height:22px;background:#F6F2E8;border-radius:4px"></div><p style="font-size:24px;color:#C9CFD4">دورميرا</p></div></div>')
slides.append(section('growth',
    title('التطور', 'محادثات ميتا زادت كل أسبوع، ودورميرا زودت التواصل', dark=True) +
    '<div style="display:flex;flex-direction:row-reverse;gap:32px">' +
    bars('ميتا · محادثات واتساب', meta, meta_dor, meta_cpr, 'المحادثة بـ', '#D4AE67', '#F6F2E8') +
    bars('سناب شات · ضغطات واتساب', snap, snap_dor, snap_cpr, 'الضغطة بـ', '#8FB3C9', '#F6F2E8') + '</div>' + legend +
    footer(3) + notes('محادثات ميتا زادت من 85 في أول أسبوع لـ456 في الرابع، وضغطات سناب من 533 لـ2,672. الجزء الفاتح في الأعمدة هو دورميرا: 98 محادثة و386 ضغطة في الأسبوع الثالث، و198 محادثة و580 ضغطة في الرابع.'),
    dark=True, gap=28
))

# 4 · المكالمات (لو أرقام هاتف موجودة)
calls = json.load(open(CALLS, encoding='utf-8')) if os.path.exists(CALLS) else None
if calls:
    hdr = ['الإجمالي', 'مكتملة', 'فائتة', 'غير مكتملة*', 'أغلق قبل الرد', 'عملاء مختلفون']
    out = '<div style="display:flex;flex-direction:row-reverse;border-bottom:2px solid #15202B"><div style="flex:1.4;padding:18px 16px"></div>'
    for hh in hdr:
        out += f'<div style="flex:1;padding:18px 10px;font-size:25px;font-weight:600;text-align:center;color:#4A5560">{hh}</div>'
    out += '</div>'
    def crow(label, sub, r, total=False):
        bg = 'background:#E6E8E1;' if total else ''
        s = (f'<div style="display:flex;flex-direction:row-reverse;border-bottom:1px solid #D8DCD4;align-items:center;{bg}">'
             f'<div style="flex:1.4;padding:16px;font-size:27px;font-weight:600;text-align:right">{label}<br><span style="font-size:21px;font-weight:400;color:#737D86">{W(sub)}</span></div>')
        t = r['total']
        cells = [fmt(t), r['done'], r['missed'], r['ivr'], fmt(r['hung']), fmt(r['uniq']) if r.get('uniq') is not None else '—']
        for k, c in enumerate(cells):
            if k in (1, 2, 3):
                pct = round(100 * c / t) if t else 0
                c = f'{fmt(c)} <span style="font-size:22px;color:#737D86">{pct}%</span>'
            col = '#8C6A1E' if total else '#4A5560'
            s += f'<div style="flex:1;padding:16px 10px;{A};font-size:30px;font-weight:600;text-align:center;color:{col}">{c}</div>'
        return s + '</div>'
    for i, r in enumerate(calls['weeks']):
        out += crow('الأسبوع ' + WEEKS[i], RANGES[i], r)
    out += crow('المجموع', '4 أسابيع', calls['total'], total=True)
    slides.append(section('calls',
        title('المكالمات الواردة', calls['headline']) + '<div style="display:flex;flex-direction:column">' + out + '</div>' +
        f'<p style="font-size:24px;color:#737D86;text-align:right">{W(calls["footnote"])}</p>' +
        footer(4) + notes(calls['notes'])
    ))

# الخلاصة
n_meaning = len(slides) + 1
def mcard(n, h, p):
    return (f'<div style="flex:1;display:flex;flex-direction:column;gap:16px;background:#FFFFFF;border:1px solid #D8DCD4;border-radius:16px;padding:40px">'
            f'<p style="{A};font-size:48px;font-weight:700;color:#8C6A1E;text-align:right">{n}</p>'
            f'<h3 style="font-size:38px;font-weight:600;line-height:1.3;text-align:right">{h}</h3>'
            f'<p style="font-size:28px;line-height:1.55;color:#4A5560;text-align:right">{W(p)}</p></div>')
slides.append(section('meaning',
    title('الخلاصة', 'نوفمبر كبّر التواصل، ودورميرا بدأت قوية') +
    '<div style="display:flex;flex-direction:row-reverse;gap:24px;align-items:stretch">' +
    mcard('01', 'التواصل كبر', 'محادثات ميتا من 85 في أول أسبوع لـ456 في الرابع') +
    mcard('02', 'القيروان أرخص عمارة', 'أرخص ضغطة سناب في كل أسبوع اشتغلت فيه، من 0.18 لـ0.26 ريال') +
    mcard('03', 'دورميرا أضافت تواصل جديد', '296 محادثة و966 ضغطة من 18 نوفمبر') + '</div>' +
    f'<div style="display:flex;flex-direction:row-reverse;gap:24px;align-items:center;background:#15202B;border-radius:16px;padding:32px 44px">'
    f'<p style="font-size:26px;color:#D4AE67;text-align:right;white-space:nowrap">الميزانية</p>'
    f'<p style="font-size:30px;line-height:1.5;color:#F6F2E8;text-align:right">{W("صرف العماير لحد 28 نوفمبر: 4,678.85 من 7,000 ريال. ودورميرا صرفت 1,438.64 ريال من ميزانية التجربة 4,500.")}</p></div>' +
    footer(n_meaning) + notes('الخلاصة: التواصل كبر خلال نوفمبر، ومحادثات ميتا زادت كل أسبوع. القيروان كانت أرخص ضغطة سناب في كل أسبوع اشتغلت فيه. ودورميرا أضافت 296 محادثة و966 ضغطة من 18 نوفمبر. وبخصوص الميزانية: العماير صرفت 4,678.85 من 7,000 ريال لحد 28 نوفمبر، ودورميرا صرفت 1,438.64 من ميزانية التجربة 4,500.'),
    gap=44
))

n = len(slides)
body = '<body><div class="deck">' + ''.join(
    f'<div class="frame">{s}</div><div class="n">{i+1} / {n}</div>' for i, s in enumerate(slides)) + '</div>'
body += ('<script>function fit(){document.querySelectorAll(\'.frame\').forEach(function(f){var s=f.firstElementChild;'
         's.style.transform=\'scale(\'+(f.clientWidth/1920)+\')\'})}\n'
         'addEventListener(\'resize\',fit);fit();document.fonts&&document.fonts.ready.then(fit);</script></body></html>')
open(OUT, 'w', encoding='utf-8').write(head + body)
print('wrote', OUT, n, 'slides')
