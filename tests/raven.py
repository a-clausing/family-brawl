"""Raven Boy & Shadow Pup (Nov 28 2026, spec art/specs/raven-pup-spec.txt).
Shadow Rush: the pup bites every opponent in his path once with a punch-like flinch (no fall), can be jumped but not blocked,
misses past its range, then runs home; if Raven is hit while the pup is out, the pup is back at his side at once.
From Above: 1 VS 1 = two impacts on the opponent adding up to SUPER_DMG (the second knocks down), a jumper is still caught;
free-for-all = Raven hits the closest opponent, the pup the second closest, the third is untouched; if the target is knocked
out by the first hit the pup still finishes and the two land back where they started.

  python3 tests/raven.py
"""
import asyncio, json
from playwright.async_api import async_playwright
from _common import page_url

JS = """
(()=>{
  const {G,mkF,startRound,step}=__sim;
  const K=['left','right','up','down','punch','kick','special','block','super'];
  const inp=o=>{ const r={}; K.forEach(k=>r[k]=!!(o&&o[k])); return r; };
  const pupOut=()=>G.proj.some(p=>p.type==='pup');
  const out={};
  function one(opp){ G.mode='play'; G.paused=false; G.multi=false;
    G.f=[mkF('raven',0,false),mkF(opp||'becky',1,false)]; G.round=1; startRound(); G.phase='fight'; G.f.forEach(f=>f.netIn=inp()); }
  function rush(gap,mode){
    one(); G.f[0].x=60; G.f[1].x=60+gap; G.f[0].dir=1; G.f[1].dir=-1;
    G.f[0].netIn=inp({special:true}); step(); G.f[0].netIn=inp();
    let fell=false, out=0, alone=0, jumped=false;
    for(let i=0;i<160;i++){
      const p=G.proj.find(p=>p.type==='pup');
      let o={};
      if(mode==='block') o={block:true};
      if(mode==='jump' && p && !p.back && G.f[1].x-p.x<60 && G.f[1].onGround && !jumped){ o={up:true}; jumped=true; }
      G.f[1].netIn=inp(o);
      step(); if(G.f[1].kd) fell=true; if(pupOut()){ out++; if(G.f[0].move==='special' && G.f[0].mf>G.f[0].cfg.moves.special.st) alone++; }
    }
    return {dmg:200-G.f[1].hp, fell, out, alone, home:!pupOut(), done:G.f[0].move!=='special'};
  }
  out.near=rush(70,'stand'); out.far=rush(260,'stand'); out.block=rush(90,'block'); out.jump=rush(110,'jump');
  // Raven is hit while the pup is out: the pup is back at once
  one(); G.f[0].x=60; G.f[1].x=250; G.f[0].dir=1;
  G.f[0].netIn=inp({special:true}); step(); G.f[0].netIn=inp();
  for(let i=0;i<16;i++) step();
  const before=pupOut(); G.f[0].stun=20; G.f[0].state='hit'; G.f[0].move=null; step();
  out.interrupt={before, after:pupOut()};
  // free-for-all: the pup bites all three in his path once each
  __sim.setupMulti(['raven','becky','bmoney','imp'],[false,false,false,false],false);
  G.phase='fight'; G.f[0].x=100; G.f[1].x=150; G.f[2].x=200; G.f[3].x=250; G.f[0].dir=1;
  G.f.forEach(f=>{ f.netIn=inp(); f.inv=0; });
  G.f[0].netIn=inp({special:true}); step(); G.f[0].netIn=inp();
  for(let i=0;i<160;i++) step();
  out.multiRush=G.f.slice(1).map(f=>200-f.hp);
  function sup(mode,opphp){
    one(); G.f[0].x=110; G.f[1].x=230; G.f[0].dir=1; G.f[1].dir=-1; G.f[0].meter=100; if(opphp) G.f[1].hp=opphp;
    G.f[0].netIn=inp({super:true}); step(); G.f[0].netIn=inp();
    let down=false, hits=0, jumpHit=false, last=G.f[1].hp;
    for(let i=0;i<600;i++){
      G.f[1].netIn=inp(mode==='jump'&&G.f[1].onGround?{up:true}:{});
      step(); if(G.f[1].kd) down=true;
      if(G.f[1].hp<last){ hits++; if(G.f[1].y<154) jumpHit=true; } last=G.f[1].hp;
      if(i>100 && !G.f[0].sup) break;
    }
    return {dmg:(opphp||200)-G.f[1].hp, hits, down, jumpHit, ended:!G.f[0].sup, x:Math.round(G.f[0].x), self:200-G.f[0].hp};
  }
  out.sup=sup('stand'); out.supJump=sup('jump'); out.supKO=sup('stand',20);
  // free-for-all: Raven takes the closest, the pup the second closest
  __sim.setupMulti(['raven','becky','bmoney','imp'],[false,false,false,false],false);
  G.phase='fight'; G.f[0].x=300; G.f[1].x=360; G.f[2].x=160; G.f[3].x=560; G.f[0].dir=1;
  G.f.forEach(f=>{ f.netIn=inp(); f.inv=0; }); G.f[0].meter=100;
  G.f[0].netIn=inp({super:true}); step(); G.f[0].netIn=inp();
  for(let i=0;i<600;i++){ step(); if(i>100 && !G.f[0].sup) break; }
  out.multiSup=G.f.slice(1).map(f=>200-f.hp); out.multiX=Math.round(G.f[0].x); out.multiEnded=!G.f[0].sup;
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
        m, ms = r['multiRush'], r['multiSup']
        ok = {
            'rush bites, no fall': r['near']['dmg'] >= 8 and not r['near']['fell'],
            'Raven points alone while the pup is out': r['near']['alone'] >= r['near']['out'] - 2 and r['near']['out'] > 10,
            'the pup runs home, the special ends': r['near']['home'] and r['near']['done'],
            'rush misses past its range': r['far']['dmg'] == 0,
            'blocking does not help': r['block']['dmg'] >= 8,
            'jumping over the pup dodges it': r['jump']['dmg'] == 0,
            'Raven hit: the pup is back at once': r['interrupt']['before'] and not r['interrupt']['after'],
            'free-for-all rush bites each once': all(8 <= d <= 10 for d in m),
            'super 1v1: two hits = 56, knockdown': r['sup']['dmg'] == 56 and r['sup']['hits'] == 2 and r['sup']['down'] and r['sup']['self'] == 0,
            'super catches a jumper': r['supJump']['jumpHit'] and r['supJump']['dmg'] >= 28,
            'they land back where they started': r['sup']['ended'] and r['sup']['x'] == 110,
            'target knocked out by the first hit: still ends': r['supKO']['ended'] and r['supKO']['x'] == 110,
            'free-for-all: closest and second closest hit': ms[0] >= 30 and ms[1] >= 30,
            'free-for-all: the third is untouched': ms[2] == 0,
            'free-for-all: back where they started': r['multiEnded'] and r['multiX'] == 300,
        }
        for k, v in ok.items(): print(f'{k:46} {"ok" if v else "FAIL"}')
        print('errors', errs or 'none'); print('ALL OK' if all(ok.values()) and not errs else 'FAILED')
        await b.close()

asyncio.run(main())
