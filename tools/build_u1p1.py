# Builds u1p1.js (Unit 1 Part 1, secondary) from tools/u1p1-src.txt  ->  python3 tools/build_u1p1.py
import json,re,random,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
strip=lambda s:re.sub(r'\*\*|\+\+','',s)
story=[];cur=None
for l in open(R+'tools/u1p1-src.txt',encoding='utf-8').read().splitlines():
    if l.startswith('## '):
        k,t,e=[x.strip() for x in l[3:].split('|')];cur={'kind':k,'title':t,'en':e,'s':[]};story.append(cur);continue
    if not l.strip():continue
    f=[x.strip() for x in l.split(' || ')]
    en,ar=f[0],f[1];note=f[2] if len(f)>2 else ''
    cur['s'].append([en,strip(ar),note,ar])

EXTRA={'meanwhile':('Meanwhile','في الأثناء'),'stretcher':('stretcher','نقالة'),'ambulance':('ambulance','سيارة إسعاف'),'uniform':('uniform','زي موحد'),'department':('department','قسم'),'temperature':('temperature','حرارة / درجة الحرارة'),'wrist':('wrist','معصم'),'pale':('pale','شاحب'),'rhythm':('rhythm','إيقاع'),'grip':('grip','قبضة'),'medal':('medal','وسام / ميدالية'),'bridge':('bridge','جسر'),'lake':('lake','بحيرة'),'courage':('courage','شجاعة'),'grateful':('grateful','ممتن / شاكر'),'sighs':('sigh','يتنفس الصعداء / تنهيدة')}
used=[]
for p in story:
    for r in p['s']:
        for m in re.findall(r'\+\+(.+?)\+\+',r[0]):
            k=m.lower()
            assert k in EXTRA,k
            if EXTRA[k] not in used:used.append(EXTRA[k])
KEY=[["administer","يعطي علاج / يدير / ينفذ"],["medication","دواء / علاج"],["attention","انتباه / اهتمام / عناية"],["heartbreaking","مفجع / محزن"],["rollercoaster","تجربة مليئة بالتقلبات"],["paramedics","المسعفون"],["grab","يمسك بسرعة / يختطف"],["rewarding","مرضي / مجزي"],["victim","ضحية"],["consciousness","وعي / إدراك"],["kick off","يبدأ / يفتتح"],["challenge","تحدى / مواجهة / تحدي"],["buzz","ضجة / إثارة / يضج"],["fulfilled","محقق / مستوفى"],["colleague","زميل (في العمل)"],["chaos","فوضى"],["pulse","نبض"],["CPR","الإنعاش القلبي الرئوي"],["collapse","ينهار / يسقط / انهيار / فشل"],["shift","وردية عمل / تحول / يحول"]]
MAIN=[["document","يوثق / مستند / وثيقة / ملف"],["emergency","طوارئ"],["surgery","جراحة / عملية جراحية"],["procedure / measure","إجراء"],["chest","صدر"],["healthcare","الرعاية الصحية"],["critical","حاسم / ناقد / شديد الخطورة / عاجل"],["exhausted","منهك / مرهق جدا"],["patient","مريض / صبور"],["chart","رسم بياني / مخطط / يخطط"],["arise","يبدأ / ينشأ / يحدث"],["typical","نموذجي / تقليدي"],["ensure","يضمن / يتأكد من"],["reflect","يعكس"],["anxiously","بقلق / بترقب شديد"],["teamwork","العمل الجماعي"],["beep","يزمر / تزمير / يصفر"],["mentally","عقليا / ذهنيا"],["monitor","يراقب / شاشة / مراقب"],["progress","تقدم / تحسن / يتقدم"],["assist","يساعد"],["trade","تجارة / تبادل / يتاجر / يبدل"],["preparation","تحضير / إعداد"],["witness","يشهد / شاهد"],["regain","يسترد / يستعيد"],["contaminated","ملوث"],["duties","واجبات"],["handle","يتعامل مع / مقبض"],["compression","ضغط"],["disorder","اضطراب"],["relief","راحة / ارتياح"],["severe","شديد / قاسي / حاد"],["qualities","صفات / خصائص / سمات"],["relieve","يخفف (الألم)"],["complain","يشكو / يتذمر"],["lifeguard","منقذ سباحة"],["review","مراجعة / تقييم / يراجع"],["rush","يسرع / اندفاع / استعجال"],["elderly","مسن / كبير في السن"]]
IDI=[["spring into action","ينطلق للعمل بسرعة / يتحرك فورا"],["teamwork makes the dream work","التعاون سر النجاح"],["no pain, no gain","لا نجاح بدون تعب"],["go the extra mile","يبذل جهدا إضافيا"],["wouldn't trade it for anything","يعتبره أثمن ما يملك / لن يستبدله بأي شيء"]]
COL=[["administer medication","يعطي الدواء"],["give first aid / administer first aid","يقدم الإسعافات الأولية"],["perform operations / do operations","يجري عمليات"],["perform CPR / do CPR","يقوم بالإنعاش القلبي الرئوي"],["perform a task / do a task","يؤدي مهمة"],["check medical charts","يفحص السجلات الطبية"],["regain consciousness","يستعيد الوعي / يستفيق"],["pay attention to","ينتبه لـ"],["handle emergencies","يتعامل مع الحالات الطارئة"],["make efforts / exert efforts / do the best / try the best","يبذل جهودا"]]
EXP=[["have a sharp pain in","يشعر بألم حاد / يعاني من ألم شديد"],["give a reason why / for","يعطي سببا لـ"],["take care of / care for","يعتني بـ"],["a never-ending rollercoaster","حالة مليئة بتقلبات مستمرة"],["focus on / concentrate on","يركز على"],["recover from","يتعافى من / يسترد عافيته بعد"],["suffer from","يعاني من"],["take over","يتولى المسؤولية / يستلم المسؤولية"],["trade ... for / exchange ... for","يبادل ... بـ / يستبدل ... بـ"],["move on","يمضي قدما / يتجاوز"],["reflect on","يفكر بعمق / يتأمل في شيء"],["check up on","يتحقق من / يراقب"],["rely on / depend on / count on","يعتمد على"],["fall down","يسقط / يقع / ينهار"]]
DER=[["prepare","يحضر / يعد"],["preparation","تحضير / إعداد"],["preparatory","تحضيري / تمهيدي"],["attend","يحضر / يعتني"],["attention","انتباه / اهتمام"],["attentive","منتبه / مهتم"],["collapse","ينهار"],["collapse","انهيار / فشل"],["collapsible","قابل للانهيار"],["administer","يدير / ينفذ"],["administration","إدارة / حكم"],["administrative","إداري"]]
SYN=[["seize","يقبض على"],["snatch","ينتزع"],["clutch","يتشبث بـ"],["catch","يلتقط"],["give medicine","يعطي دواء"],["manage","يدبّر"],["run","يدير / يشغّل"],["care","عناية"],["notice","ملاحظة / انتباه"],["consideration","مراعاة"],["focus","تركيز"],["disorder","فوضى / اختلال"],["confusion","ارتباك"],["disruption","تعطيل"],["painful","مؤلم"],["sorrowful","حزين"],["tragic","مأساوي"],["upsetting","مزعج"],["satisfying","مرضٍ"],["fulfilling","مشبع"],["worthwhile","يستحق العناء"],["fall","يسقط"],["break down","ينهار"],["faint","يغمى عليه"],["pass out","يفقد الوعي"],["start","يبدأ"],["begin","يبدأ"],["launch","يطلق"],["open","يفتتح"],["awareness","وعي"],["alertness","يقظة"],["perception","إدراك"]]
ANT=[["release","يطلق / يحرر"],["let go","يترك"],["drop","يُسقط"],["neglect","يهمل"],["ignore","يتجاهل"],["withdraw","يسحب"],["disregard","عدم اكتراث"],["distraction","تشتّت"],["carelessness","لامبالاة"],["order","انتظام / ترتيب"],["stability","استقرار"],["harmony","انسجام"],["system","نظام"],["joyful","مبهج"],["heartwarming","يدفئ القلب"],["comforting","مطمئن"],["unsatisfying","غير مرضٍ"],["disappointing","مخيّب للآمال"],["frustrating","محبط"],["stand","يقف"],["rise","ينهض"],["remain","يبقى"],["recover","يتعافى"],["end","ينتهي"],["finish","ينهي"],["conclude","يختم"],["unconsciousness","فقدان الوعي"],["coma","غيبوبة"],["insensibility","انعدام الإحساس"]]
NOT=[["patient","مريض (اسم) / صبور (صفة)"],["patience","الصبر"],["challenge","تحدى / مواجهة / يتحدى"],["challenging","صعب / يشكل تحديا / مثير للتحدي"],["exhausted","مرهق (شعور الشخص)"],["exhausting","مرهق (سبب للإرهاق)"],["nursing","تمريض / رعاية"],["nursery","حضانة / غرفة للأطفال"],["anxious","يشعر بالقلق (صفة)"],["anxiety","القلق (اسم)"],["fulfil","يحقق / ينفذ / يفي / ينجز"],["fulfilled","محقق / مستوفى"],["check","يفحص / يتحقق من صحة أو سلامة أو صلاحية"],["investigate","يفحص / يتحقق من حقيقة / يحقق / يبحث"],["despite","بالرغم من (+ اسم / ing)"],["although","بالرغم من (+ جملة)"],["reason for","سبب لـ (+ اسم / ing)"],["reason why","سبب (+ جملة)"],["cause of","سبب لـ"],["cause ... to","يسبب / يجعل"],["surgery","جراحة"],["surgeon","جراح"],["award","مكافأة / منحة / يمنح (رسمية)"],["reward","مكافأة / مجازاة / يكافئ (ودّية)"],["rewarding","مجز / مرضي"],["ward","عنبر / جناح في المستشفى"],["consciousness","وعي / إدراك"],["conscious","واع / مدرك"],["consciously","عن وعي / عن قصد"],["conscience","ضمير"]]
DEF=[["shift","a set period of time that a person works (especially in hospitals, factories, etc.) (وردية عمل)"],["buzz","a feeling of excitement or energy; or the sound of many people talking or machines working (ضجة / إثارة)"],["administer","to give medicine or treatment to someone (يعطي علاج)"],["attention","care or notice given to someone or something (اهتمام / عناية)"],["victim","a person who has been hurt, killed, or affected by something bad like an accident or crime (ضحية)"],["chaos","a state of complete confusion and disorder (فوضى)"],["heartbreaking","very sad or upsetting (مفجع / محزن)"],["rewarding","giving a feeling of satisfaction or pleasure because you helped someone or achieved something good (مرضي / مجزي)"],["rollercoaster","a situation or experience with many ups and downs, often emotional (تجربة مليئة بالتقلبات)"],["collapse","fall down suddenly, usually because of illness or weakness (ينهار / يسقط فجأة)"],["grab","take or hold something quickly and strongly (يمسك بسرعة / يختطف)"],["chest","the front part of the body between the neck and the stomach (صدر)"],["pulse","the regular beating of the heart that you can feel on your wrist or neck (نبض)"],["CPR","an emergency procedure that uses chest compressions to help someone whose heart has stopped (الإنعاش القلبي الرئوي)"],["consciousness","the state of being awake and aware of what is happening around you (وعي / إدراك)"],["paramedics","medical professionals who give emergency care and take people to hospital by ambulance (المسعفون)"]]
vocab=[{"name":"Key Vocabulary","w":KEY},{"name":"Main Vocabulary","w":MAIN},{"name":"Idioms","w":IDI},{"name":"Collocations","w":COL},{"name":"Expressions & Prepositions","w":EXP},{"name":"Derivatives","w":DER},{"name":"Synonyms","w":SYN},{"name":"Antonyms","w":ANT},{"name":"Notice the Difference","w":NOT},{"name":"Definitions","w":DEF},{"name":"كلمات مضافة","w":[[e,a] for e,a in used],"extra":True}]
# synonym / antonym families (key word, arabic, synonyms, antonyms)
S=dict(SYN);A=dict(ANT)
sa=[["grab","يمسك بسرعة / يختطف",["seize","snatch","clutch","catch"],["release","let go","drop"]],
["administer","يعطي علاج / يدير",["give medicine","manage","run"],["neglect","ignore","withdraw"]],
["attention","انتباه / عناية",["care","notice","consideration","focus"],["disregard","distraction","carelessness"]],
["chaos","فوضى",["disorder","confusion","disruption"],["order","stability","harmony","system"]],
["heartbreaking","مفجع / محزن",["painful","sorrowful","tragic","upsetting"],["joyful","heartwarming","comforting"]],
["rewarding","مرضي / مجزي",["satisfying","fulfilling","worthwhile"],["unsatisfying","disappointing","frustrating"]],
["collapse","ينهار / يسقط",["fall","break down","faint","pass out"],["stand","rise","remain","recover"]],
["kick off","يبدأ / يفتتح",["start","begin","launch","open"],["end","finish","conclude"]],
["consciousness","وعي / إدراك",["awareness","alertness","perception"],["unconsciousness","coma","insensibility"]]]
sa=[[k,a,[[x,S[x]] for x in sy],[[x,A[x]] for x in an]] for k,a,sy,an in sa]
# pairs: distractors come only from the other two clusters so they never overlap in meaning
cl={'grab':0,'administer':0,'collapse':0,'kick off':0,'attention':1,'chaos':1,'consciousness':1,'heartbreaking':2,'rewarding':2}
rnd=random.Random(11);pairs=[]
for k,a,sy,an in sa:
    pool=[x for k2,_,s2,n2 in sa if cl[k2]!=cl[k] for x in [w for w,_ in s2]+[w for w,_ in n2] if x not in('confusion','disruption','disorder')]
    for t,lst in(('s',sy),('a',an)):
        for w,ar in lst: pairs.append([k,w,t,rnd.sample(pool,4)])
for p in pairs:
    p[1],p[3]=p[1],p[3]
notice=[]
def ex(word,pat):
    for p in story:
        for r in p['s']:
            if pat in r[0]:
                en=re.sub(r'\*\*|\+\+','',r[0]);ar=r[1]
                i=en.lower().find(pat.lower())
                return en
    raise KeyError(pat)
NOTICE=[ [("patient","I am {patient} with her","أنا صبورة معها"),("patience","{patience} is a nurse's best tool","الصبر أفضل أدوات الممرضة")],
[("challenge","Each day brings a new {challenge}","كل يوم يحمل تحديًا جديدًا"),("challenging","This job is too {challenging} for me","هذه الوظيفة صعبة ومثيرة للتحدي بالنسبة إليّ")],
[("exhausted","Hana feels {exhausted}","تشعر هناء بأنها منهكة"),("exhausting","the long shift is {exhausting}","الوردية الطويلة مرهقة")],
[("nursing","{Nursing} is not easy","التمريض ليس سهلًا"),("nursery","My sister Mariam works in a {nursery}","أختي مريم تعمل في حضانة أطفال")],
[("anxious","Hana is {anxious}","هناء قلقة"),("anxiety","her {anxiety} grows by the minute","قلقها يزداد كل دقيقة")],
[("fulfil","I {fulfil} my duty every day","أفي بواجبي كل يوم"),("fulfilled","I feel {fulfilled}","أشعر بأنني محقِّقة لذاتي")],
[("check","Let us {check} the medical charts","هيا نفحص السجلات الطبية"),("investigate","The manager will {investigate} why the water is dirty","ستُجري المديرة تحقيقًا لمعرفة سبب اتساخ الماء")],
[("despite","{Despite} the chaos, I stay calm","رغم الفوضى أبقى هادئة"),("although","{Although} her hands shake, she does not stop","مع أن يديها ترتجفان، لا تتوقف")],
[("reason for","My {reason for} staying is simple","سببي في البقاء بسيط"),("reason why","Can you give a {reason why} you stay?","هل تستطيعين أن تعطيني سببًا يجعلك تبقين؟")],
[("cause of","What is the {cause of} this pain?","ما سبب هذا الألم؟"),("cause ... to","the pain {causes} him to shake","الألم يجعله يرتجف")],
[("surgery","recovering from {surgery}","يتعافى من عملية جراحية"),("surgeon","Dr. Mona, our {surgeon}, rushes in","تندفع الدكتورة منى، جرّاحتنا، إلى الغرفة")],
[("award","The manager {awards} Hana a medal","تمنح المديرة هناء وسامًا"),("reward","his smile is the best {reward}","ابتسامته أفضل مكافأة"),("rewarding","Nursing is a {rewarding} job","التمريض مهنة مجزية"),("ward","The {ward} is quiet now","العنبر هادئ الآن")],
[("consciousness","Slowly, he regains {consciousness}","ببطء يستعيد وعيه"),("conscious","He is {conscious} of the room","هو مدرك لما حوله"),("consciously","he {consciously} squeezes my hand","ويضغط يدي عن قصد"),("conscience","My {conscience} is clear","ضميري مرتاح")]]
NA=dict(NOT)
for g in NOTICE: notice.append([[w,NA[w],e,a] for w,e,a in g])
gaps=[["Every morning, my ____ kicks off at seven.","shift","ward","chest"],["I ____ medication to my patients.","administer","reflect","rush"],["I pay ____ to every detail.","attention","pulse","relief"],["A nurse must never ____ a patient.","neglect","ensure","document"],["Hana is ____, and her anxiety grows.","anxious","exhausting","contaminated"],["The long shift is ____.","exhausting","exhausted","anxiously"],["My ____ for staying is simple.","reason","cause","relief"],["He has a sharp pain ____ his chest.","in","on","from"],["He suffers ____ a heart disorder.","from","of","in"],["I ____ his wrist and feel his pulse.","grab","release","drop"],["The pain ____ him to shake.","causes","reasons","collapses"],["Hana nearly ____ down.","breaks","rushes","trades"],["I ____ into action.","spring","handle","arise"],["I ____ CPR, pushing on his chest.","perform","pay","exert"],["When I am tired, Hana ____ over.","takes","gives","makes"],["Slowly, he ____ consciousness.","regains","witnesses","complains"],["He is ____ of the room.","conscious","conscience","consciously"],["He ____ squeezes my hand.","consciously","conscious","consciousness"],["The water is ____.","contaminated","critical","typical"],["The manager will ____ why the water is dirty.","investigate","relieve","monitor"],["____ the chaos, I stay calm.","Despite","Although","Because"],["____ her hands shake, she does not stop.","Although","Despite","During"],["Nursing is a ____ job.","rewarding","reward","award"],["The ____ is quiet now.","ward","award","reward"],["I ____ on my colleagues.","rely","pay","focus"],["We ____ care of people.","take","make","do"],["I wouldn't ____ it for anything.","trade","grab","beep"],["I must ____ his pain.","relieve","review","arise"],["Our ____ team handles emergencies.","healthcare","surgery","typical"]]
fam=[[["prepare","يحضّر","v",1],["preparation","تحضير / إعداد","n",1],["preparatory","تحضيري","adj",1],["prepared","مستعد","adj",0]],
[["attend","يحضر / يعتني","v",1],["attention","انتباه","n",1],["attentive","منتبه","adj",1],["attentively","بانتباه","adv",0]],
[["collapse","ينهار","v",1],["collapse","انهيار / فشل","n",1],["collapsible","قابل للانهيار","adj",1],["collapsed","منهار","adj",0]],
[["administer","يدير / يعطي علاجًا","v",1],["administration","إدارة","n",1],["administrative","إداري","adj",1],["administrator","مدير","n",0]],
[["anxious","قلق","adj",1],["anxiety","القلق","n",1],["anxiously","بقلق","adv",1]],
[["conscious","واع","adj",1],["consciously","عن وعي","adv",1],["consciousness","وعي","n",1],["unconscious","فاقد الوعي","adj",0],["unconsciousness","فقدان الوعي","n",1]],
[["exhaust","يرهق","v",0],["exhausted","منهك","adj",1],["exhausting","مرهق","adj",1],["exhaustion","إرهاق","n",0]],
[["reward","يكافئ / مكافأة","v/n",1],["rewarding","مجزٍ","adj",1],["rewarded","مكافَأ","adj",0]],
[["fulfil","يحقق","v",1],["fulfilled","محقق","adj",1],["fulfilling","مشبع","adj",1],["fulfilment","تحقيق","n",0]],
[["relieve","يخفف","v",1],["relief","راحة","n",1],["relieved","مرتاح","adj",0]],
[["patient","صبور / مريض","adj/n",1],["patience","الصبر","n",1],["patiently","بصبر","adv",0]]]
PQ=[{"q":"إيه الفكرة الأساسية اللي القصة بتدور حواليها؟","o":["الشغل الصعب بيبقى مجزي لما نصبر ونتعاون ونبذل جهد زيادة","الأحسن إن الواحد يسيب أي شغل فيه تعب","الممرضة لازم تشتغل لوحدها","الفوضى مالهاش حل"],"a":0,"w":"هناء كانت عايزة تسيب التمريض، لكن التعاون وإنقاذ المريض خلّوها تقتنع إن المهنة تستاهل."},
{"q":"ليه هناء فكرت تسيب التمريض؟","o":["لأنها حسّت إن الوردية مرهقة والشغل مليان تقلبات ومخاوف","لأن أجرها قليل","لأن مديرتها زعلت منها","لأنها سافرت"],"a":0,"w":"هناء كانت منهكة وقلقانة وشايفة التمريض تجربة مليئة بالتقلبات."},
{"q":"إيه اللي حصل لما حالة السيد رامي ساءت؟","o":["سارة اتحركت فورًا وعملت إنعاش قلبي رئوي وهناء ساعدتها","سارة سابته وراحت تاخد قهوة","استنّوا لحد ما يفوق لوحده","هناء لوحدها عالجته"],"a":0,"w":"سارة انطلقت للعمل بسرعة، وهناء ساعدتها وتولّت الضغطات لما تعبت."},
{"q":"إيه اللي اتغيّر عند هناء في الآخر؟","o":["اقتنعت إن الشغل مجزي ومش هتستبدله بأي حاجة","قررت تشتغل في مكتب","قررت تسيب الفريق","قررت إنها مش هتتعب تاني"],"a":0,"w":"هناء قالت إنها مش هتستبدل المهنة بأي شيء، لأن ابتسامة المريض أحلى مكافأة."},
{"q":"إيه معنى «Teamwork makes the dream work»؟","o":["التعاون هو سر النجاح","الحلم بيتحقق لوحده","الشغل الفردي أسرع","الأحلام مالهاش لازمة"],"a":0,"w":"الفريق لما يتعاون بينجح في أصعب المواقف، زي ما حصل مع سارة وهناء."}]
ABOUT="تبدأ الممرضة سارة وردية طويلة في مستشفى يضجّ بالحياة، وتستقبل زميلة جديدة قلقة تفكر في ترك المهنة. وفجأة يشعر مريض مسنّ بألم حاد في صدره وينهار أمام أعينهما. فهل تكفي الدقائق الحاسمة لإنقاذه؟ وماذا ستقرر زميلتها الجديدة بعد يوم لا ينساه أحد؟"
D={"story":story,"vocab":vocab,"pairs":pairs,"notes":[],"sa":sa,"notice":notice,"gaps":gaps,"fam":fam,"audio":{}}
dump=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
open(R+'u1p1.js','w',encoding='utf-8').write('const D4='+dump(D)+';\nconst PQ4='+dump(PQ)+';\nconst ABOUT4='+dump(ABOUT)+';\n')
print('sentences',sum(len(p['s']) for p in story),'pairs',len(pairs),'extras',len(used),'notice',len(notice),'gaps',len(gaps))
