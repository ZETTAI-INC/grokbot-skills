---
name: shokai-douga
description: >-
  ナレーション付きの紹介動画・解説動画（縦9:16・横16:9、SNS・note・会社サイト・セミナー冒頭向け）を、台本の確認から書き出し・点検・納品まで作るとき。無料の
  edge-tts と自作BGMで動くスクリプト入り。
---
# ナレーション付きの紹介動画をつくる（縦9:16・横16:9）

用途はSNS・note・会社サイト・セミナーの冒頭。HTMLとCSSで場面を作り、無料の edge-tts で声を作り、1コマずつ撮影して ffmpeg で書き出す。料金と規約は2026年11月時点の内容なので、提案する前に公式ページで確かめる。

## 1. 聞くこと（1つずつ、選択肢で）
- 動画の種類（リール・ショート／会社案内／サービス紹介／CM風／解説）と使う場所
- 向き（縦／横／両方）と長さの目安
- いちばん伝えたいことを一文で。締めの一言と問い合わせ先のURL
- 見る人（誰が、どんな場面で見るか）
- 声の雰囲気（落ち着き／明るく元気／テンポよく力強い）と音楽の有無
- ロゴ、色、使ってよい写真や画面
- 使ってよい数字と出どころ。出どころがなければ数字を使わない

## 2. 種類ごとの型
| 種類 | 尺 | 場面数 | 1カット | 声の速さ | 構成 |
|---|---|---|---|---|---|
| リール・ショート | 15〜45秒 | 6〜12 | 2〜4秒 | 速め（1分330〜380字） | つかみ→中身3点まで→行動 |
| 会社案内 | 60〜120秒 | 10〜14 | 3〜5秒 | 1分300字前後 | 課題→事業→強み→人→目指す姿→行動 |
| サービス紹介 | LP 60〜90秒／広告 15〜30秒 | 8〜12 | 3〜5秒 | 基準〜やや速め | 課題→解決を一文で→利用場面→行動 |
| CM風 | 15／30／60秒 | 3〜5／5〜8／8〜12 | 1.5〜3秒 | 15秒で約60字まで | 課題→商品と良さ→締め |
| 解説 | 1.5〜3分 | 12〜15 | 4〜6秒 | 基準 | 結論→理由→例→手順→行動 |

## 3. 台本（作る前に必ず確認してもらう）
- 1場面に1メッセージ。1文は20字くらいまで。強調は1文に1か所。
- 最初の1.5秒に、動き・大きな文字（0.2秒以内）・見る人に関係する損得をそろえる。「〜で悩んでいませんか？」やあいさつで始めない。つかみは3案出して選んでもらう。
- 声の強さの山を1〜2か所決める。つかみは強く、説明は中くらい、締めはゆっくり。
- 読み上げ文（say）、画面の大きな文字（title）、字幕（sub）を分けて持つ。社名・英字・数字は読み方をひらがなで書く（例：37%→さんじゅうななパーセント）。
- 台本と画面の流れ（場面ごとの title・sub・say の表）を見せ、OKをもらってから作る。
- 人が読む日本語なので yomiyasu-rules で見直す。解説ではAIっぽい言い切りや決め台詞を使わない。根拠のない最上級（No.1、日本一）、誇張、確かめられない効果は書かない。
- 大きな文字と字幕に英語を使わない。社外の人の名前・電話番号・アカウントは出さない（写るならぼかす）。

## 4. 声
| 声 | 使う場面 | 商用 | 必要なもの |
|---|---|---|---|
| edge-tts 七海（ja-JP-NanamiNeural）・圭太（ja-JP-KeitaNeural） | 基本。下書き・試作・社内用 | 確認されていないので、商用の納品には使わない | なし（無料・登録不要） |
| Azure AI Speech（同じ声） | 無料で商用納品するとき | 可。無料枠は月50万字 | Azureのキー |
| Fish Audio／ElevenLabs | 声の質を上げたいとき | 有料プランは可、無料は不可 | 使う人がつないだときだけ。キーはシークレットの入力欄で受け取る |

- 落ち着いた声は速さ−2%。明るい声は速さ＋9%、高さ＋12Hz。
- 有料の声は、使う人が自分でつないだときだけ使う。こちらから課金や登録はしない。
- 商用で公開する動画なら、納品前に Azure か有料の声で作り直すことを伝える。
- Fish Audio の S2 系は角かっこの感情タグ（[excited] [confident] [emphasis]、山場だけ [shouting]）。丸かっこは旧モデルの書き方で効かない。

## 5. 画面
- 同じ画を5秒より長く止めない（解説は6秒まで）。寄る・引く・差し替える・数字を出す、のどれかを入れる。切り替えは声の切れ目に置く。
- 書体は商用で使える角ゴシックの太字（Noto Sans JP など）。白文字に影か半透明の黒帯。
- 字幕は縦で1行10〜13字、横で13〜16字、2行まで。改行は文節で入れ、数字と単位・社名は分けない（sub に \n を入れて改行を指定する）。
- 縦の安全域：上290px、下680px、左120px、右200pxにアプリの表示が重なる。大事な文字はこの内側。横は四辺5%を空ける。
- 本物の写真や画面を優先する。作った画面には「画面はイメージです」と出す。
- 下のスクリプトは最小の型（場面ごとの大きな文字＋字幕＋寄り）。写真や図を入れるときは video.html の section の中に足す。

## 6. 音
- BGMはネットの素材を使わず、スクリプトの自作ビートを使う（権利の心配がない）。
- BGMは声より約17dB下げ、話している間はさらに下げ、最後の3秒で消す。
- 全体は −14 LUFS（±1）、真のピーク −1 dBTP 以下（loudnorm を2回）。
- 効果音を足すなら要所だけ。出どころと商用の可否を報告に書く。

## 7. 作り方（スクリプト）
作業用フォルダを作り、次の3つを置く。準備は1回だけ：
`pip install edge-tts numpy` と `npm i playwright && npx playwright install chromium`（ffmpeg が必要。Chrome が入っていれば `CHROME=/path/to/chrome` でも動く）。

### script.json（例）
```json
{"size":[1080,1920],"voice":"ja-JP-NanamiNeural","rate":"+9%","pitch":"+12Hz","bgm":true,
 "scenes":[
  {"title":"見積もりが\nその日に届く","say":"見積もりが、その日のうちに届きます。","sub":"見積もりが\nその日のうちに届きます"},
  {"title":"写真1枚で\n金額が出る","say":"写真を一枚送るだけで、金額が出ます。","sub":"写真を1枚送るだけで\n金額が出ます"},
  {"title":"まずは\n無料で試す","say":"まずは無料で、試してみてください。","sub":"まずは無料で\n試してみてください"}]}
```
横なら `"size":[1920,1080]`、落ち着いた声なら `"rate":"-2%","pitch":"+0Hz"`。

### make.py（声・BGM・音量・画面HTMLを作る）
```python
# 使い方: python make.py script.json → out/mix.wav, out/video.html, out/timeline.json
import asyncio, json, os, subprocess, sys, wave, html
import numpy as np, edge_tts
S=json.load(open(sys.argv[1])); W,H=S['size']; OD='out'; os.makedirs(OD,exist_ok=True)
GAP=0.35  # 場面のあいだの間（秒）
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
async def main():
    for i,sc in enumerate(S['scenes']):
        await edge_tts.Communicate(sc['say'],S.get('voice','ja-JP-NanamiNeural'),rate=S.get('rate','+0%'),pitch=S.get('pitch','+0Hz')).save(f'{OD}/s{i:02d}.mp3')
asyncio.run(main())
t=0.2; tl=[]
for i,sc in enumerate(S['scenes']):
    d=dur(f'{OD}/s{i:02d}.mp3'); tl.append(dict(s=round(t,3),d=round(d+GAP,3),voice=round(d,3))); t+=d+GAP
TOT=round(t+0.8,3); json.dump(dict(total=TOT,scenes=tl),open(f'{OD}/timeline.json','w'))
ins=[];fl=[]
for i,x in enumerate(tl):
    ins+=['-i',f'{OD}/s{i:02d}.mp3']; ms=int(x['s']*1000)
    fl.append(f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms},apad=whole_dur={TOT}[a{i}]')
fl.append(''.join(f'[a{i}]' for i in range(len(tl)))+f'amix=inputs={len(tl)}:normalize=0:duration=first[o]')
subprocess.check_call(['ffmpeg','-y','-v','error',*ins,'-filter_complex',';'.join(fl),'-map','[o]','-t',str(TOT),f'{OD}/voice.wav'])
# 自作BGM（118BPM、C-G-Am-F）
SR=48000; b=60/118; n=int(TOT*SR); m=np.zeros(n); tt=lambda d:np.arange(int(d*SR))/SR
def add(x,at,g):
    i=int(at*SR); j=min(n,i+len(x))
    if j>i: m[i:j]+=x[:j-i]*g
kt=tt(.3); kick=np.sin(2*np.pi*np.cumsum(45+90*np.exp(-kt*28))/SR)*np.exp(-kt*11)
hat=np.random.default_rng(1).standard_normal(int(.04*SR))*np.exp(-tt(.04)*90)
ch=[[261.6,329.6,392],[196,246.9,293.7],[220,261.6,329.6],[174.6,220,261.6]]
for k in range(int(TOT/(4*b))+1):
    t0=k*4*b; c=ch[k%4]
    add(sum(np.sin(2*np.pi*f*tt(4*b)) for f in c)/3*np.exp(-tt(4*b)*0.6),t0,.12)
    for q in range(4): add(kick,t0+q*b,.7)
    for q in range(8): add(hat,t0+q*b/2,.05)
    for q in range(8): add(np.sin(2*np.pi*c[q%3]*2*tt(.15))*np.exp(-tt(.15)*20),t0+q*b/2+b/4,.06)
m/=np.abs(m).max()+1e-9; m*=.8; f=int(SR*1); m[:f]*=np.linspace(0,1,f); f=int(SR*3); m[-f:]*=np.linspace(1,0,f)
w=wave.open(f'{OD}/bgm.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m*32767).astype('<i2').tobytes()); w.close()
src=f'{OD}/voice.wav'
if S.get('bgm',True):
    subprocess.check_call(['ffmpeg','-y','-v','error','-i',src,'-i',f'{OD}/bgm.wav','-filter_complex',
     '[1:a]aformat=channel_layouts=stereo,volume=-17dB[bg];[0:a]asplit[v][sc];[bg][sc]sidechaincompress=threshold=0.04:ratio=5:attack=30:release=280[d];[v][d]amix=inputs=2:normalize=0:duration=first[o]',
     '-map','[o]',f'{OD}/pre.wav']); src=f'{OD}/pre.wav'
r=subprocess.run(['ffmpeg','-v','info','-i',src,'-af','loudnorm=I=-14:TP=-1:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(r[r.rfind('{'):r.rfind('}')+1])
subprocess.check_call(['ffmpeg','-y','-v','error','-i',src,'-af',f"loudnorm=I=-14:TP=-1:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=48000",'-ar','48000',f'{OD}/mix.wav'])
tate=H>W; pad='290px 200px 680px 120px' if tate else '54px 96px 54px 96px'
big=int(W*(0.11 if tate else 0.06)); subpx=int(W*(0.05 if tate else 0.03))
br=lambda s: html.escape(s).replace(chr(10),'<br>')
secs=''.join(f'<section class=sc data-s={x["s"]} data-d={x["d"]}><h1>{br(sc["title"])}</h1></section>' for sc,x in zip(S['scenes'],tl))
subs=''.join(f'<div class=sub data-a={x["s"]} data-b={x["s"]+x["voice"]+0.1}>{br(sc["sub"])}</div>' for sc,x in zip(S['scenes'],tl))
open(f'{OD}/video.html','w').write(f'''<!doctype html><meta charset=utf-8><style>
body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;background:#0f1420;font-family:"Noto Sans JP","Noto Sans CJK JP",sans-serif}}
.sc{{position:absolute;inset:0;padding:{pad};display:flex;align-items:center;justify-content:center;box-sizing:border-box;background:radial-gradient(circle at 30% 20%,#2b4a8a,#0f1420 70%)}}
h1{{color:#fff;font-weight:900;font-size:{big}px;line-height:1.25;text-align:center;margin:0;text-shadow:0 6px 24px #0008}}
.sub{{position:absolute;left:{120 if tate else 96}px;right:{200 if tate else 96}px;bottom:{700 if tate else 70}px;display:none;justify-content:center;color:#fff;font-weight:700;font-size:{subpx}px;text-align:center;background:#000a;border-radius:12px;padding:10px 20px}}
</style>{secs}{subs}<script>
const sc=[...document.querySelectorAll('.sc')],sb=[...document.querySelectorAll('.sub')];
const eo=x=>1-Math.pow(1-Math.min(1,Math.max(0,x)),3); window.TOTAL={TOT};
window.seek=T=>{{for(const e of sc){{const t=T-e.dataset.s,on=t>=0&&t<+e.dataset.d;e.style.display=on?'flex':'none';if(!on)continue;
 const h=e.querySelector('h1');h.style.opacity=Math.min(1,t/0.12);h.style.transform=`scale(${{1.6-0.6*eo(t/0.25)+0.04*t/e.dataset.d}})`;}}
 for(const e of sb)e.style.display=(T>=e.dataset.a&&T<e.dataset.b)?'flex':'none';}};seek(0);
</script>''')
print('total',TOT,'s')
```

### render.js（1コマずつ撮って mp4 に書き出す）
```js
// 使い方: node render.js out/video.html 1080 1920 out/mix.wav out/final.mp4 [--preview]
const {chromium}=require('playwright');const {spawn}=require('child_process');const path=require('path');const fs=require('fs');
const [html,W,H,wav,out,mode]=process.argv.slice(2);const FPS=30;
(async()=>{const b=await chromium.launch(process.env.CHROME?{executablePath:process.env.CHROME}:{});
const p=await b.newPage({viewport:{width:+W,height:+H}});
await p.goto('file://'+path.resolve(html));await p.evaluate(()=>document.fonts.ready);
const T=await p.evaluate(()=>window.TOTAL);
if(mode==='--preview'){fs.mkdirSync('preview',{recursive:true});for(let t=0.5;t<T;t+=1.5){await p.evaluate(t=>seek(t),t);await p.screenshot({path:`preview/${t.toFixed(1).padStart(5,'0')}.png`});}await b.close();return;}
const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate',''+FPS,'-c:v','mjpeg','-i','-','-i',wav,
 '-c:v','libx264','-profile:v','high','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709',
 '-r',''+FPS,'-g','15','-bf','2','-crf','18','-maxrate','16M','-bufsize','32M','-c:a','aac','-b:a','320k','-ar','48000','-movflags','+faststart','-shortest',out],{stdio:['pipe','inherit','inherit']});
for(let f=0;f<Math.ceil(T*FPS);f++){await p.evaluate(t=>seek(t),f/FPS);const buf=await p.screenshot({type:'jpeg',quality:95});
 if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('done',out);})();
```

### 流れ
1. `python make.py script.json`
2. `node render.js out/video.html 1080 1920 out/mix.wav out/final.mp4 --preview` で静止画を出し、ffmpeg の hstack などで一覧画像を作って見る。はみ出し・変な改行があれば script.json を直して1に戻る。
3. `node render.js out/video.html 1080 1920 out/mix.wav out/final.mp4`（横は 1920 1080）
4. 点検：`ffprobe -v error -show_entries stream=codec_name,pix_fmt,color_space,r_frame_rate -of compact out/final.mp4` と `ffmpeg -i out/final.mp4 -af ebur128=peak=true -f null -`

## 8. 納品前の点検（毎回埋める。確かめられない項目は「未確認」）
1. 最初の1.5秒に動き・大きな文字・損得がある
2. 数字すべてに出どころがある
3. 社名・英字・数字に読み方の指定がある
4. 文章を yomiyasu-rules で見直した
5. 読み間違い0件（文字起こしの道具があれば音声を文字にして台本と照らす）
6. 商用なら edge-tts を使っていない
7. 全場面の静止画一覧で、はみ出し・折り返し・重なり・切れが0件
8. 大事な文字が安全域の内側
9. 字幕の字数と表示時間が基準内
10. 同じ画が5秒（解説6秒）を超えない
11. −14 LUFS（±1）、ピーク −1 dBTP 以下
12. H.264 High、yuv420p、BT.709、30fps、AAC 48kHz
13. 締めのURL・読み取りコードが実際に開く
14. 音源の出どころと商用可否を報告に書いた

## 9. 納品
- mp4 を渡し、長さ・形式・使った声と音源・数字の出どころ・点検表・残る課題を短く報告する。
- 品質を上げる連携先（Azure、有料の声など）は1〜2個だけ提案する。料金は公式ページで確かめてから伝える。

## 10. やらないこと
- 投稿、公開、送信、共有リンクの作成、課金、アカウント登録を、依頼主のOKなしにしない。
- 削除をしない。有料素材を買わない。
- 許可のない人の声をクローンしない。他人・有名人・キャラクターの声や顔、他社のロゴを無断で使わない。
- 出どころのない数字、根拠のない最上級、権利の分からない音楽や画像を使わない。
- APIキーをチャットに貼らせない。シークレットの入力欄で受け取る。
- 頼まれていない定期チェックを作らない。
