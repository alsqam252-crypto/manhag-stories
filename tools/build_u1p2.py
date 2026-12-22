# Builds u1p2.js (Unit 1 Part 2, secondary) from tools/u1p2-src.txt  ->  python3 tools/build_u1p2.py
import json,re,random,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
strip=lambda s:re.sub(r'\*\*|\+\+','',s)
story=[];cur=None
for l in open(R+'tools/u1p2-src.txt',encoding='utf-8').read().splitlines():
    if l.startswith('## '):
        k,t,e=[x.strip() for x in l[3:].split('|')];cur={'kind':k,'title':t,'en':e,'s':[]};story.append(cur);continue
    if not l.strip():continue
    f=[x.strip() for x in l.split(' || ')]
    en,ar=f[0],f[1];note=f[2] if len(f)>2 else ''
    cur['s'].append([en,strip(ar),note,ar])

EXTRA={'locker':('locker','خزانة'),'allergies':('allergies','حساسية'),'wound':('wound','جرح'),'tray':('tray','صينية'),'x-ray':('X-ray','أشعة سينية')}
used=[]
for p in story:
    for r in p['s']:
        for m in re.findall(r'\+\+(.+?)\+\+',r[0]):
            k=m.lower();assert k in EXTRA,k
            if EXTRA[k] not in used:used.append(EXTRA[k])
KEY=[["stitch","غرزة خياطة / ألم مفاجئ / يخيط"],["moan","يئن / أنين / شكوى"],["groan","يئن / يتأوه / أنين"],["clutch","يمسك بشدة / قبضة"],["scope","منظار / نطاق / مجال"],["swallow","يبتلع / يتقبل شيئا صعبا"],["panicked","مذعور / في حالة ذعر"],["symptoms","أعراض / علامات (المرض)"],["urgency","إلحاح / حاجة ماسة وسريعة"],["forehead","الجبهة"],["experience","خبرة / تجربة / يمر بتجربة"],["gratitude","امتنان / شكر"],["prescription","روشتة / وصفة طبية"],["proudly","بفخر"],["state","حالة / ولاية / يصرح / يذكر"],["respond","يستجيب / يرد"],["director","مدير / مخرج"],["rise","يرتفع / ينهض / يزداد / يشرق"]]
MAIN=[["dedication","تفان / إخلاص"],["compassion","رحمة / شفقة / عطف"],["hesitation","تردد"],["grasp","يمسك بقوة / يفهم جيدا"],["sacrifice","تضحية / يضحي"],["worsen","يتفاقم / يسوء"],["examine","يفحص / يمعن النظر"],["analyze","يحلل"],["wipe","يمسح / مناديل"],["weep","يبكي / ينوح"],["confident","واثق / واثق بنفسه"],["toddler","طفل صغير (يبدأ في المشي)"],["miserable","بائس"],["treatment","علاج / معالجة"],["healing","شفاء / علاجي"],["viral","فيروسي / منتشر"],["staff","موظفون / طاقم عمل / فريق العمل"],["withdrawn","منعزل / منطوي"],["life-saving","منقذ للحياة"],["construction","بناء / إنشاء"],["value","قيمة / يقدر"],["soaked","مبلل"],["condition","حالة / وضع"],["collarbone","عظمة الترقوة"],["blood","دم"],["bleeding","نزيف"],["tears","دموع"],["remind","يذكّر"],["antiseptic","مطهر"],["sterile","معقم / عقيم / غير منتج"],["technician","فني / تقني"],["crash","تصادم / حادث / يصطدم"],["instructions","تعليمات"],["clinic","عيادة"],["choking","اختناق / سبب للاختناق"],["appointment","موعد"],["steady","ثابت / مستقر"],["flexible","مرن"],["emotionally","عاطفيا"],["cough","يسعل / سعلة"],["sore","متقرح / مؤلم / ملتهب"],["temperature","درجة حرارة"]]
IDI=[["rain cats and dogs","تمطر بغزارة"],["soaked to the skin","مبتل تماما"],["jump into action","يبدأ العمل بسرعة وحماس"],["pale as a ghost","شاحب جدا (غالبا لسبب خوف أو صدمة أو مرض)"],["weep with relief","يبكي من شدة الارتياح (دموع الفرح والراحة)"]]
COL=[["give instructions","يعطي تعليمات"],["give a prescription for","يكتب وصفة طبية لـ"],["have a sore throat","يعاني من التهاب في الحلق"],["have a cough","يعاني من سعال"],["bring hope and healing","يجلب الأمل والشفاء"],["make an appointment","يحجز موعدا / يحدد موعدا"],["make decisions","يتخذ قرارات"],["make a difference","يحدث فرقا"],["make sure","يتأكد / يتحقق"],["get much worse","يزداد سوءا"]]
EXP=[["a medical emergency","حالة طبية طارئة"],["emergency room \"ER\"","غرفة الطوارئ"],["have a severe viral cold","يصاب بنزلة برد فيروسية شديدة"],["burst in / break into","يقتحم / يندفع"],["come under pressure","يتعرض لضغط / يواجه ضغوطا"],["come to an end","يقترب من نهايته / ينتهي"],["come down with","يصاب بـ (مرض)"],["be proud of / take pride in","يفخر بـ"],["related to","مرتبط بـ / متعلق بـ / ذو صلة بـ"],["in fact","في الحقيقة / في الواقع"],["full of","ممتلئ بـ"],["fill with","يملأ بـ"],["run into","يصادف / يلتقي مصادفة"],["get over / heal / recover","يتعافى من المرض"]]
DER=[["experience","يمر بتجربة"],["experience","خبرة / تجربة"],["experienced","خبير / ذو خبرة"],["urge","يحث / يلح"],["urgency","إلحاح / حاجة ماسة وسريعة"],["urgent","عاجل"],["pride","يفخر"],["pride","فخر / اعتزاز"],["proud","فخور"],["direct","يوجه / يرشد"],["director","مدير / مخرج"],["directed","موجه"]]
SYN=[["moan","يئن"],["sigh","يتنهد"],["grumble","يتذمر"],["cry","يبكي"],["groan","يئن بصوت منخفض"],["whimper","ينشج"],["complain","يشتكي"],["grip","يمسك بإحكام"],["grasp","يمسك بقوة"],["seize","يقبض على"],["hold tightly","يمسك بإحكام"],["terrified","مرعوب"],["frantic","مرتبك بشدة"],["shocked","مصدوم"],["anxious","قلق"],["thankfulness","شكر وامتنان"],["appreciation","تقدير"],["increase","يزداد"],["ascend","يرتقي"],["grow","ينمو"],["deteriorate","يتدهور"],["decline","يتراجع"],["intensify","يشتد"],["dangerous","خطير"],["severe","شديد"],["critical","حرج"]]
ANT=[["cheer","يهتف"],["laugh","يضحك"],["exclaim","يصيح"],["praise","يمتدح"],["celebrate","يحتفل"],["release","يطلق"],["free","يحرر"],["drop","يُسقط"],["let go","يترك"],["calm","هادئ"],["relaxed","مسترخٍ"],["untroubled","غير مضطرب"],["thanklessness","نكران الجميل"],["ungratefulness","الجحود"],["fall","يسقط / ينخفض"],["decrease","يقل"],["improve","يتحسن"],["recover","يتعافى"],["strengthen","يقوى"],["unserious","غير جاد"],["safe","آمن"],["humorous","مرح"]]
NOT=[["moan","يئن / شكوى مستمرة (نتيجة ألم نفسي أو جسدي)"],["groan","يئن بصوت منخفض (نتيجة ألم عميق أو مجهود)"],["stitch","يخيط الجرح طبيا / غرزة"],["sew","يخيط القماش"],["clutch","يمسك بشدة (خوفا أو ألما)"],["grab","يمسك بسرعة"],["medication","دواء"],["treatment","علاج (دواء أو جراحة أو راحة)"],["prescription","روشتة / وصفة طبية"],["recipe","وصفة طعام"],["event","حدث هام (له ذكرى)"],["occasion","مناسبة (اجتماعية / احتفال)"],["require","يتطلب"],["enquire","يستفسر (ask about)"],["analyze","يحلل (فعل)"],["analysis","تحليل (اسم)"],["gratitude","امتنان / شكر (اسم)"],["grateful","ممتن / شاكر (صفة)"],["quiet","هادئ"],["quite","إلى حد ما / تماما"],["blood","دم (اسم)"],["bleed","ينزف (فعل)"],["organ","عضو (في الجسم)"],["member","عضو (فريق / مجلس / نادٍ)"],["remind","يذكّر (شخصا بشيء)"],["remember","يتذكر (شخص شيئا)"],["staff","طاقم عمل / موظفون"],["crew","طاقم سفينة أو طائرة أو سيارة إسعاف"],["operation","عملية (جراحية / حسابية / تشغيل)"],["process","عملية ذات خطوات محددة"],["respond","يستجيب / يرد (فعل)"],["response","استجابة / رد (اسم)"],["proud","فخور (صفة)"],["pride","فخر / كبرياء (اسم)"],["raise","يرفع / يربي / يجمع (يأخذ مفعولا)"],["rise","يرتفع / يشرق / يستيقظ (لا يأخذ مفعولا)"],["arise","ينشأ / يحدث (لا يأخذ مفعولا)"],["arouse","يثير / يوقظ (يأخذ مفعولا)"],["experience (n)","خبرة (لا تعد)"],["experience (n) ","تجربة في الحياة (تعد)"],["experience (v)","يختبر / يمر بـ / يشعر بـ"],["experiment","تجربة علمية (في المختبر)"],["staff ","طاقم عمل / موظفون"],["stiff","متصلب / قاس / صارم"],["stuff","أشياء / مواد / يحشو"]]
DEF=[["stitch","a piece of thread passed through fabric with a needle (غرزة خياطة)"],["forehead","the part of the face above the eyebrows and below the hairline (الجبهة)"],["groan","making a deep sound of pain or discomfort (يئن / يتأوه)"],["moan","to make a low sound expressing pain or discomfort (يئن / ينوح)"],["clutch","to hold something tightly, especially because you are afraid or in pain (يمسك بشدة)"],["swallow","to make food or drink go from your mouth down to your stomach (يبتلع)"],["scope","the range or extent of something (نطاق / مجال)"],["urgency","the need for quick action (إلحاح / حاجة ماسة وسريعة)"],["rise","to move upward / increase in amount or level (يرتفع / يزداد)"],["experience","practical knowledge gained from doing or seeing things (خبرة / تجربة حياتية)"],["gratitude","the feeling of being thankful (امتنان / شكر)"]]
vocab=[{"name":"Key Vocabulary","w":KEY},{"name":"Main Vocabulary","w":MAIN},{"name":"Idioms","w":IDI},{"name":"Collocations","w":COL},{"name":"Expressions & Prepositions","w":EXP},{"name":"Derivatives","w":DER},{"name":"Synonyms","w":SYN},{"name":"Antonyms","w":ANT},{"name":"Notice the Difference","w":NOT},{"name":"Definitions","w":DEF},{"name":"كلمات مضافة","w":[[e,a] for e,a in used],"extra":True}]
S=dict(SYN);A=dict(ANT)
sa=[["groan","يئن / يتأوه",["moan","sigh","grumble","cry"],["cheer","laugh","exclaim"]],
["moan","يئن / شكوى",["groan","whimper","complain"],["praise","celebrate","cheer"]],
["clutch","يمسك بشدة",["grip","grasp","seize","hold tightly"],["release","free","drop","let go"]],
["panicked","مذعور",["terrified","frantic","shocked","anxious"],["calm","relaxed","untroubled"]],
["gratitude","امتنان / شكر",["thankfulness","appreciation"],["thanklessness","ungratefulness"]],
["rise","يرتفع / يزداد",["increase","ascend","grow"],["fall","decline","decrease"]],
["worsen","يتفاقم / يسوء",["deteriorate","decline","intensify"],["improve","recover","strengthen"]],
["serious","جاد / خطير",["dangerous","severe","critical"],["unserious","safe","humorous"]]]
S['moan']='يئن';S['groan']='يئن بعمق';S['grasp']='يمسك بقوة';S['decline']='يتراجع';S['cheer']='يهتف'
def lk(x,side):
    d=S if side=='s' else A
    if x in d:return d[x]
    d2=A if side=='s' else S
    return d2[x]
sa=[[k,a,[[x,lk(x,'s')] for x in sy],[[x,lk(x,'a')] for x in an]] for k,a,sy,an in sa]
cl={'groan':0,'moan':0,'panicked':0,'gratitude':0,'serious':0,'clutch':1,'rise':1,'worsen':1}
rnd=random.Random(21);pairs=[]
words={k:[w for w,_ in sy]+[w for w,_ in an] for k,_,sy,an in sa}
for k,a,sy,an in sa:
    pool=[x for k2 in words if cl[k2]!=cl[k] for x in words[k2] if x not in('cry','complain','calm','relaxed','decline','fall','decrease','increase','grow','recover','improve','strengthen','safe','severe','critical','dangerous','shocked','anxious')]
    for t,lst in(('s',sy),('a',an)):
        for w,ar in lst: pairs.append([k,w,t,rnd.sample(pool,4)])
NA={}
for n,a in NOT:NA.setdefault(n.strip(),a)
NA2=dict(NOT)
EXAMPLES=[[("moan","Her {moan} is soft","أنينها خافت"),("groan","he {groans}, and his groan fills the room","هو يئن، وأنينه يملأ الغرفة")],
[("stitch","Dr. Maha prepares to {stitch} it","تستعد الدكتورة مها لخياطته"),("sew","Maha's mother {sews} dresses","أم مها تخيط الفساتين")],
[("clutch","She {clutches} it in fear","تمسكها بشدة من الخوف"),("grab","She {grabs} a tray","تلتقط صينية بسرعة")],
[("medication","The {medication} is a small pill","الدواء حبة صغيرة"),("treatment","the {treatment} also needs rest","العلاج يحتاج إلى الراحة أيضًا")],
[("prescription","It is a {prescription}","إنها وصفة طبية"),("recipe","not a {recipe} for soup","لا وصفة طعام لحساء")],
[("event","It was an {event} I will never forget","كانت حدثًا هامًّا لن أنساه أبدًا"),("occasion","Tonight was not a happy {occasion}","لم تكن الليلة مناسبة سعيدة")],
[("require","The wound {requires} quick stitches","الجرح يتطلب غرزًا سريعة"),("enquire","Noura examines him and {enquires} about his allergies","تفحصه نورا وتستفسر عن حساسيته")],
[("analyze","Yara {analyzes} his blood","تحلل يارا دمه"),("analysis","the {analysis} is ready fast","التحليل جاهز بسرعة")],
[("gratitude","His mother weeps with relief and {gratitude}","تبكي أمه من شدة الارتياح والامتنان"),("grateful","She is {grateful}","هي ممتنة")],
[("quiet","The ER is {quiet} now","غرفة الطوارئ هادئة الآن"),("quite","Noura is {quite} tired","نورا متعبة تمامًا")],
[("blood","His face is covered in {blood}","وجهه مغطى بالدم"),("bleed","He {bleeds} from a deep cut","ينزف من جرح عميق")],
[("organ","like an {organ} in one body","كأنه عضو في جسد واحد"),("member","Each {member} is like an organ","كل عضو في الفريق كأنه عضو")],
[("remind","Noura {reminds} her","تذكّرها نورا"),("remember","I {remember} my first night","أنا أتذكّر ليلتي الأولى")],
[("staff","checks the {staff} list","تراجع قائمة طاقم العمل"),("crew","the ambulance {crew} bursts in","يقتحم طاقم سيارة الإسعاف المكان")],
[("operation","Dr. Maha does an {operation}","تُجري الدكتورة مها عملية جراحية"),("process","she explains the {process} step by step","تشرح العملية خطوة بخطوة")],
[("respond","He is not {responding}","إنه لا يستجيب"),("response","The team's {response} is fast","استجابة الفريق سريعة")],
[("proud","she is {proud} of her team","هي فخورة بفريقها"),("pride","Yara swallows her {pride}","تبتلع يارا كبرياءها")],
[("raise","Noura {raises} Yara's chin","ترفع نورا ذقن يارا"),("rise","The wind {rises}","ترتفع الرياح"),("arise","Problems {arise} in every shift","تنشأ المشكلات في كل وردية"),("arouse","your courage {aroused} everyone's respect","أثارت شجاعتك احترام الجميع")],
[("experience (n)","Every night is a new {experience}","كل ليلة تجربة جديدة"),("experience (v)","You will {experience} many hard nights","ستمرّين بكثير من الليالي الصعبة"),("experiment","The scientist conducted an {experiment} in the lab","أجرى العالم تجربة علمية في المختبر")],
[("staff","checks the {staff} list","تراجع قائمة طاقم العمل"),("stiff","His neck is {stiff}","رقبته متصلبة"),("stuff","She puts her {stuff} in the locker","تضع أغراضها في الخزانة")]]
notice=[[[w,NA2.get(w,NA.get(w,'')),e,a] for w,e,a in g] for g in EXAMPLES]
fix={'experience (n)':'خبرة (لا تعد) / تجربة (تعد)','experience (v)':'يختبر / يمر بـ / يشعر بـ'}
for g in notice:
    for it in g:
        if it[0] in fix:it[1]=fix[it[0]];it[0]='experience'
        if it[0]=='experiment':it[1]='تجربة علمية (في المختبر)'
gaps=[["The wind ____, and it is raining heavily.","rises","raises","arouses"],["She ____ pride in her job.","takes","makes","gives"],["It is a ____, not a recipe for soup.","prescription","symptom","treatment"],["Noura ____ him and enquires about his allergies.","examines","swallows","sacrifices"],["Mr. Fouad ____ a severe viral cold.","has","does","gives"],["His ____ is high, and he coughs all night.","temperature","forehead","clinic"],["Dr. Maha ____ a prescription for the cough.","gives","brings","runs"],["Please ____ an appointment at the clinic.","make","do","state"],["Yara ____ his blood, and the analysis is ready.","analyzes","weeps","wipes"],["The wound ____ quick stitches.","requires","enquires","reminds"],["He ____ from a deep cut.","bleeds","blood","swallows"],["The ambulance ____ bursts in.","crew","staff","organ"],["Noura comes ____ pressure.","under","over","into"],["His condition may ____ and the pain may intensify.","worsen","rise","heal"],["The sun begins to ____.","rise","raise","arouse"],["Problems ____ in every shift.","arise","raise","aroused"],["She ____ her hand to answer.","raises","rises","arises"],["He is not ____!","responding","response","responds"],["The child ____ a coin.","swallowed","grasped","stitched"],["Noura ____ into action.","jumps","falls","rains"],["Her ____ and compassion are famous.","dedication","hesitation","treatment"],["She ____ every life.","values","clutches","wipes"],["Every night is a new ____.","experience","experiment","operation"],["The scientist did an ____ in the lab.","experiment","experience","occasion"],["The mother is ____ to the team.","grateful","gratitude","proudly"],["The ER is ____ now.","quiet","quite","stiff"],["I ____ my first night.","remember","remind","raise"],["Yara is ____ of herself.","proud","pride","urgent"],["The ____ is clear, and the case is urgent.","urgency","urge","director"],["She puts her ____ in the locker.","stuff","stiff","staff"]]
fam=[[["experience","يمر بتجربة","v",1],["experience","خبرة / تجربة","n",1],["experienced","ذو خبرة","adj",1],["inexperienced","قليل الخبرة","adj",0]],
[["urge","يحث","v",1],["urgency","إلحاح","n",1],["urgent","عاجل","adj",1],["urgently","بشكل عاجل","adv",0]],
[["pride","يفخر","v",1],["pride","فخر","n",1],["proud","فخور","adj",1],["proudly","بفخر","adv",1]],
[["direct","يوجه","v",1],["director","مدير / مخرج","n",1],["directed","موجه","adj",1],["direction","اتجاه / توجيه","n",0]],
[["grateful","ممتن","adj",1],["gratitude","امتنان","n",1],["gratefully","بامتنان","adv",0]],
[["confident","واثق","adj",1],["confidence","ثقة","n",0],["confidently","بثقة","adv",0]],
[["hesitate","يتردد","v",0],["hesitation","تردد","n",1]],
[["sacrifice","يضحي / تضحية","v/n",1],["sacrificial","تضحوي","adj",0]],
[["compassion","رحمة","n",1],["compassionate","رحيم","adj",0]],
[["dedication","تفان","n",1],["dedicate","يكرس","v",0],["dedicated","متفان","adj",0]],
[["analyze","يحلل","v",1],["analysis","تحليل","n",1],["analytical","تحليلي","adj",0]],
[["respond","يستجيب","v",1],["response","استجابة","n",1],["responsive","سريع الاستجابة","adj",0]]]
PQ=[{"q":"إيه الفكرة الأساسية اللي القصة بتدور حواليها؟","o":["الشجاعة بتتبني بالتجربة والفريق، والأيادي اللي بتهتم بتفرق","الخوف معناه إنك ضعيف ولازم تسيب الشغل","الليل أخطر وقت للشغل في المستشفى","المريض المهم هو اللي يتعالج الأول بس"],"a":0,"w":"يارا كانت خايفة ومترددة، لكن بالتدريب والتعاون مع الفريق اتغيرت وبقت واثقة."},
{"q":"إيه المشكلة اللي واجهتها يارا في أول الليلة؟","o":["كانت منطوية وخايفة من الدم وغير واثقة من نفسها","كانت متأخرة على الشغل","اتخانقت مع المديرة","نسيت أدواتها في البيت"],"a":0,"w":"يارا فني جديد وخجولة وبتخاف من الدم، فكانت بتتردد وإيديها بترتعش."},
{"q":"إيه اللي حصل في أخطر موقف في القصة؟","o":["طفل صغير ابتلع عملة معدنية واتخنق، والفريق بدأ ينقذه بسرعة","مريض هرب من الطوارئ","انقطعت الكهرباء","وصل مريض بنزلة برد بس"],"a":0,"w":"الأم دخلت مذعورة ومعاها ابنها اللي بلع عملة، والفريق استخدم المنظار المرن وطلّعها."},
{"q":"ليه الدكتورة سلمى قالت إن «التعاون أنقذه»؟","o":["لأن كل واحد في الفريق عمل دوره بهدوء وثقة وإيدين ثابتة","لأن دكتور واحد عمل كل حاجة لوحده","لأن الطفل خرج بنفسه","لأن الأم هي اللي أنقذته"],"a":0,"w":"نورا وجّهت الفريق ويارا ساعدت، فاشتغلوا كلهم كيد واحدة."},
{"q":"إيه الدرس اللي اتعلمته يارا في الآخر؟","o":["الأيادي اللي بتهتم بتفرق، والرحمة والتفاني بيجيبوا الأمل والشفاء","إن الخوف لازم يتخبّى","إن المهنة صعبة ولازم تتركها","إن الليل مالوش لازمة"],"a":0,"w":"يارا فهمت إن الخوف طبيعي، وإن العطاء والتعاون هما اللي بيعملوا فرق."}]
ABOUT="في ليلة تمطر فيها السماء بغزارة، تعمل الممرضة نورا في غرفة الطوارئ، وتستقبل فنية جديدة خجولة تخاف من الدم. وبين حادث تصادم ومصابين ينزفون، تسعى الفنية الجديدة لإخفاء ارتباكها. ثم تنفتح الأبواب فجأة بأمّ مذعورة تحمل طفلها الصغير الذي لا يستجيب. فهل ستتغلب يارا على خوفها؟ وهل ينجح الفريق في إنقاذ الطفل؟"
D={"story":story,"vocab":vocab,"pairs":pairs,"notes":[],"sa":sa,"notice":notice,"gaps":gaps,"fam":fam,"audio":{}}
dump=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
open(R+'u1p2.js','w',encoding='utf-8').write('const D5='+dump(D)+';\nconst PQ5='+dump(PQ)+';\nconst ABOUT5='+dump(ABOUT)+';\n')
print('sentences',sum(len(p['s']) for p in story),'pairs',len(pairs),'extras',len(used),'notice',len(notice),'gaps',len(gaps))
