import itertools,re,pandas as pd,sys
from playwright.sync_api import sync_playwright
URL=sys.argv[1]  # endereço da dashboard; rode a partir da raiz do repositório
b=pd.read_csv('dados/vendas_tratadas.csv',dtype=str);b['preco_usd']=b.preco_usd.astype(float)
C={'familia':'familia','estado':'estado','ano':'ano_modelo','pagamento':'pagamento'}
def usd(v):
    from decimal import Decimal as D,ROUND_HALF_EVEN as H, ROUND_HALF_UP as U
    f=lambda x,d:format(D(repr(float(x))).quantize(D(1).scaleb(-d),U),'f').replace('.',',')
    return 'US$ '+f(v/1e6,2)+' mi' if v>=1e6 else ('US$ '+f(v/1e3,0)+' mil' if v>0 else 'US$ 0')
with sync_playwright() as p:
    try: br=p.chromium.launch()
    except Exception: br=p.chromium.launch(executable_path=__import__('glob').glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0])
    pg=br.new_page(viewport={'width':1280,'height':900});er=[]
    pg.on('pageerror',lambda e:er.append(str(e)));pg.on('console',lambda m:er.append(m.text) if m.type=='error' else None)
    pg.goto(URL);pg.wait_for_timeout(1200);pg.screenshot(path='/tmp/completa.png',full_page=True)
    cs=[{}]+[{k:v} for k,c in C.items() for v in b[c].unique()]+[{'familia':f,'ano':a} for f in b.familia.unique() for a in b.ano_modelo.unique()]+[{'familia':'911','estado':'TX'},{'familia':'718','estado':'NE'},{'estado':'HI'}]
    ruim=0;vz=0
    for c in cs:
        for k in C: pg.select_option('#'+k,c.get(k,''))
        d=b
        for k,v in c.items(): d=d[d[C[k]]==v]
        if d.empty: vz+=1; ruim+= not pg.is_visible('#vazio'); continue
        t=d.preco_usd.sum();e=d[d.situacao=='Entregue'].preco_usd.sum();x=d[d.situacao=='Cancelada'].preco_usd.sum()
        g=lambda i:pg.inner_text('#'+i).replace('\xa0',' ')
        got=(g('kVendas'),g('kValor'),g('kMedio'),g('kCancelado'),float(pg.text_content('#giroValor').strip('%').replace(',','.')),pg.locator('#corpo tr').count())
        exp=(str(len(d)),usd(t),usd(t/len(d)),usd(x))
        if got[:4]!=exp or abs(got[4]-e/t*100)>.051 or got[5]!=len(d): ruim+=1;print(c,got,exp)
        v=d[d.situacao!='Cancelada'].groupby('familia').size().to_dict()
        r={l.split('\n')[0]:int(l.split('\n')[1]) for l in pg.locator('#familias .linha').all_inner_texts()}
        if r!=v: ruim+=1;print(c,r,v)
    print(len(cs),'recortes',vz,'vazios',ruim,'divergências; erros',er)
    pg.click('#limpar') if pg.is_enabled('#limpar') else 0
    pg.locator('#locais button').first.click();print(pg.url,pg.inner_text('#t3'))
    pg.click('#limpar');pg.select_option('#familia','911');pg.wait_for_timeout(1000);pg.mouse.move(5,5);pg.screenshot(path='/tmp/filtro.png',full_page=True)
    print([pg.inner_text(i) for i in('#r1','#r2','#r3')])
    m=br.new_page(viewport={'width':390,'height':844});m.goto(URL);m.wait_for_timeout(1000);m.screenshot(path='/tmp/celular.png',full_page=True);print('mobile overflow',m.evaluate('document.documentElement.scrollWidth'))
    br.close()
