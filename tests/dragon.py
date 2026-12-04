"""Ancient Dragon (Dec 2026, his high-detail art): the Fireball crosses the stage and hits like a punch (no fall), little when
blocked; Inferno Breath (he flies across the arena breathing fire down, comes back in from the other edge and lands where he
started) hits every opponent once wherever they stand (in front, behind, jumping) for 44 with a knockdown, a blocker takes a
quarter and stays up, and he ends on his starting spot.

  python3 tests/dragon.py
"""
import asyncio, json
from playwright.async_api import async_playwright
from _common import page_url

JS = """
(()=>{
  const {G,mkF,startRound,step}=__sim;
  const K=['left','right','up','down','punch','kick','special','block','super'];
  const inp=o=>{ const r={}; K.forEach(k=>r[k]=!!(o&&o[k])); return r; };
  const out={};
  function one(){ G.mode='play'; G.paused=false; G.multi=false;
    G.f=[mkF('dragon',0,false),mkF('becky',1,false)]; G.round=1; startRound(); G.phase='fight'; G.f.forEach(f=>f.netIn=inp()); }
  function ball(gap,block){
    one(); G.f[0].x=80; G.f[1].x=80+gap; G.f[0].dir=1; G.f[1].dir=-1; G.f[1].netIn=inp({block:!!block});
    G.f[0].netIn=inp({special:true}); step(); G.f[0].netIn=inp();
    let down=false; for(let i=0;i<120;i++){ step(); if(G.f[1].kd) down=true; }
    return {dmg:200-G.f[1].hp, down};
  }
  out.near=ball(90); out.far=ball(250); out.blocked=ball(90,true);
  function breath(mode,x1){
    one(); G.f[0].x=150; G.f[1].x=x1; G.f[0].dir=1; G.f[1].dir=x1>150?-1:1; G.f[0].meter=100;
    G.f[0].netIn=inp({super:true}); step(); G.f[0].netIn=inp(); G.f[0].dir=1;
    let down=false, jumpHit=false, wrapped=false, back=false, flyHp=200, minx=999, maxx=-999;
    for(let i=0;i<500;i++){
      G.f[1].netIn=inp(mode==='block'?{block:true}:mode==='jump'?{up:true}:mode==='punch'?{kick:i%2===0}:{});
      if(mode==='punch' && G.f[1].hp<200 && G.f[0].sup && G.f[0].sup.ph===2 && G.f[0].sup.k>40){ Object.assign(G.f[1],{kd:null,state:'idle',stun:0,onGround:true,y:G.f[0].y,vy:0,x:172,dir:-1,inv:0}); }   // up again at once, punching where the dragon's body stands
      const hp=G.f[1].hp; step(); if(G.f[1].kd) down=true; if(mode==='jump'&&G.f[1].hp<hp&&G.f[1].y<148) jumpHit=true;
      const s=G.f[0].sup; if(s&&s.rx!=null){ minx=Math.min(minx,s.rx); maxx=Math.max(maxx,s.rx); if(s.wrap) wrapped=true; if(s.ph===3) back=true; if(s.ph<4) flyHp=G.f[0].hp; }
      if(i>150 && !G.f[0].sup) break;
    }
    return {dmg:200-G.f[1].hp, down, jumpHit, wrapped, minx:Math.round(minx), maxx:Math.round(maxx), end:Math.round(G.f[0].x), self:200-G.f[0].hp, over:!G.f[0].sup, back, flyHurt:200-flyHp};
  }
  out.stand=breath('stand',230); out.behind=breath('stand',60); out.close=breath('stand',185); out.block=breath('block',230); out.jump=breath('jump',230);
  __sim.setupMulti(['dragon','becky','bmoney','imp'],[false,false,false,false],false);
  G.phase='fight'; G.f[0].x=300; G.f[1].x=380; G.f[2].x=560; G.f[3].x=120; G.f[0].dir=1;
  G.f.forEach(f=>{ f.netIn=inp(); f.inv=0; }); G.f[0].meter=100;
  G.f[0].netIn=inp({super:true}); step(); G.f[0].netIn=inp(); G.f[0].dir=1;
  for(let i=0;i<600;i++){ step(); if(i>150 && !G.f[0].sup) break; }
  out.multi=G.f.slice(1).map(f=>200-f.hp); out.multiEnd=Math.round(G.f[0].x);
  out.punch=breath('punch',170);
  return out;
})()
"""


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await (await b.new_context()).new_page()
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(page_url('sim.html')); await pg.wait_for_timeout(400); await pg.evaluate("__sim.setW(390)")
        r = await pg.evaluate(JS)
        print(json.dumps(r))
        m = r['multi']; st = r['stand']
        ok = {
            'fireball hits, no fall': r['near']['dmg'] >= 8 and not r['near']['down'],
            'fireball crosses the stage': r['far']['dmg'] >= 8,
            'fireball blocked: little': 0 <= r['blocked']['dmg'] <= 4,
            'breath: 44 and knocked down': st['dmg'] == 44 and st['down'] and st['self'] == 0,
            'breath: flies off and comes back around': st['wrapped'] and st['maxx'] > 390 and st['minx'] < 0,
            'breath: lands where he started': st['end'] == 150 and st['over'],
            'breath: the one behind him is hit too': r['behind']['dmg'] == 44,
            'breath: right next to him is hit too': r['close']['dmg'] == 44,
            'breath: blocker takes a quarter, stays up': 0 < r['block']['dmg'] <= 11 and not r['block']['down'],
            'breath: punching his start spot after the hit does not stop the flight': r['punch']['wrapped'] and r['punch']['back'] and r['punch']['flyHurt'] == 0,
            'breath catches a jumper': r['jump']['jumpHit'] and r['jump']['dmg'] >= 40,
            'free-for-all: everyone hit once': all(x == 44 for x in m),
            'free-for-all: lands where he started': r['multiEnd'] == 300,
        }
        for k, v in ok.items(): print(f'{k:42} {"ok" if v else "FAIL"}')
        print('errors', errs or 'none'); print('ALL OK' if all(ok.values()) and not errs else 'FAILED')
        await b.close()

asyncio.run(main())
