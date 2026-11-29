# -*- coding: utf-8 -*-
"""تقرير الحملات · الأسبوع الرابع من نوفمبر (22 إلى 28 نوفمبر 2026) بنفس تصميم weekly-nov.html.
الأرقام من ميتا (حساب 1079250665078725) وسناب (f6673f28-…، من Ads Manager) بتوقيت الرياض."""
import os, re

SRC = os.path.join(os.path.dirname(__file__), '..', 'public', 'files', 'decks', 'weekly-nov.html')
OUT = os.path.join(os.path.dirname(__file__), '..', 'public', 'files', 'decks', 'weekly-nov4.html')

head = open(SRC, encoding='utf-8').read()
head = head[:head.find('<body')]
head = re.sub(r'<title>.*?</title>', '<title>ذا كابيتال سويتس · تقرير الحملات · الأسبوع الرابع من نوفمبر</title>', head)

F = "font-family:'IBM Plex Sans Arabic', Tahoma, sans-serif"
A = "font-family:'Alexandria', Tahoma, sans-serif"
FOOT = '‫تقرير الحملات · 22 إلى 28 نوفمبر 2026‬'
W = lambda s: '‫' + s + '‬'

def footer(n, dark=False):
    return (f'<p style="position:absolute;right:128px;bottom:64px;width:900px;font-size:24px;color:#737D86;text-align:right">{FOOT}</p>'
            f'<p style="position:absolute;left:128px;bottom:64px;width:200px;font-size:24px;color:#737D86;text-align:left">{n:02d}</p>')

def title(kicker, h2, dark=False, size=72):
    kc = '#D4AE67' if dark else '#8C6A1E'
    hc = ';color:#F6F2E8' if dark else ''
    return (f'<div style="display:flex;flex-direction:column;gap:16px"><p style="font-size:28px;color:{kc};text-align:right">{kicker}</p>'
            f'<h2 style="{A};font-size:{size}px;font-weight:700;line-height:1.2;text-align:right{hc}">{W(h2)}</h2></div>')

def section(id_, body, dark=False, pad='128px 128px 160px', gap=56):
    bg, fg = ('#15202B', '#ECE8DE') if dark else ('#F2F3EF', '#15202B')
    return (f'<section dir="ltr" id="{id_}" style="background:{bg};color:{fg};{F};padding:{pad};'
            f'display:flex;flex-direction:column;gap:{gap}px">{body}</section>')

def kpi(num, label, dark=False):
    if dark:
        return (f'<div style="flex:1;display:flex;flex-direction:column;gap:12px;background:#15202B;border-radius:16px;padding:40px">'
                f'<p style="{A};font-size:84px;font-weight:700;line-height:1.1;text-align:right;color:#F6F2E8">{num}</p>'
                f'<p style="font-size:28px;line-height:1.45;color:#C9CFD4;text-align:right">{label}</p></div>')
    return (f'<div style="flex:1;display:flex;flex-direction:column;gap:12px;background:#FFFFFF;border:1px solid #D8DCD4;border-radius:16px;padding:40px">'
            f'<p style="{A};font-size:84px;font-weight:700;line-height:1.1;text-align:right;color:#15202B">{num}</p>'
            f'<p style="font-size:28px;line-height:1.45;color:#4A5560;text-align:right">{label}</p></div>')

def row(cells, label, total=False, sub=''):
    bg = 'background:#E6E8E1;' if total else ''
    st = (f"{A};font-size:32px;font-weight:700;color:#8C6A1E" if total else f"{A};font-size:30px;font-weight:600;color:#4A5560")
    lab = label + (f' <span style="font-size:21px;font-weight:400;color:#737D86">{sub}</span>' if sub else '')
    out = (f'<div style="display:flex;flex-direction:row-reverse;border-bottom:1px solid #D8DCD4;align-items:center;{bg}">'
           f'<div style="flex:1.5;padding:16px;font-size:28px;font-weight:600;text-align:right">{lab}</div>')
    for c in cells:
        out += f'<div style="flex:1;padding:16px 10px;{st};text-align:center;direction:ltr">{c}</div>'
    return out + '</div>'

def thead(cols):
    out = '<div style="display:flex;flex-direction:row-reverse;border-bottom:2px solid #15202B"><div style="flex:1.5;padding:20px 16px"></div>'
    for c, unit in cols:
        u = f'<br><span style="font-size:21px;font-weight:400">‫ريال‬</span>' if unit else ''
        out += f'<div style="flex:1;padding:20px 12px;font-size:26px;font-weight:600;text-align:center;color:#4A5560">{c}{u}</div>'
    return out + '</div>'

COLS = [('الصرف', 1), ('محادثات ميتا', 0), ('تكلفة المحادثة', 1), ('ضغطات سناب', 0), ('تكلفة الضغطة', 1)]

def card(n, h, p):
    return (f'<div style="flex:1;display:flex;flex-direction:column;gap:20px;background:#1E2C39;border-radius:16px;padding:40px">'
            f'<p style="{A};font-size:56px;font-weight:700;color:#D4AE67;text-align:right">{n}</p>'
            f'<h3 style="font-size:40px;font-weight:600;line-height:1.3;color:#F6F2E8;text-align:right">{h}</h3>'
            f'<p style="font-size:28px;line-height:1.55;color:#C9CFD4;text-align:right">{W(p)}</p></div>')

def step(h, p):
    return (f'<div style="display:flex;flex-direction:column;gap:10px;border-right:6px solid #D4AE67;padding:8px 32px 8px 0">'
            f'<h3 style="font-size:38px;font-weight:600;line-height:1.3;text-align:right">{h}</h3>'
            f'<p style="font-size:27px;line-height:1.5;color:#4A5560;text-align:right">{W(p)}</p></div>')

def notes(t):
    return f'<aside>{t}</aside>'

slides = []

slides = []

# 1 · الغلاف
slides.append(f"""<section dir="ltr" id="cover" style="background:#15202B;color:#ECE8DE;{F};padding:128px;display:flex;flex-direction:column;justify-content:space-between;align-items:stretch">
<p style="font-size:28px;color:#D4AE67;text-align:right;letter-spacing:1px">ذا كابيتال سويتس · الحملات الإعلانية</p>
<div style="display:flex;flex-direction:column;gap:32px"><h1 style="{A};font-size:112px;font-weight:700;line-height:1.15;text-align:right;color:#F6F2E8">تقرير الحملات</h1>
<div style="display:flex;flex-direction:row-reverse"><div style="width:160px;height:6px;background:#D4AE67"></div></div>
<p style="font-size:44px;line-height:1.4;text-align:right;color:#C9CFD4">{W('الأسبوع الرابع من نوفمبر · من 22 إلى 28 نوفمبر 2026')}</p></div>
<p style="font-size:24px;color:#9AA4AC;text-align:right">ميتا (إنستغرام وفيسبوك) وسناب شات</p>{notes('تقرير الأسبوع الرابع من نوفمبر لحملات ذا كابيتال سويتس وفندق دورميرا على ميتا وسناب شات، من 22 إلى 28 نوفمبر.')}</section>""")

# 2 · الملخص
slides.append(section('summary',
    title('الملخص', '456 محادثة و2,672 ضغطة في أسبوع') +
    '<div style="display:flex;flex-direction:row-reverse;gap:24px;align-items:stretch">' +
    kpi('456', 'محادثة واتساب من ميتا، المحادثة بـ2.93 ريال') +
    kpi('2,672', 'ضغطة واتساب من سناب، الضغطة بـ0.38 ريال') +
    kpi('303,067', 'مرة ظهرت فيها إعلاناتنا في المنصتين') +
    kpi('2,350.70', 'ريال إجمالي الصرف على المنصتين', dark=True) + '</div>' +
    f'<div style="display:flex;flex-direction:row-reverse;gap:48px;border-top:1px solid #D8DCD4;padding:28px 0 0"><p style="font-size:30px;text-align:right">{W("شامل العماير ودورميرا. محادثات ميتا زادت من 375 الأسبوع اللي فات لـ456")}</p></div>' +
    footer(2) + notes('في الأسبوع الرابع من نوفمبر صرفنا 2,350.70 ريال على العماير ودورميرا. ميتا جابت 456 محادثة واتساب بتكلفة 2.93 ريال، أكتر من 375 محادثة الأسبوع اللي فات. وسناب جاب 2,672 ضغطة بتكلفة 0.38 ريال.')
))

# 3 · حسب العمارة والفندق
slides.append(section('table',
    title('حسب العمارة والفندق', 'القيروان أرخص ضغطة سناب للأسبوع التاني', size=64) +
    '<div style="display:flex;flex-direction:column">' + thead(COLS) +
    row(['734.96', '121', '3.47', '570', '0.55'], 'الرمال') +
    row(['633.50', '137', '2.30', '1,522', '0.21'], 'القيروان') +
    row(['982.24', '198', '3.04', '580', '0.66'], 'دورميرا') +
    row(['2,350.70', '456', '2.93', '2,672', '0.38'], 'الإجمالي', total=True) + '</div>' +
    f'<p style="font-size:24px;color:#737D86;text-align:right">{W("حملة الملز لسه متوقفة على المنصتين. تفاصيل دورميرا في الشريحة 5.")}</p>' +
    footer(3) + notes('القيروان جابت 137 محادثة بتكلفة 2.30 و1,522 ضغطة بتكلفة 0.21، وده أرخص ضغطة سناب. الرمال جابت 121 محادثة بتكلفة 3.47 و570 ضغطة. ودورميرا جابت 198 محادثة و580 ضغطة.'),
    pad='104px 128px 160px', gap=36
))

# 4 · ما تعلمناه
slides.append(section('learned',
    title('ما تعلمناه', 'ثلاث ملاحظات من الأسبوع الرابع', dark=True) +
    '<div style="display:flex;flex-direction:row-reverse;gap:24px;align-items:stretch">' +
    card('01', 'محادثات أكتر', '456 محادثة من ميتا، مقابل 375 الأسبوع اللي فات') +
    card('02', 'الرمال أحسن في ميتا', 'المحادثة نزلت لـ3.47 ريال من 3.78، وجابت 121 محادثة مقابل 111') +
    card('03', 'الشهري في دورميرا الأرخص للأسبوع التاني', '149 محادثة بـ1.91 ريال، أرخص محادثة في الأسبوع') + '</div>' +
    footer(4, dark=True) + notes('محادثات ميتا زادت للأسبوع ده. الرمال تحسنت في ميتا ونزلت تكلفة المحادثة. والإقامة الشهرية في دورميرا فضلت الأرخص للأسبوع التاني.'),
    dark=True
))

# 5 · دورميرا
slides.append(section('dormira',
    title('فندق دورميرا · أول أسبوع كامل', 'الشهري الأرخص، والتركيز دلوقتي على اليومي', size=64) +
    '<div style="display:flex;flex-direction:column">' + thead(COLS) +
    row(['459.98', '149', '1.91', '255', '0.69'], 'شهري') +
    row(['280.50', '17', '4.44', '325', '0.63'], 'يومي') +
    row(['241.76', '32', '7.55', '—', '—'], 'رحلات العمل', sub='إقامة يومية · ميتا بس') +
    row(['982.24', '198', '3.04', '580', '0.66'], 'الإجمالي', total=True) + '</div>' +
    f'<p style="font-size:24px;color:#737D86;text-align:right">{W("رحلات العمل إعلانات للإقامة اليومية موجهة لرجال الأعمال. من 28 نوفمبر: الشهري متوقف في ميتا، وميزانية اليومي في ميتا زادت لـ70 ريال.")}</p>' +
    footer(5) + notes('أول أسبوع كامل لدورميرا. الشهري جاب 149 محادثة بتكلفة 1.91 و255 ضغطة سناب. اليومي جاب 17 محادثة و325 ضغطة. ورحلات العمل، وهي جزء من الإقامة اليومية، جابت 32 محادثة بتكلفة 7.55. من 28 نوفمبر وقفنا الشهري في ميتا وزودنا اليومي.'),
    pad='104px 128px 160px', gap=36
))

# 6 · الأسبوع القادم
right = (f'<div style="flex:1;display:flex;flex-direction:column;gap:18px;background:#15202B;border-radius:16px;padding:44px">'
         f'<p style="font-size:26px;color:#D4AE67;text-align:right">الصرف اليومي الحالي</p>'
         f'<h3 style="{A};font-size:44px;font-weight:700;color:#F6F2E8;text-align:right">{W("340.50 ريال يومياً")}</h3>'
         f'<p style="font-size:28px;line-height:1.55;color:#C9CFD4;text-align:right">{W("الرمال 105 ريال (ميتا 60 · سناب 45)")}</p>'
         f'<p style="font-size:28px;line-height:1.55;color:#C9CFD4;text-align:right">{W("القيروان 90.50 ريال (ميتا 45 · سناب 45.50)")}</p>'
         f'<p style="font-size:28px;line-height:1.55;color:#C9CFD4;text-align:right">{W("الملز متوقفة")}</p>'
         f'<p style="font-size:28px;line-height:1.55;color:#C9CFD4;text-align:right">{W("دورميرا 145 ريال (ميتا 95 · سناب 50)")}</p>'
         f'<p style="font-size:24px;line-height:1.55;color:#9AA4AC;text-align:right;border-top:1px solid #2E3D4B;padding-top:16px">{W("صرف العماير في نوفمبر لحد 28: 4,678.85 من 7,000 ريال")}</p></div>')
slides.append(section('next',
    title('الأسبوع القادم', 'نثبّت العماير ونركّز دورميرا على اليومي') +
    '<div style="display:flex;flex-direction:row-reverse;gap:64px;align-items:stretch"><div style="flex:1.25;display:flex;flex-direction:column;gap:36px">' +
    step('الرمال والقيروان زي ما هم', 'الأداء ثابت، فمش هنغيّر حاجة') +
    step('دورميرا: الإقامة اليومية', 'زودنا ميزانية اليومي في ميتا لـ70 ريال، ونتابع تكلفة المحادثة خلال الأسبوع') + '</div>' + right + '</div>' +
    footer(6) + notes('الأسبوع القادم نسيب الرمال والقيروان زي ما هم، ونركّز دورميرا على الإقامة اليومية بعد ما زودنا ميزانيتها. الصرف اليومي الحالي 340.50 ريال: العماير 195.50، ودورميرا 145.')
))

n = len(slides)
body = '<body><div class="deck">' + ''.join(
    f'<div class="frame">{s}</div><div class="n">{i+1} / {n}</div>' for i, s in enumerate(slides)) + '</div>'
body += ('<script>function fit(){document.querySelectorAll(\'.frame\').forEach(function(f){var s=f.firstElementChild;'
         's.style.transform=\'scale(\'+(f.clientWidth/1920)+\')\'})}\n'
         'addEventListener(\'resize\',fit);fit();document.fonts&&document.fonts.ready.then(fit);</script></body></html>')
open(OUT, 'w', encoding='utf-8').write(head + body)
print('wrote', OUT)
