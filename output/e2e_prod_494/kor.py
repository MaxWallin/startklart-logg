#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Session 494: Klicktest i produktion for Lahall 12:9 med invandig rokkanal.

Flodet gar via riktig UI; pilotkoden satts via API innan nagon bild tas.
Hemligheter skrivs aldrig ut.
'''
import json
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'scripts'))
from pw_prod import satt_pilotcookie  # type: ignore

from playwright.sync_api import sync_playwright

BAS = 'https://startklart.ai'
UT = os.path.join(os.path.dirname(os.path.abspath(__file__)))
LOG = os.path.join(UT, 'log.txt')


def logg(msg):
    line = time.strftime('%H:%M:%S') + ' ' + msg
    print(line, flush=True)
    with open(LOG, 'a', encoding='utf-8') as f:
        f.write(line + '\n')


def losa_header(page):
    page.add_style_tag(content=(
        'header, .header, .site-header, .topbar, .brand-header, '
        'nav, .nav, .navbar { position: static !important; '
        'top: auto !important; }'
    ))


def velje_byggnad(page):
    page.evaluate('''(function(){
        var onProp = (eldData.byggnader || [])
            .map(function(b,i){return {b:b,i:i};})
            .filter(function(x){return x.b.on_property;});
        onProp.sort(function(a,b){return (b.b.area_kvm||0)-(a.b.area_kvm||0);});
        if (!onProp.length) return;
        var layers = eldMapLayers || {bldgs: []};
        var poly = (layers.bldgs && layers.bldgs[onProp[0].i]) || null;
        _bkSelect(_BK_ELD_CFG, onProp[0].b, onProp[0].i, poly);
    })()''')


def val_brand_contura_i8(page):
    page.wait_for_selector('#eld-brand-grid .brand-card', timeout=30000)
    time.sleep(0.4)
    page.evaluate('''
        var cards = document.querySelectorAll('#eld-brand-grid .brand-card');
        for (var i=0;i<cards.length;i++){
            if(cards[i].textContent.trim().indexOf('Contura')!==-1){cards[i].click();break;}
        }
    ''')
    page.wait_for_selector('#eld-mod-sel optgroup', state='attached', timeout=20000)
    time.sleep(0.5)
    page.evaluate('''
        var sel=document.getElementById('eld-mod-sel');
        for(var i=0;i<sel.options.length;i++){
            if(sel.options[i].text.trim()==='i8' && sel.options[i].value){
                sel.value=sel.options[i].value;
                sel.dispatchEvent(new Event('change'));break;
            }
        }
    ''')


def val_skorsten(page, brand, modell):
    '''Val av varumarke + modell via riktiga selecterna.'''
    page.wait_for_function(
        "() => { var s=document.getElementById('sk-varu-sel');"
        "return s && s.options.length > 1; }", timeout=20000)
    # satt brand
    valt = page.evaluate('''(b)=>{
        var sel=document.getElementById('sk-varu-sel');
        for(var i=0;i<sel.options.length;i++){
            if(sel.options[i].text.trim().toLowerCase()===b.toLowerCase()){
                sel.value=sel.options[i].value;
                sel.dispatchEvent(new Event('change'));return true;
            }
        } return false;
    }''', brand)
    assert valt, 'Varumarket hittades inte: ' + brand
    page.wait_for_selector('#sk-mod-sel optgroup', state='attached', timeout=20000)
    time.sleep(0.5)
    valt_m = page.evaluate('''(m)=>{
        var sel=document.getElementById('sk-mod-sel');
        for(var i=0;i<sel.options.length;i++){
            var t=(sel.options[i].text||'').trim();
            if(t===m && sel.options[i].value){
                sel.value=sel.options[i].value;
                sel.dispatchEvent(new Event('change'));return true;
            }
        } return false;
    }''', modell)
    assert valt_m, 'Modellen hittades inte: ' + modell


def las_lasrad(page):
    return page.evaluate(
        '(function(){var r=document.getElementById("sk-matt-ruta");'
        'return r ? (r.textContent || "").trim() : "";})()')


def las_alla_modeller(page):
    return page.evaluate(r'''(function(){
        var sel=document.getElementById('sk-mod-sel');
        if(!sel) return [];
        var out=[];
        for(var i=0;i<sel.options.length;i++){
            var t=(sel.options[i].text||'').trim();
            if(t && t.indexOf('Valj')===-1 && sel.options[i].value)
                out.push(t);
        }
        return out;
    })()''')


def taga_dropdown_bild(page, bildvag):
    '''Satter select-storlek sa att alla options syns, tar bild, aterstaller.'''
    page.evaluate('''(function(){
        var s=document.getElementById('sk-mod-sel');
        if(!s) return;
        s.setAttribute('data-orig-size', s.getAttribute('size')||'');
        var n = Math.min(24, s.options.length);
        s.setAttribute('size', String(Math.max(6, n)));
        s.scrollIntoView({block:'center'});
    })()''')
    time.sleep(0.4)
    losa_header(page)
    page.screenshot(path=bildvag, full_page=True)
    page.evaluate('''(function(){
        var s=document.getElementById('sk-mod-sel');
        if(!s) return;
        var o=s.getAttribute('data-orig-size');
        if(o){s.setAttribute('size', o);}else{s.removeAttribute('size');}
    })()''')


def klicka_canvas_oster(page):
    '''Satt eldPlacement till ostligast inre punkt (som 484:s test).'''
    page.wait_for_function(
        '() => !!(window.eldInnerCoords && window.eldInnerCoords.length>=3)',
        timeout=15000)
    page.evaluate('''(function(){
        if(!eldInnerCoords || eldInnerCoords.length<3) return;
        var cx=0,cy=0;
        for(var i=0;i<eldInnerCoords.length;i++){cx+=eldInnerCoords[i][0];cy+=eldInnerCoords[i][1];}
        cx/=eldInnerCoords.length; cy/=eldInnerCoords.length;
        // skanna polygonen och picka ostligast inre punkt
        var bw=eldBW, bh=eldBH;
        var steps=60, best=null;
        for(var j=1;j<steps;j++){
            for(var i=1;i<steps;i++){
                var xm=bw*i/steps, ym=bh*j/steps;
                if(eldPtInPoly && eldPtInPoly(xm,ym)){
                    if(!best || xm > best[0]) best=[xm,ym];
                }
            }
        }
        if(!best) best=[cx,cy];
        if(eldPtInInner && !eldPtInInner(best[0],best[1]) && eldSnapTillInre){
            var s=eldSnapTillInre(best[0],best[1]);best=[s[0],s[1]];
        }
        eldPlacement={x:best[0], y:best[1]};
        if(eldRiktningManual!==undefined) eldRiktningManual=false;
        if(eldRiktningGrad!==undefined) eldRiktningGrad=null;
        if(typeof eldZonerSvar!=='undefined') eldZonerSvar={};
        if(typeof eldDrawCanvas==='function') eldDrawCanvas();
        var gb=document.getElementById('eld-btn-gen');
        if(gb) gb.disabled=false;
        if(typeof eldZonerRender==='function') eldZonerRender();
        if(typeof _eldUppdateraNaraVagg==='function') _eldUppdateraNaraVagg();
    })()''')
    time.sleep(0.5)


def las_stegmatare(page):
    return page.evaluate(r'''(function(){
        var steps=document.querySelectorAll('.wiz-steps .wiz-step, .stepper .step, [class*="step"]');
        var ak=[];
        for(var i=0;i<steps.length;i++){
            var el=steps[i];
            var cls=(el.className||'').toLowerCase();
            if(cls.indexOf('active')!==-1 || cls.indexOf('current')!==-1 || cls.indexOf('aktiv')!==-1){
                ak.push((el.textContent||'').replace(/\s+/g,' ').trim());
            }
        }
        var active=document.querySelector('.wiz-panel.active, .panel.active');
        return {aktiva: ak, aktiv_panel: active ? active.id : null};
    })()''')


def kor_flode(page, viewport_namn, gen=False):
    out = {'viewport': viewport_namn}
    satt_pilotcookie(page, BAS)
    page.goto(BAS, wait_until='domcontentloaded', timeout=45000)
    time.sleep(1)
    logg('%s: sida laddad' % viewport_namn)

    page.evaluate('startEldstad()')
    page.wait_for_selector('#eldp1', state='visible', timeout=20000)
    time.sleep(0.5)

    # steg 1: valj kommun Taby
    page.evaluate('''(function(){
        var sel=document.getElementById('eld-kommun');
        for(var i=0;i<sel.options.length;i++){
            if(sel.options[i].text.trim()==='T\u00e4by'){
                sel.value=sel.options[i].value;
                sel.dispatchEvent(new Event('change'));return;
            }
        }
    })()''')
    time.sleep(1.0)

    page.fill('#eld-trakt', 'LAH\u00c4LL')
    page.fill('#eld-nummer', '12:9')
    page.click('#eld-btn-sok')
    page.wait_for_function(
        "() => !document.getElementById('eld-steg1-efter-sok')"
        ".classList.contains('hidden')", timeout=60000)
    time.sleep(1.5)
    velje_byggnad(page)
    time.sleep(0.5)
    # bilder efter pilotrutan - steg 1 aktiv
    losa_header(page)
    steg1_txt = page.evaluate(
        '(function(){var e=document.getElementById("eld-steg1-efter-sok");'
        'return e ? (e.textContent||"").replace(/\\s+/g," ").trim().slice(0, 500) : "";})()')
    out['steg1_text'] = steg1_txt
    # klassificera byggnaden som enbostadshus
    try:
        page.click('#eld-bygg-grid .seg-btn[data-value="enbostadshus"]', timeout=5000)
    except Exception:
        pass
    time.sleep(0.4)

    page.click('#eld-steg1-nasta')
    page.wait_for_selector('#eldp2', state='visible', timeout=60000)
    time.sleep(2)
    logg('%s: steg 2 oppen' % viewport_namn)

    # steg 2: eldstad brand + modell
    val_brand_contura_i8(page)
    time.sleep(0.4)
    # rokkanal: invandig
    page.click('[name="rokkanal"][value="invandig"]')
    time.sleep(0.5)
    # rokrordiameter 150 om syns
    page.evaluate('''(function(){
        var btns=document.querySelectorAll('#eld-rokror-seg .seg-btn');
        for(var i=0;i<btns.length;i++){
            if(btns[i].dataset.value==='150'){btns[i].click();return;}
        }
    })()''')
    time.sleep(0.4)

    # skorstenregistret: valj Premodul + 150
    page.wait_for_selector('#sk-varu-sel', state='visible', timeout=20000)
    time.sleep(0.5)
    val_skorsten(page, 'Premodul', '150')
    time.sleep(0.6)
    out['lasrad_premodul_150'] = las_lasrad(page)
    out['modeller_premodul'] = las_alla_modeller(page)

    # steg2_skorsten.png
    bild = os.path.join(UT, 'steg2_skorsten.png' if viewport_namn == 'dator'
                         else 'steg2_skorsten_iphone.png')
    losa_header(page)
    page.screenshot(path=bild, full_page=True)
    out['bild_steg2_skorsten'] = bild
    logg('%s: steg2_skorsten bild sparad' % viewport_namn)

    # switch brand till NVI
    page.evaluate('''() => {
        var sel=document.getElementById('sk-varu-sel');
        for(var i=0;i<sel.options.length;i++){
            if((sel.options[i].text||'').trim().toLowerCase()==='nvi'){
                sel.value=sel.options[i].value;
                sel.dispatchEvent(new Event('change'));return;
            }
        }
    }''')
    page.wait_for_selector('#sk-mod-sel optgroup', state='attached', timeout=20000)
    time.sleep(0.6)
    alla_nvi = las_alla_modeller(page)
    out['modeller_nvi'] = alla_nvi
    logg('%s: modeller (%d st) under NVI: %s' % (
        viewport_namn, len(alla_nvi), ', '.join(alla_nvi)))

    # Samla alla modeller for alla brands (for PERMETER-kontroll)
    alla_brands = page.evaluate('''() => {
        var sel=document.getElementById('sk-varu-sel');
        var r=[];
        for(var i=0;i<sel.options.length;i++){
            var t=(sel.options[i].text||'').trim();
            if(t && t.indexOf('Valj')===-1 && t.indexOf('Annan')===-1 && sel.options[i].value){
                r.push(t);
            }
        } return r;
    }''')
    alla_modeller_global = {}
    for b in alla_brands:
        d = page.evaluate('''async (b) => {
            try{
                var r = await fetch('/api/produkter/skorsten/modeller?varumarke='+encodeURIComponent(b));
                var j = await r.json();
                return (j.modeller||[]).map(function(m){return m.visningsnamn||m.modell;});
            } catch(e){ return []; }
        }''', b)
        alla_modeller_global[b] = d
    out['alla_modeller_per_brand'] = alla_modeller_global

    # taga bild av listan under NVI (expanderat)
    bild_lista = os.path.join(UT, 'steg2_lista.png' if viewport_namn == 'dator'
                               else 'steg2_lista_iphone.png')
    taga_dropdown_bild(page, bild_lista)
    out['bild_steg2_lista'] = bild_lista

    # valj NVI 3000 T450 -> las lasrad 125 mm
    valt_t450 = page.evaluate('''() => {
        var sel=document.getElementById('sk-mod-sel');
        for(var i=0;i<sel.options.length;i++){
            if((sel.options[i].text||'').trim()==='NVI 3000 T450' && sel.options[i].value){
                sel.value=sel.options[i].value;
                sel.dispatchEvent(new Event('change'));return true;
            }
        } return false;
    }''')
    out['valt_nvi_t450'] = valt_t450
    time.sleep(0.6)
    out['lasrad_nvi_t450'] = las_lasrad(page)

    # steg 3 placering
    # Fyll konstruktion + forbranningsluft (kravs i steg 2 for att komma vidare)
    page.evaluate('''(function(){
        var k=document.getElementById('eld-barande-konstruktion');
        if(k){k.value='betongplatta';k.dispatchEvent(new Event('change'));}
        var f=document.getElementById('eld-forbranningsluft');
        if(f){f.value='rumsluft';f.dispatchEvent(new Event('change'));}
    })()''')
    # firma kravs av e2e_prod men inte i KUNDFLODE - prova fylla om elementet syns
    try:
        page.fill('#eld-montor-firma', 'Pilot AB', timeout=1500)
    except Exception:
        pass

    page.evaluate('eldGoToPlacering()')
    page.wait_for_selector('#eldp3', state='visible', timeout=20000)
    time.sleep(1)
    logg('%s: steg 3 oppen' % viewport_namn)
    klicka_canvas_oster(page)
    time.sleep(0.8)
    steg3 = las_stegmatare(page)
    out['steg3_stegmatare'] = steg3
    bild3 = os.path.join(UT, 'steg3_placering.png' if viewport_namn == 'dator'
                          else 'steg3_iphone.png')
    losa_header(page)
    page.screenshot(path=bild3, full_page=True)
    out['bild_steg3'] = bild3

    # steg 4 fasadsteget - satt innervagg svar till nej (inga brannbara innervaggar)
    page.evaluate('''() => {
        if(typeof eldZonerSvar!=="undefined"){
            eldZonerSvar={innervagg_finns:'nej', sidor:[], brannbar:''};
            if(typeof eldZonerUppdateraGenKnapp==="function")
                eldZonerUppdateraGenKnapp();
            if(typeof eldZonerRender==="function") eldZonerRender();
        }
    }''')
    time.sleep(0.4)
    page.evaluate('eldStep3Next()')
    try:
        page.wait_for_function(
            "() => { var f=document.getElementById('eldp4f'); "
            "return f && f.classList.contains('active'); }", timeout=20000)
    except Exception:
        # kan hoppas over till resultat; da far vi ingen fasad-bild
        pass

    fasad_aktiv = page.evaluate(
        '(function(){var f=document.getElementById("eldp4f");'
        'return !!(f && f.classList.contains("active"));})()')
    out['fasad_aktiv'] = fasad_aktiv

    if fasad_aktiv:
        # takform sadeltak
        page.evaluate("eldTakformSelect('sadeltak', "
                      "document.querySelector(\"#eld-takform-grid "
                      ".takform-card[data-value='sadeltak']\"))")
        time.sleep(0.6)
        # vanta pa forhandsvisning
        try:
            page.wait_for_function(
                "() => { var i=document.getElementById('eld-fv-img'); "
                "return !!(i && i.complete && i.naturalWidth > 0); }",
                timeout=40000)
        except Exception as e:
            logg('%s: fv-bild tidsutlost: %s' % (viewport_namn, repr(e)))
        # las fasad-text
        fas_txt = page.evaluate(
            '(function(){var s=document.getElementById("eld-fasad-sec");'
            'return s ? (s.innerText||"").replace(/\\s+/g," ").trim().slice(0, 800) : "";})()')
        out['fasad_text'] = fas_txt
        bild4 = os.path.join(UT, 'steg4_fasad.png' if viewport_namn == 'dator'
                              else 'steg4_iphone.png')
        losa_header(page)
        page.screenshot(path=bild4, full_page=True)
        out['bild_steg4'] = bild4

    # generering endast dator
    zip_href = None
    if gen and fasad_aktiv:
        page.click('#eld-btn-fasad-next')
        page.wait_for_selector('.doc-item', timeout=180000)
        time.sleep(3)
        zip_href = page.evaluate(
            '(function(){var a=document.getElementById("eld-zip-link");'
            'return a ? a.getAttribute("href") : null;})()')
        out['zip_href'] = zip_href
        logg('%s: generering klar' % viewport_namn)

    return out


def main():
    resultat = {}
    with sync_playwright() as pw:
        # DATOR 1440x900
        br = pw.chromium.launch(headless=True, channel='chrome',
                                 args=['--no-proxy-server'])
        ctx = br.new_context(viewport={'width': 1440, 'height': 900})
        page = ctx.new_page()
        try:
            resultat['dator'] = kor_flode(page, 'dator', gen=True)
        finally:
            ctx.close(); br.close()

        # IPHONE 390x844
        br2 = pw.chromium.launch(headless=True, channel='chrome',
                                  args=['--no-proxy-server'])
        ctx2 = br2.new_context(viewport={'width': 390, 'height': 844},
                                user_agent=('Mozilla/5.0 (iPhone; CPU iPhone '
                                            'OS 17_0 like Mac OS X) '
                                            'AppleWebKit/605.1.15 (KHTML, '
                                            'like Gecko) Version/17.0 '
                                            'Mobile/15E148 Safari/604.1'),
                                is_mobile=True, has_touch=True,
                                device_scale_factor=3)
        page2 = ctx2.new_page()
        try:
            resultat['iphone'] = kor_flode(page2, 'iphone', gen=False)
        finally:
            ctx2.close(); br2.close()

    with open(os.path.join(UT, 'resultat.json'), 'w', encoding='utf-8') as f:
        json.dump(resultat, f, ensure_ascii=False, indent=2)
    print('KLAR')


if __name__ == '__main__':
    main()
