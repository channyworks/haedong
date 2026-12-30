"""Read-only preflight. Optional output is a new file outside the project. Python 3.10+."""
import argparse, hashlib, json, re, unicodedata
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = {
    'characters': 'a99fe6b125857f9963fd99d88d7d93ec74523517732caea3b438d5f4d6b3b854',
    'factions': '5523582c746eb1ab8c13738cb154c2e0274b9761059fd98fd14afe5845e7982f',
    'scenarios': '7930998bf492a4b52fa2e42e5c95cf7dd8a9d07a4ddb01e26ef99bfc1b5bc179',
}
DELTA = 'c110c9d24f19c8447137c70ea5367fe4e3ac0bbe3ce3602921d2edbe8214895c'
EXPECTED = {
    'gog-고정의': ('高正義',['髙正義'],[645],['G1']),
    'baek-의직': ('義直',[],[647,648,660],['B1','B2','B3']),
    'sil-김양도': ('金良圖',['良圖'],[660,662,668,669,670],['S1','S2','S3','S4','S5','S6'])
}

def check(ok,msg):
    if not ok:
        raise ValueError(msg)

def unique(items):
    d={}
    for k,v in items:
        check(k not in d, 'Duplicate JSON property '+k)
        d[k]=v
    return d

def read(path,digest):
    raw = path.read_text(encoding='utf-8')
    check(hashlib.sha256(raw.encode()).hexdigest()==digest, f'Unexpected content: {path}. Review the new baseline or delta.')
    return json.loads(raw,object_pairs_hook=unique)

def norm(s):
    return ''.join(unicodedata.normalize('NFKC',s).casefold().split()).replace('髙','高')

def names(p):
    return {norm(s) for s in [p['person_id'],p['name_ko'],p['name_original'],p['legacy_id'],*p['aliases']] if s}

def merge(old,world,scenarios,weekly,delta):
    check(len(old)==199 and len(delta)==3 and {p['person_id'] for p in delta}==set(EXPECTED),'Roster or proposed IDs changed')
    by_id={p['person_id']:p for p in old}
    check(len(by_id)==199,'Duplicate base ID')
    occupied=set().union(*(names(p) for p in old))
    for p in delta:
        key=p['person_id']
        faction,name=key.split('-',1)
        original,aliases,years,refs=EXPECTED[key]
        check((name,original,aliases,faction)==(p['name_ko'],p['name_original'],p['aliases'],p['origin']),key+' identity')
        variants=names(p)
        if name=='김양도':
            variants.update(['양도','艮圖','金艮圖','金良图','良图'])
        check(not variants & occupied,key+' duplicate name, alias or ID')
        occupied.update(variants)
        check(p['historicity']=='A' and p['origins']==['new_research'] and p['roles'] and p['bio'],key+' classification')
        check(p['birth_range'] is None and p['death_range']==([670,670] if name=='김양도' else None),key+' dates')
        check(all(p[k] is None for k in ('house_id','legacy_id','legacy_site')),key+' unexpected link')
        check(p['availability']==[[y,y] for y in years],key+' years')
        check(p['affiliations']==[dict(faction_id=faction,from_year=y,to_year=y,basis='record') for y in years],key+' affiliation')
        check(p['stats_provenance']=={'kind':'unknown'} and not any(x is not None for x in p['stats'].values()) and p['skills']==[],key+' stats')
        check(len(p['sources'])==len(refs),key+' source count')
        for i,(ref,src) in enumerate(zip(refs,p['sources'])):
            match=re.search(r'^\| '+ref+r' \| .*?\((https:[^)]+)\)',weekly,re.M)
            check(match and src['url']==match[1] and src['url'].startswith('https://db.history.go.kr/'),ref+' URL')
            check(src['status']=='checked' and src['accessed_on']=='2026-12-27' and src['excerpt'] is None,ref+' source metadata')
            check(src['type']==('금석문' if ref=='S1' else '기록') and all(src[k] for k in ('title','locator','edition','claim')),ref+' source fields')
            if ref!='S6':
                check(str(years[i]) in src['locator'],ref+' date')
    people=sorted(old+delta,key=lambda p:(p['origin'],p['name_ko']))
    check([p for p in people if p['person_id'] in by_id]==old,'Base entries or ordering changed')
    factions={r['id']:r for r in world['factions']}
    houses={r['id']:r for r in world['houses']}
    check(len(factions)==len(world['factions']) and len(houses)==len(world['houses']),'World IDs')
    index={r['person_id']:r for r in people}
    check(len(index)==202,'Duplicate person ID')
    template=old[0]
    for p in people:
        k=p['person_id']
        check(list(p)==list(template) and list(p['stats'])==list(template['stats']),k+' keys')
        for field in ('affiliations','sources'):
            check(all(list(x)==list(template[field][0]) for x in p[field]),k+' '+field+' keys')
        check(p['origin'] in factions and (p['house_id'] is None or p['house_id'] in houses),k+' references')
        for a in p['affiliations']:
            check(a['faction_id'] in factions,k+' affiliation reference')
            if k in EXPECTED:
                lo,hi=factions[a['faction_id']]['span']
                check((lo is None or lo<=a['from_year']) and (hi is None or a['to_year']<=hi),k+' faction span')
    for h in houses.values():
        for link in h['links']:
            for end in ('left','right'):
                check(link[end] in index and index[link[end]]['house_id']==h['id'],'House edge')
    for s in scenarios:
        check(set(s['faction_ids'])<=factions.keys(),s['id']+' faction')
    check(Counter(p['historicity'] for p in people)==dict(A=48,B=2,C=2,U=150),'Grade counts')
    return people

def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('repo',type=Path)
    cli.add_argument('--out',type=Path,help='Create a new merged JSON outside the repository')
    args=cli.parse_args()
    root=args.repo.resolve()
    old,world,scenarios=[read(root/'data/history'/f'{k}.json',v) for k,v in BASE.items()]
    delta=read(HERE/'Haedong-A3.json',DELTA)
    weekly=(root/'docs/history/weekly/2026-12-27.md').read_text(encoding='utf-8')
    people=merge(old,world,scenarios,weekly,delta)
    for group in [old,people]:
        urls={s['url'] for p in group for s in p['sources'] if s['status']=='checked'}
        print(len(group),dict(Counter(p['historicity'] for p in group)),dict(Counter(p['origin'] for p in group)), 'unique checked URLs',len(urls))
    print('PASS | 199 preserved | +3 A | 9 recorded years | 10 weekly references | 15 null scores')
    if args.out:
        path=args.out.resolve()
        check(not path.is_relative_to(root),'--out must be outside the project')
        with path.open('x',encoding='utf-8',newline='\n') as f:
            f.write(json.dumps(people,ensure_ascii=False,indent=2)+'\n')
        print('Created',path)
if __name__=='__main__':
    main()
