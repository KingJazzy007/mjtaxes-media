import asyncio, sys
sys.path.insert(0,'/home/claude/reel_v2')
sys.path.insert(0,'/home/claude/carousel_corp')
from engine import ICONS, MARK
from playwright.async_api import async_playwright
NAVY="#0B2A5B"; NAVY2="#123A7A"; RED="#E63946"; GOLD="#FFC23D"
src=open('/home/claude/carousel_corp/make.py').read()
CSS=src.split('CSS=f"""')[1].split('"""')[0]
CSS=eval('f"""'+CSS+'"""')
CSS+=f""".cal{{width:170px;border-radius:30px;overflow:hidden;background:#fff;box-shadow:0 20px 40px rgba(0,0,0,.3);text-align:center}}.cal .m{{background:{RED};color:#fff;font-size:34px;font-weight:800;padding:10px 0;letter-spacing:3px}}.cal .d{{color:{NAVY};font-size:96px;font-weight:800;line-height:1.15}}
.two{{display:flex;gap:26px;margin-top:40px}}.two .glass{{flex:1;padding:30px 30px}}.two h3{{font-size:40px;font-weight:800;margin-bottom:14px}}.two li{{font-size:31px;margin:10px 0;padding-left:42px}}
.date{{display:flex;justify-content:space-between;align-items:center;font-size:38px;font-weight:600;padding:22px 0;border-bottom:2px solid rgba(255,255,255,.12)}}.date:last-child{{border:none}}.date b{{color:{GOLD};font-weight:800}}
.cta{{background:#fff;color:{NAVY};border-radius:32px;padding:36px 42px;margin-top:46px;font-size:46px;font-weight:800;line-height:1.5}}"""
def icon(n): return f"<div class='icon'><svg viewBox='0 0 128 128'>{ICONS[n]}</svg></div>"
def page(inner,n,N):
    return f"""<html><head><style>{CSS}</style></head><body><div class='grid'></div><div class='ring'></div>
<div class='wrap' style='top:110px'>{inner}</div>
<div class='foot'><span><img src='{MARK}'>@mjtaxes</span><span>{n}/{N} {'→' if n<N else ''}</span></div></body></html>"""
S=[
f"""<div class='k'>SAVE THIS FOR TAX SEASON</div>
<h1 style='font-size:100px;margin-top:26px'>Your <span class='g'>2026 tax return</span> checklist</h1>
<p class='b'>CRA already gets a copy of your slips. Miss one, and they can reassess you later, with interest.</p>
<div class='glass' style='margin-top:40px;font-size:38px;font-weight:600;line-height:1.5'>Have these ready and your return is done <span class='g'>faster</span>, with <span class='g'>nothing missed</span>.</div>
<div style='margin-top:46px'><span class='tag'>Swipe →</span></div>""",
f"""{icon('doc')}<div class='k' style='margin-top:40px'>01 · INCOME SLIPS</div>
<h1 style='font-size:80px;margin-top:20px'>Every slip <span class='g'>you received</span></h1>
<ul><li class='ok'>T4 from every job (even a short one)</li><li class='ok'>T4E for EI, T4A for other income or scholarships</li><li class='ok'>T5 / T3 for bank interest and investments</li><li class='ok'>T5008 if you sold shares or other investments</li><li class='ok'>RL-1 / RL slips if you worked in Quebec</li></ul>
<p class='b' style='font-size:34px'>Most slips arrive by the <span class='g'>end of February</span>.</p>""",
f"""{icon('car')}<div class='k' style='margin-top:40px'>02 · SELF-EMPLOYED, UBER &amp; DELIVERY</div>
<h1 style='font-size:78px;margin-top:20px'>Your <span class='g'>business records</span></h1>
<ul><li class='ok'>Total income (Uber/Lyft/DoorDash annual tax summary)</li><li class='ok'>Receipts for every business expense</li><li class='ok'>Kilometre log: business vs personal driving</li><li class='ok'>Phone, insurance, gas and repair bills</li><li class='ok'>GST/HST number and amounts, if registered</li></ul>""",
f"""{icon('coin')}<div class='k' style='margin-top:40px'>03 · DEDUCTIONS &amp; CREDITS</div>
<h1 style='font-size:80px;margin-top:20px'>Receipts that <span class='g'>cut your tax</span></h1>
<ul><li class='ok'>RRSP and FHSA contribution slips</li><li class='ok'>T2202 tuition slip (students)</li><li class='ok'>Childcare and daycare receipts</li><li class='ok'>Medical, dental and prescription receipts</li><li class='ok'>Donation receipts</li><li class='ok'>Moving costs, if you moved 40 km+ closer for work or school</li></ul>""",
f"""{icon('house')}<div class='k' style='margin-top:40px'>04 · WHERE YOU LIVE</div>
<h1 style='font-size:80px;margin-top:20px'>Rent or <span class='g'>property tax</span></h1>
<p class='b'>In Ontario, the rent or property tax you paid can get you money back through the <span class='g'>Ontario Trillium Benefit</span>.</p>
<ul><li class='ok'>Total rent paid in 2026 (or property tax bill)</li><li class='ok'>Address and landlord name</li><li class='ok'>Moved during the year? Both addresses and dates</li></ul>""",
f"""{icon('cap')}<div class='k' style='margin-top:40px'>05 · NEW TO CANADA?</div>
<h1 style='font-size:80px;margin-top:20px'>A few <span class='g'>extra details</span></h1>
<ul><li class='ok'>SIN and the date you arrived in Canada</li><li class='ok'>Income earned before you arrived (outside Canada)</li><li class='ok'>Marital status and spouse's income</li><li class='ok'>Bank details for direct deposit</li></ul>
<p class='b' style='font-size:34px'>Filing every year keeps benefits like the <span class='g'>Canada Groceries &amp; Essentials Benefit</span> coming.</p>""",
f"""{icon('alert')}<div class='k' style='margin-top:40px'>DATES TO REMEMBER</div>
<h1 style='font-size:76px;margin-top:20px'>2026 tax year</h1>
<div class='glass' style='margin-top:36px;padding:16px 40px'>
<div class='date'><span>Last day for 2026 RRSP</span><b>March 1, 2027</b></div>
<div class='date'><span>File &amp; pay (most people)</span><b>April 30, 2027</b></div>
<div class='date'><span>File (self-employed)</span><b>June 15, 2027</b></div></div>
<div class='fine' style='font-size:24px'>Self-employed: any tax owing is still due April 30, 2027. Interest starts after that.</div>""",
f"""<div class='k'>LET US DO IT FOR YOU</div>
<h1 style='font-size:92px;margin-top:24px'>Send your slips. <span class='g'>We file it.</span></h1>
<p class='b'>Snap photos of your documents and send them on WhatsApp. Personal tax returns from <span class='g'>$49</span>, students from <span class='g'>$30</span>.</p>
<div class='cta'>💬 WhatsApp: +1 (289) 274-3250</div>
<p class='b' style='font-size:32px'>We speak English, Urdu, Hindi &amp; Punjabi</p>
<div class='fine'>General information only. Your situation may differ.</div>""",
]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,s in enumerate(S):
            await pg.set_content(page(s,i+1,len(S))); await pg.wait_for_timeout(400)
            await pg.screenshot(path=f'slide{i+1}.jpg',type='jpeg',quality=93)
        await b.close()
asyncio.run(main())
