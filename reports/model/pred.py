import json,glob,math,subprocess
R=json.load(open('ratings.json')); att,de,mu,hfa,xg,gl=R['att'],R['de'],R['mu'],R['hfa'],R['xg'],R['gl']
mp=lambda t:{'SJ':'SJS','NJ':'NJD','TB':'TBL','LA':'LAK'}.get(t,t)
# last game starter per team
last={}
for f in glob.glob('sch/*.json'):
    d=json.load(open(f)); ab=d['team']['abbreviation']
    done=[e for e in d['events'] if e['competitions'][0]['status']['type'].get('completed')]
    if done: last[ab]=done[-1]['id']
def starter(ab):
    eid=last[ab]; s=json.loads(subprocess.run(['curl','-s','-m','15',f'https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/summary?event={eid}'],capture_output=True,text=True).stdout)
    out=[]
    for t in s['boxscore'].get('players',[]):
        if t['team']['abbreviation']!=ab: continue
        for st in t['statistics']:
            if 'saves' in st.get('keys',[]) or 'savePercentage' in st.get('keys',[]):
                for a in st['athletes']: out.append((a['athlete']['displayName'],dict(zip(st['keys'],a['stats'])).get('timeOnIce')))
    return eid,out
# league xG baselines
L5=[v['5on5'] for v in xg.values()]; lxf=sum(v[0] for v in L5)/sum(v[2] for v in L5)*3600
def xglam(t,o,home):
    a=xg[mp(t)]['all']; b=xg[mp(o)]['all']; la=sum(v['all'][0] for v in xg.values())/sum(v['all'][2] for v in xg.values())*3600
    f=a[0]/a[2]*3600; g=b[1]/b[2]*3600
    return mu*(f/la)*(g/la)*(math.exp(hfa/2) if home else math.exp(-hfa/2))
def gs60(name):
    v=gl.get(name); return 0 if not v else 0.5*v[2]/max(v[3],1)*60*min(1,v[3]/1500)  # shrink by sample & 50%
def teamgs(t):
    vs=[v for v in gl.values() if v[0]==mp(t)]; m=sum(v[3] for v in vs); return sum(0.5*v[2] for v in vs)/max(m,1)*60
def pois(l,k): return math.exp(-l)*l**k/math.factorial(k)
def probs(lh,la):
    P=[[pois(lh,i)*pois(la,j) for j in range(13)] for i in range(13)]
    hw=sum(P[i][j] for i in range(13) for j in range(13) if i>j); aw=sum(P[i][j] for i in range(13) for j in range(13) if j>i); tie=1-hw-aw
    ot=0.5+0.5*(hw/(hw+aw)-0.5)
    H=hw+tie*ot
    out={'reg_home':hw,'reg_away':aw,'reg_tie':tie,'ml_home':H,'ml_away':1-H}
    out['home_-1.5']=sum(P[i][j] for i in range(13) for j in range(13) if i-j>=2)
    out['away_-1.5']=sum(P[i][j] for i in range(13) for j in range(13) if j-i>=2)
    def tot(line):
        s=0
        for i in range(13):
            for j in range(13):
                g=i+j+(1 if i==j else 0)
                if g>line: s+=P[i][j]
        return s
    for ln in (5.5,6.5): out[f'over_{ln}']=tot(ln)
    def tt(home,line):
        s=0
        for i in range(13):
            for j in range(13):
                g=i if home else j
                if i==j: g+= ot if home else (1-ot)  # expected; approx
                if g>line: s+=P[i][j]
        return s
    out['home_tt_o2.5']=sum(P[i][j] for i in range(13) for j in range(13) if i>=3 or (i==2 and j==2)*ot)
    out['away_tt_o2.5']=sum(P[i][j] for i in range(13) for j in range(13) if j>=3 or (i==2 and j==2)*(1-ot))
    return out
games=[('SJ','PIT',{'PIT':1}),('NSH','STL',{'NSH':1}),('OTT','MTL',{'MTL':1}),('EDM','CHI',{}),('WPG','ANA',{}),('BUF','SEA',{})]
goalies={'SJ':['Yaroslav Askarov','Alex Nedeljkovic'],'PIT':['Arturs Silovs','Sergei Murashov'],'NSH':['Juuse Saros','Justus Annunen'],'STL':['Joel Hofer','Jordan Binnington'],
 'OTT':['Linus Ullmark','Samuel Ersson'],'MTL':['Jacob Fowler','Jakub Dobes'],'EDM':['Devon Levi','Tristan Jarry'],'CHI':['Spencer Knight','Drew Commesso'],
 'WPG':['Stuart Skinner','Nico Daws'],'ANA':['Lukas Dostal','Ville Husso'],'BUF':['Ukko-Pekka Luukkonen','Colten Ellis'],'SEA':['Joey Daccord','Philipp Grubauer']}
import itertools
T=list(att)
K=sum(math.exp(hfa/2+att[t]-de[o]) for t in T for o in T if t!=o)/(len(T)*(len(T)-1))
print('scale',K)
res={}
for a,h,b2b in games:
    print('=====',a,'at',h)
    for t in (a,h): print(' last game',t,starter(t))
    for t in (a,h):
        print(' ',t,'5v5 xGF%',round(xg[mp(t)]['5on5'][0]/(xg[mp(t)]['5on5'][0]+xg[mp(t)]['5on5'][1]),3),'GP',xg[mp(t)]['5on5'][3], 'goalie GSAx(raw):',[(g,gl.get(g) and round(gl[g][2],1), gl.get(g) and gl[g][1]) for g in goalies[t]])
    base_h=mu*math.exp(hfa/2+att[h]-de[a])/K; base_a=mu*math.exp(-hfa/2+att[a]-de[h])/K
    lh=0.7*base_h+0.3*xglam(h,a,True); la=0.7*base_a+0.3*xglam(a,h,False)
    for t,f in b2b.items():
        if t==h: lh*=0.96; la*=1.04
        else: la*=0.96; lh*=1.04
    for ga in goalies[a]:
        for gh in goalies[h]:
            lh2=max(0.5,lh-(gs60(ga)-teamgs(a))); la2=max(0.5,la-(gs60(gh)-teamgs(h)))
            p=probs(lh2,la2); res[f'{a}@{h}|{ga}|{gh}']=(lh2,la2,p)
            print(f'  {ga:22s} vs {gh:20s} xg {la2:.2f}-{lh2:.2f}', ' '.join(f'{k}={v:.3f}' for k,v in p.items()))
json.dump(res,open('res.json','w'))
