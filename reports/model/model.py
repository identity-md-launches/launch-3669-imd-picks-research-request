import json,glob,csv,math
games={}
for f in glob.glob('sch/*.json'):
    d=json.load(open(f))
    for e in d.get('events',[]):
        c=e['competitions'][0]
        if not c['status']['type'].get('completed'): continue
        if e.get('seasonType',{}).get('type',2)!=2 and c.get('type',{}).get('abbreviation') not in (None,'STD'): pass
        h=[x for x in c['competitors'] if x['homeAway']=='home'][0]; a=[x for x in c['competitors'] if x['homeAway']=='away'][0]
        def sc(x):
            s=x.get('score'); return float(s['value'] if isinstance(s,dict) else s)
        games[e['id']]=(h['team']['abbreviation'],a['team']['abbreviation'],sc(h),sc(a),e['date'])
G=[g for g in games.values() if g[4]>'2026-10-01']
print('games',len(G))
teams=sorted({g[0] for g in G}|{g[1] for g in G})
# Poisson ratings with ridge shrinkage (log scale), fitted by gradient iterations
att={t:0.0 for t in teams}; de={t:0.0 for t in teams}; mu=math.log(sum(g[2]+g[3] for g in G)/(2*len(G))); hfa=0.05; lam=8.0
for it in range(400):
    ga={t:0.0 for t in teams}; gd={t:0.0 for t in teams}; gh=0
    for h,a,sh,sa,_ in G:
        sh=min(sh,sh); # shootout winner goal counted by ESPN; minor
        eh=math.exp(mu+hfa+att[h]-de[a]); ea=math.exp(mu+att[a]-de[h])
        ga[h]+=sh-eh; gd[a]-=sh-eh; ga[a]+=sa-ea; gd[h]-=sa-ea; gh+=sh-eh
    for t in teams:
        att[t]+=0.01*(ga[t]-lam*att[t]); de[t]+=0.01*(gd[t]-lam*de[t])
    hfa+=0.0005*gh
print('mu',math.exp(mu),'hfa',hfa)
# xG from moneypuck 5v5 and all
xg={}
for r in csv.DictReader(open('mp.csv')):
    if r['situation'] in('5on5','all'):
        xg.setdefault(r['team'],{})[r['situation']]=(float(r['xGoalsFor']),float(r['xGoalsAgainst']),float(r['iceTime']),int(r['games_played']),float(r['goalsFor']),float(r['goalsAgainst']))
gl={}
for r in csv.DictReader(open('mpg.csv')):
    if r['situation']=='all':
        gl[r['name']]=(r['team'],int(r['games_played']),float(r['xGoals'])-float(r['goals']),float(r['icetime'])/60)
json.dump({'att':att,'de':de,'mu':math.exp(mu),'hfa':hfa,'xg':xg,'gl':gl},open('ratings.json','w'))
for t in teams:
    x=xg.get(t if t not in('SJ','NJ','TB','LA') else t[0]+'.'+t[1],{}).get('5on5')
    print(t, round(math.exp(att[t]),3), round(math.exp(-de[t]),3), x and (round(x[0]/x[2]*3600,2), round(x[1]/x[2]*3600,2), round(x[0]/(x[0]+x[1]),3)))
for n,v in gl.items():
    if v[0] in('PIT','S.J','STL','NSH','OTT','MTL','EDM','CHI','WPG','ANA','BUF','SEA'): print('GL',n,v[0],v[1],round(v[2],1),round(v[3]))
