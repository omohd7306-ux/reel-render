"""random starting point for a brand-new story, so that two people who ask for a "new story" do not get the same one.
python3 pick.py [how many=3]"""
import random,sys
N=['animal with a job','failed invention that became useful','law or rule nobody expected','sport or race gone wrong','food accident','town that did something odd together','plant or insect trick','weather or sea','building or bridge problem','money or trade','school or exam','post, phone or radio','medicine mix-up with a happy end','map or border mistake','toy or game','clothes or fashion','space','music or theatre','museum object','train, ship or bicycle','bet or prank','kitchen object','farm and village','language misunderstanding','camera or film']
P=['India','Japan','Brazil','Canada','Egypt','Kenya','Turkey','Italy','New Zealand','Iceland','Mexico','South Korea','Greece','Netherlands','Australia','Peru','Switzerland','Indonesia','Portugal','Poland','Chile','Finland','Ireland','Sri Lanka','Nepal','Ghana','Spain','Vietnam','Denmark','Argentina','USA','France','Germany','UK','Hungary']
E=['before 1700','the 1700s','the 1800s','1900-1930','1930-1960','1960-1990','1990-2010','the last ten years']
A=['the clever idea backfires','the smallest one wins','everyone laughed, then copied it','the mistake turned out to be the best part','one stubborn person against an office','nobody noticed for years','the cure was sillier than the problem','an animal understood it first']
r=random.SystemRandom();n=int(sys.argv[1]) if len(sys.argv)>1 else 3
for a,b,c,d in zip(r.sample(N,n),r.sample(P,n),[r.choice(E) for _ in range(n)],r.sample(A,min(n,len(A)))):print(f'- {a} | {b} | {c} | twist: {d}')
