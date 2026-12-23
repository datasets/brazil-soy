# Fact sheet (excluded from DataHub sync)
Print everything below with one paste, from the dataset folder:

```
python3 - <<'E'
import csv
L=lambda n:list(csv.DictReader(open('data/'+n)))
F=lambda x:float(x) if x else 0
B={int(r['year']):r for r in L('brazil.csv')}; S={(r['state'],int(r['year'])):r for r in L('states.csv')}
P={y:F(r['planted_ha']) for y,r in B.items() if r['planted_ha']}
for y in (1974,1988,1990,2007,2024,2025): print(y,{k:B[y][k] for k in('planted_ha','harvested_ha','production_t','yield_t_per_ha')})
print('2025/1990: area x%.2f'%(P[2025]/P[1990]),'harvest x%.2f'%(F(B[2025]['production_t'])/F(B[1990]['production_t'])),'yield x%.2f'%(F(B[2025]['yield_t_per_ha'])/F(B[1990]['yield_t_per_ha'])),'of Spain %.3f'%(P[2025]/50598125))
print('area fell in',[y for y in P if y-1 in P and P[y]<P[y-1]],'record harvest',max((F(r['production_t']),y) for y,r in B.items()))
print('lost %',{y:round(100*(1-F(B[y]['harvested_ha'])/P[y]),2) for y in P})
mt=F(S['Mato Grosso',2025]['planted_ha']); print('Mato Grosso',S['Mato Grosso',1990]['planted_ha'],mt,'more than all Brazil in',[y for y in P if P[y]<mt])
R={}
for (s,y),r in S.items(): R[y,r['region']]=R.get((y,r['region']),0)+F(r['planted_ha'])
for y in (1990,2025): print(y,{k[1]:round(100*v/P[y],1) for k,v in R.items() if k[0]==y})
for s in ('Rio Grande do Sul','Mato Grosso'): print(s,{y:S[s,y]['yield_t_per_ha'] for y in(2021,2022,2025)})
print('Pará',S['Pará',1990]['planted_ha'],S['Pará',2025]['planted_ha'],'2025 harvests',sorted(((F(r['production_t']),s) for (s,y),r in S.items() if y==2025),reverse=True)[:5])
print('2025 areas',[(r['state'],r['planted_latest_ha'],r['share_latest_percent']) for r in L('states-summary.csv')][:5])
C={(r['crop'],r['year']):r for r in L('crops.csv')}
for c in ('Rice','Beans','Maize'): print(c,C[c,'1990']['planted_ha'],C[c,'2025']['planted_ha'])
print('blank harvests',[k for k,r in S.items() if r['harvested_ha']==''],'rows',{n:len(L(n)) for n in('brazil.csv','states.csv','states-summary.csv','crops.csv')})
E
```

- Soy planted: 11,584,734 ha (1990), 47,636,956 ha (2025), x4.11. Lowest 9,463,625 ha (1992). It fell in 1990, 1991, 1992, 1996, 1999, 2006 and 2007, and rose every year from 2008.
- Spain: 505,981 km² in 2024 (World Bank, AG.SRF.TOTL.K2), or 50.6 million ha. Soy in 2025 is 94% of that.
- Harvest: 19,897,804 t (1990), 165,259,014 t (2025, the highest), x8.31. Yield 1.732 to 3.470 t/ha, x2.00.
- Mato Grosso planted: 1,552,910 ha (1990), 12,788,611 ha (2025), 26.8% of Brazil. More than all Brazil planted in every year from 1988 to 1997.
- Share of soy area, 1990 and 2025: South 53.2% and 28.3%; Centre-West 33.6% and 46.7%; North 0.3% and 7.6%; Northeast 3.3% and 9.5% (North and Northeast together 3.6% and 17.1%); Southeast 9.7% and 7.9%.
- Pará: 0 (IBGE "-", a true zero) in 1990, 1,323,964 ha in 2025.
- Rio Grande do Sul: yield 3.343 (2021), 1.508 (2022), 2.012 (2025); Mato Grosso 3.923 (2025). Harvests 2025: Mato Grosso 50.2 Mt, Paraná 21.3, Goiás 20.3, Rio Grande do Sul 13.7, Mato Grosso do Sul 13.1.
- Rice 4,158,547 to 1,764,992 ha; beans 5,304,267 to 2,650,448 ha (1990 to 2025).
- Largest producer: FAOSTAT 2024, in datahub.io/core/crop-yields `summary.csv`: Brazil 144,473,768 t (36.3% of the world), United States 118,836,440 t (29.9%). FAO's Brazil figures for 2022, 2023 and 2024 equal IBGE's to the tonne.
- Symbols (IBGE 2025 technical notes, "Convenções"): "-" is "Dado numérico igual a zero não resultante de arredondamento" (a true zero); ".." "Não se aplica dado numérico"; "..." "Dado numérico não disponível"; "x" withheld to avoid identifying someone. Only "-" and "..." occur here.
- Table notes (apisidra.ibge.gov.br/DescritoresTabela/t/1612): note 10, planted area only from 1988; note 7, successive crops on the same land mean areas can exceed the land; note 9, planted minus harvested is area lost; note 12, the newest year is preliminary.
- States: blank rows for Mato Grosso do Sul before 1979 and Tocantins before 1989 are left out. Mato Grosso's harvested area drops from 499,588 ha (1978) to 19,130 (1979) as Mato Grosso do Sul appears with 579,918.
- States add up exactly to IBGE's five regions and to Brazil for planted area, harvested area and tonnes in every year.
