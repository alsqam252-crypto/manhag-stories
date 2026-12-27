# Usage: python3 tools/record_sec.py u1p1|u1p2|u2p1  (secondary). Run from a folder holding kokoro-v1.0.onnx, voices-v1.0.bin and ar/vits-piper-ar_JO-kareem-medium (GitHub releases), then: python3 tools/dl.py {LID}
import json,re,os,subprocess,numpy as np,librosa,sys,warnings
warnings.filterwarnings('ignore')
LID=sys.argv[1];N={'u1p1':4,'u1p2':5,'u2p1':6,'u2p2':7,'u3p1':8}[LID]
from kokoro_onnx import Kokoro
from piper import PiperVoice, SynthesisConfig
R='/home/claude/manhag-stories/';SR=24000
def normK(t): t=re.sub(r'\*\*|\+\+','',t).lower(); t=re.sub(r'[.,;:!?()]','',t); t=re.sub('[“”"‘]','',t).replace('’',"'"); return re.sub(r'\s+',' ',t).strip()
def normA(t): t=re.sub('[ً-ٰٟـ]','',t); t=re.sub(r'[.,،؛؟?!:;()«»"\'“”‘’\-]','',t); return re.sub(r'\s+',' ',t).strip()
def plain(s): return re.sub(r'\*\*|\+\+','',s)
_s=open(R+LID+'.js',encoding='utf-8').read()
_j=json.JSONDecoder().raw_decode
D=_j(_s[_s.index(f'const D{N}=')+9:])[0]
W={'D':D,'pq':_j(_s[_s.index(f'const PQ{N}=')+10:])[0],'about':_j(_s[_s.index(f'const ABOUT{N}=')+13:])[0]}
sents=[plain(r[0]) for p in D['story'] for r in p['s']]
extra=[w for g in D['vocab'] for w,a in g['w']]+[x[0] for s in D['sa'] for x in [[s[0]]]+s[2]+s[3]]+[x[0] for f in D['fam'] for x in f]+[x for n in D['notice'] for r in n for x in (r[0],r[2].replace('{','').replace('}',''))]+[g[0].replace('____',g[1]) for g in D['gaps']]+[re.sub(r'\s*\([^)]*\)\s*$','',a) for g in D['vocab'] if g['name']=='Definitions' for w,a in g['w']]+[x for p in D['pairs'] for x in [p[0],p[1]]+p[3]]+[o for g in D['gaps'] for o in g[1:]]+[plain(m) for p in D['story'] for r in p['s'] for m in re.findall(r'\*\*(.+?)\*\*',r[0])]+[m for s in sents for m in re.findall(r"[A-Za-z][A-Za-z'’\-]*",s)]+['Hello, this is a sound test.']
en={}
for t in sents+extra: en.setdefault(normK(t),t)
skeys=[normK(t) for t in sents]
arp=[r[1] for p in D['story'] for r in p['s']]+[p['kind']+' '+p['title'] for p in D['story']]
TF=R+f'tools/tash-sec-{LID}.txt'
if not os.path.exists(TF):
    from piper_tts.tashkeel import TashkeelDiacritizer
    _d=TashkeelDiacritizer();open(TF,'w',encoding='utf-8').write('\n'.join(_d(a) for a in arp)+'\n')
T=open(TF,encoding='utf-8').read().strip().split('\n')
assert len(T)==len(arp),(len(T),len(arp))
ar={}
for a,t in zip(arp,T):
    assert normA(a)==normA(t),(normA(a),normA(t))
    ar[normA(a)]=t
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
pv=PiperVoice.load('ar/vits-piper-ar_JO-kareem-medium/ar_JO-kareem-medium.onnx',config_path='ar/vits-piper-ar_JO-kareem-medium/ar_JO-kareem-medium.onnx.json')
pv.use_tashkeel=False
def trim(a): return librosa.effects.trim(a,top_db=45)[0]
def sprite(items,synth,nfiles,prefix,suffix,outdir):
    os.makedirs(R+outdir,exist_ok=True);keys=list(items);per=int(np.ceil(len(keys)/nfiles));files=[];km={}
    pad=np.zeros(int(.08*SR),np.float32);gap=np.zeros(int(.2*SR),np.float32)
    for fi in range(nfiles):
        buf=[gap];n=len(gap)
        for key in keys[fi*per:(fi+1)*per]:
            c=np.concatenate([pad,trim(synth(items[key])).astype(np.float32),pad])
            km[key]=[fi,round(n/SR,3),round(len(c)/SR,3)];buf+=[c,gap];n+=len(c)+len(gap)
        name=f'{outdir}/{prefix}{fi if prefix=="a" else ""}{suffix}.mp3'
        x=np.concatenate(buf);x=np.clip(x,-1,1)
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','48k',R+name],input=x.astype(np.float32).tobytes(),check=True);files.append(name)
    return {'files':files,'k':km}
VO=sys.argv[2] if len(sys.argv)>2 else 'nmf'   # which English voices to record now; existing ones in the js are kept
audio=dict(D.get('audio') or {})
for v,name,base in (('n','am_fenrir',.93),('m','am_michael',.95),('f','af_heart',.94)):
    if v not in VO: continue
    def syn(sp):
        def f(t):
            t=t.replace(' - ',', ')
            if ' ' not in t and t[-1] not in '.!?': t+='.'
            return k.create(t,voice=name,speed=max(.5,min(2,base*sp)),lang='en-us')[0]
        return f
    A=sprite(en,syn(1),2,'a','_1',f'audio/{LID}/{v}')
    A['tiers']={s:sprite({x:en[x] for x in skeys},syn(float(s)),1,f's{int(float(s)*100)}','_1',f'audio/{LID}/{v}') for s in ('0.7','1.4')}
    audio[v]=A;print(v,len(A['k']),flush=True)
def asyn(sp):
    def f(t):
        a=np.concatenate([c.audio_float_array for c in pv.synthesize(t,SynthesisConfig(length_scale=.97/sp))])
        return librosa.resample(a,orig_sr=pv.config.sample_rate,target_sr=SR)
    return f
if 'ar' not in audio:
    A=sprite(ar,asyn(1),1,'a','_1',f'audio/{LID}/ar')
    A['tiers']={s:sprite(ar,asyn(float(s)),1,f's{int(float(s)*100)}','_1',f'audio/{LID}/ar') for s in ('0.5','0.7','1.4','2.0')}
    audio['ar']=A;print('ar',len(A['k']))

D['audio']=audio
dump=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
open(R+LID+'.js','w',encoding='utf-8').write(f'const D{N}='+dump(D)+f';\nconst PQ{N}='+dump(W['pq'])+f';\nconst ABOUT{N}='+dump(W['about'])+';\n')
