#!/usr/bin/env python3
"""note原稿の機械チェック（スキル第10章のうち数えられるもの）
使い方: python3 check.py 原稿.md [原稿2.md ...] [--ng 載せない語の一覧.txt] [--links URLやメール,カンマ区切り] [--count 決めた数の表記]
  --ng    : 1行1語。社名・人名・ボット名など、その案件で載せない語（スキルには書かず、案件側に置く）
  --links : 冒頭と最後に置く導線（例：https://example.co.jp/,info@example.co.jp）
  --count : 本人が決めた数の表記（例：20件以上）。同じ単位の別表記を一覧に出す"""
import re,sys,os
sys.path.insert(0,os.path.dirname(__file__)); import md2note as m
def opt(name,default=None):
    a=sys.argv
    return a[a.index(name)+1] if name in a else default
NG=['090-','080-','070-','携帯番号']
if opt('--ng'): NG+= [l.strip() for l in open(opt('--ng')) if l.strip() and not l.startswith('#')]
LINKS=[x for x in (opt('--links') or '').split(',') if x]
COUNT=opt('--count')
def run(p):
    md=open(p).read(); title,header,out,imgs=m.convert(md); n=m.body_chars(out)
    print(f'== {p}\n題 {len(title)}字（｜より前 {len(title.split("｜")[0])}字）: {title}\n本文 {n}字 / 画像 本文{len(imgs)}枚＋見出し{1 if header else 0}')
    body=md.split('-->',1)[1]
    bold=len(re.findall(r'\*\*.+?\*\*',body)); print(f'太字 {bold}か所（{bold/n*1000:.1f}/1000字）')
    h2=[b for b in out if b.startswith('<h2>')]; print('大見出し',len(h2))
    cnt={};cur=None
    for b in out:
        if b.startswith('<h2>'): cur=b; cnt[cur]=0
        elif b.startswith('<h3>') and cur: cnt[cur]+=1
    one=[re.sub('<[^>]+>','',k) for k,v in cnt.items() if v==1]
    if one: print('  小見出しが1つだけの大見出し:',one)
    # 段落と文
    for b in out:
        if b.startswith('<p>') and '［' not in b:
            s=re.sub(r'<[^>]+>','',b)
            if len(s)>200: print('  長い段落',len(s),s[:30])
            for sent in re.split('[。？]',s):
                if sent.count('、')>=4: print('  読点4つ以上:',sent[:40])
    # 画像のない大見出し、1000字の空白区間
    sec=None;has={};gap=0;maxgap=0
    for b in out:
        if b.startswith('<h2>'): sec=re.sub('<[^>]+>','',b); has[sec]=False
        if '［画像' in b or (b.startswith('<p><a href') ):
            if sec: has[sec]=True
            maxgap=max(maxgap,gap); gap=0
        else: gap+=m.body_chars([b])
    maxgap=max(maxgap,gap)
    print('画像のない大見出し:',[k for k,v in has.items() if not v and k!='まとめ'],' 画像・カードのない最長区間',maxgap,'字')
    tags=re.findall(r'(?m)^#\S+(?: #\S+)*$',body); hs=tags[-1].split() if tags else []
    print('ハッシュタグ',len(hs), [h for h in hs if '-' in h])
    for w in NG:
        if w in body: print('  NG語:',w)
    for w in LINKS:
        c=body.count(w); print(f'  導線 {w}: {c}回', '（冒頭と最後にあり）' if c>=2 else '（不足）')
    if COUNT:
        m=re.match(r'(\d+)([^\d]+)$', COUNT)
        if m:
            unit=re.escape(m.group(2))
            pat=r'\d+'+unit
            others=[x for x in re.findall(pat,body) if x!=COUNT]
            print(f'「{COUNT}」以外の同じ単位:', others)
        else:
            print(f'決めた表記「{COUNT}」:', 'あり' if COUNT in body else 'なし')
skip=set()
for i,x in enumerate(sys.argv):
    if x.startswith('--'): skip|={i,i+1}
for i,p in enumerate(sys.argv[1:],1):
    if i not in skip: run(p)
