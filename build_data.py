import pandas as pd, json
from pathlib import Path

# Configuração do painel. Com dados reais: DEMO=False, ESCALA=1 e mensalidades reais.
DEMO=True
ESCALA=10
MENSALIDADES=[130,160,200]   # básico, intermediário, completo

aqui=Path(__file__).parent   # funciona de qualquer pasta
d=str(aqui/'dados')+'/'
f=pd.read_excel(d+'Semana2_Sinistros.xlsx',sheet_name='fato_sinistros')
v=pd.read_csv(d+'veiculos.csv',sep=';',encoding='utf-8-sig')
o=pd.read_csv(d+'oficinas.csv',sep=';',encoding='utf-8-sig')
s=pd.read_csv(d+'sinistros.csv',sep=';',encoding='utf-8-sig')
a=pd.read_csv(d+'associados.csv',sep=';',encoding='utf-8-sig',parse_dates=['data_adesao'])

# Conferências: ids repetidos duplicariam linhas no cruzamento e inflariam os totais
assert f.id_sinistro.is_unique, 'id_sinistro repetido na planilha de sinistros'
assert v.id_veiculo.is_unique, 'id_veiculo repetido em veiculos.csv'
assert s.id_sinistro.is_unique, 'id_sinistro repetido em sinistros.csv'
assert a.id_associado.is_unique, 'id_associado repetido em associados.csv'
n_antes=len(f)
f=f.merge(v[['id_veiculo','modelo','ano_fabricacao']].rename(columns={'modelo':'mo'}),on='id_veiculo',how='left',suffixes=('','_v'))
f=f.merge(s[['id_sinistro','descricao']],on='id_sinistro',how='left')
assert len(f)==n_antes, 'o cruzamento mudou o número de sinistros'

for c in ['data_ocorrencia','data_abertura','data_encerramento']: f[c]=pd.to_datetime(f[c])
base=pd.Timestamp('2024-01-01')
def days(x): return x.sub(base).dt.days
def enc(col,order=None):
    vals=sorted(f[col].dropna().unique()) if order is None else order
    m={x:i for i,x in enumerate(vals)}; return vals,f[col].map(m)

STATUS=['pago','em_analise','aberto','negado']
PLANOS=['basico','intermediario','completo']
assert f.status.isin(STATUS).all(), f'status desconhecido: {set(f.status.dropna())-set(STATUS)}'
assert f.plano.isin(PLANOS).all(), f'plano desconhecido: {set(f.plano.dropna())-set(PLANOS)}'

tipos,t=enc('tipo'); status,st=enc('status',STATUS)
# marcas e UFs vêm também de veículos/associados, para não quebrar com quem nunca teve sinistro
ufs,uf=enc('assoc_uf',sorted(set(f.assoc_uf.dropna())|set(a.uf.dropna()))); planos,pl=enc('plano',PLANOS)
marcas,ma=enc('marca',sorted(set(f.marca.dropna())|set(v.marca.dropna()))); modelos,mo=enc('mo'); descs,de_=enc('descricao')
n=lambda x:[None if pd.isna(i) else (round(float(i),2) if isinstance(i,float) else int(i)) for i in x]
D=dict(
 tipos=tipos,status=status,ufs=ufs,planos=planos,marcas=marcas,modelos=modelos,descs=descs,
 base='2024-01-01',
 cfg=dict(demo=DEMO,escala=ESCALA,mens=MENSALIDADES),
 of=[dict(id=int(r.id_oficina),n=r.nome,c=r.cidade,u=r.uf,k=bool(r.credenciada)) for r in o.itertuples()],
 id=n(f.id_sinistro),vei=n(f.id_veiculo),as_=n(f.id_associado),t=n(t),s=n(st),uf=n(uf),pl=n(pl),ma=n(ma),mo=n(mo),
 of_=n(f.id_oficina),orc=n(f.valor_orcado),pago=n(f.valor_pago),do=n(days(f.data_ocorrencia)),da=n(days(f.data_abertura)),
 de=n(days(f.data_encerramento)),fipe=n(f.valor_fipe),ano=n(f.ano_fabricacao),ds=n(de_))

vv=v.merge(a[['id_associado','uf','plano','data_adesao']],on='id_associado',how='left')
assert vv[['uf','plano','data_adesao']].notna().all().all(), 'há veículo sem associado correspondente'
mi={x:i for i,x in enumerate(marcas)}
D['vx']=dict(ad=[int((x-base).days) for x in vv.data_adesao],uf=[ufs.index(x) for x in vv.uf],pl=[planos.index(x) for x in vv.plano],ma=[mi[x] for x in vv.marca])
json.dump(D,open(aqui/'data.json','w',encoding='utf-8'),separators=(',',':'),ensure_ascii=False)
print(f'data.json gerado: {len(f)} sinistros, {len(v)} veículos, demo={DEMO}')
