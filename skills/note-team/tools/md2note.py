#!/usr/bin/env python3
"""note用Markdown原稿 → noteエディタ流し込み用HTML ＋ 画像一覧。
使い方: python3 md2note.py 原稿.md [--images 画像フォルダ]
  → 原稿.html（noteエディタ流し込み用）と 原稿-images.txt（本文に出てくる順の画像一覧）を同じ場所に作る。
  --images を省くと、原稿と同じ階層の ../images/ を画像フォルダとして存在チェックする。
規則: h2/h3/p/strong/blockquote/a/ul/li のみ。画像は <p>［画像：ファイル名］</p>、キャプション付きは <p>［画像：ファイル名｜キャプション］</p>、目次は <p>［目次］</p>。
v3: 原稿の画像は 【画像：ファイル名／ALT】 か 【画像：ファイル名／ALT｜キャプション】。HTMLの先頭に <meta charset="utf-8"> を入れる。画像1枚あたりの字数と、画像のない最長区間も表示する。"""
import re, html, sys, os
LABELS={'この記事で分かること','シリーズでこれから書くこと','この記事を書いた人'}
def inline(s):
    s=html.escape(s,quote=False)
    s=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s)
    s=re.sub(r'(https?://[^\s）、。」]+)',r'<a href="\1">\1</a>',s)
    s=re.sub(r'([\w.+-]+@[\w-]+\.[\w.]+)',r'<a href="mailto:\1">\1</a>',s)
    return s
def li(l): return re.sub(r'^(- |\d+\. )','',l)
def islist(l): return bool(re.match(r'^(- |\d+\. )',l))
def convert(md):
    src=md.split('-->',1)[1] if md.lstrip().startswith('<!--') else md
    out=[];imgs=[];header=None;ctx='（冒頭）';title=''
    for b in re.split(r'\n\s*\n',src.strip()):
        b=b.strip('\n')
        if not b or b=='---': continue
        if b.startswith('# '): title=b[2:].strip(); continue
        m=re.match(r'^【画像：([^／]+)／(.+)】$',b)
        if m:
            f,alt=m.groups(); cap=''
            if '｜' in alt: alt,cap=alt.split('｜',1)
            if '見出し画像' in alt: header=(f,alt); continue
            out.append(f'<p>［画像：{f}｜{html.escape(cap,quote=False)}］</p>' if cap else f'<p>［画像：{f}］</p>'); imgs.append((f,ctx,alt,cap)); continue
        m=re.match(r'^【カード：(.+)】$',b)
        if m: out.append(f'<p><a href="{m.group(1)}">{m.group(1)}</a></p>'); continue
        if b=='【目次】': out.append('<p>［目次］</p>'); continue
        if b.startswith('## '): ctx=b[3:]; out.append('<h2>'+inline(b[3:])+'</h2>'); continue
        if b.startswith('### '): ctx=b[4:]; out.append('<h3>'+inline(b[4:])+'</h3>'); continue
        ls=b.split('\n')
        if b.startswith('>'):
            ls=[re.sub(r'^>\s?','',l) for l in ls]
            body=[l for l in ls if l and not l.startswith('出典')]; srcs=[l for l in ls if l.startswith('出典')]
            out.append('<blockquote>'+''.join('<p>'+inline(l)+'</p>' for l in body+srcs)+'</blockquote>'); continue
        if ls[0] in LABELS:
            out.append('<p><strong>'+ls[0]+'</strong></p>'); ls=ls[1:]
            if not ls: continue
        if all(islist(l) for l in ls):
            out.append('<ul>'+''.join('<li>'+inline(li(l))+'</li>' for l in ls)+'</ul>'); continue
        if any(islist(l) for l in ls):
            buf=[]
            for l in ls:
                if islist(l): buf.append(l)
                else:
                    if buf: out.append('<ul>'+''.join('<li>'+inline(li(x))+'</li>' for x in buf)+'</ul>'); buf=[]
                    out.append('<p>'+inline(l)+'</p>')
            if buf: out.append('<ul>'+''.join('<li>'+inline(li(x))+'</li>' for x in buf)+'</ul>')
            continue
        if any(re.search(r'：(https?://|[\w.+-]+@)',l) for l in ls) or ls[0].startswith('#'):
            out.extend('<p>'+inline(l)+'</p>' for l in ls); continue
        out.append('<p>'+''.join(inline(l) for l in ls)+'</p>')
    return title,header,out,imgs
def body_chars(out):
    t=re.sub(r'<[^>]+>','',''.join(out)); t=re.sub(r'［[^］]+］','',t); t=re.sub(r'https?://[A-Za-z0-9:/._\-#?=&%@~+]+','',t)
    return len(re.sub(r'\s','',t))
def image_dir(p):
    a=sys.argv
    if '--images' in a: return os.path.abspath(a[a.index('--images')+1])
    return os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(p)),'..','images'))
if __name__=='__main__':
    p=sys.argv[1]; base=os.path.splitext(p)[0]; imgdir=image_dir(p)
    title,header,out,imgs=convert(open(p).read())
    open(base+'.html','w').write('<meta charset="utf-8">\n'+'\n'.join(out)+'\n')
    with open(base+'-images.txt','w') as f:
        f.write(f'# 「{title}」の画像一覧（画像の置き場所：{imgdir}/）\n')
        f.write('# 順番\tファイル名\t直前の見出し\tALT\tキャプション\n')
        if header: f.write(f'見出し画像\t{header[0]}\t（タイトルの上。見出し画像に設定）\t{title}の見出し画像\n')
        for i,(fn,c,a,cp) in enumerate(imgs,1): f.write(f'{i}\t{fn}\t{c}\t{a}\t{cp}\n')
    tags=sorted(set(re.findall(r'</?([a-z0-9]+)','\n'.join(out))))
    print('title',len(title),title); print('body images',len(imgs),'tags',tags,'chars(html,URL除く)',body_chars(out))
    n=body_chars(out); caps=sum(1 for x in imgs if x[3])
    gap=0;mx=0
    for b in out:
        if '［画像' in b or b.startswith('<p><a href'): mx=max(mx,gap); gap=0
        else: gap+=body_chars([b])
    mx=max(mx,gap)
    print(f'画像1枚あたり {n//max(1,len(imgs))}字 / キャプション {caps}/{len(imgs)}枚 / 画像・カードのない最長区間 {mx}字')
    missing=[fn for fn,*_ in imgs+([(header[0],0,0)] if header else []) if not os.path.exists(os.path.join(imgdir,fn))]
    print('画像フォルダにないファイル',missing)
