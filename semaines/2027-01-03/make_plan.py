import json
D=""
FOOT={"fr":"🚚 Livraison gratuite dès 3 livres · Paiement à la livraison","en":"🚚 Free delivery from 3 books · Cash on delivery","ar":"🚚 توصيل مجاني ابتداءً من 3 كتب · الدفع عند الاستلام"}
CTA={"fr":"👉 Commandez dès maintenant via DM, WhatsApp ou sur www.iread.ma ✅","en":"👉 Order now via DM, WhatsApp or on www.iread.ma ✅","ar":"👉 اطلبه الآن عبر الرسائل الخاصة أو واتساب أو من موقعنا www.iread.ma ✅","arp":"👉 اطلبها الآن عبر الرسائل الخاصة أو واتساب أو من موقعنا www.iread.ma ✅"}
def cap(lang,body,tags,cta=None):
    return body.strip()+"\n\n"+FOOT[lang]+"\n\n"+tags+"\n\n"+CTA[cta or lang]
P=[]
def T(day,hm): return f"{day}T{hm}:00+00:00"
def book(day,hm,slug,title,lang,cover,pages,body,tags):
    sl=[{"fn":"post_photo","args":{"photo_path":cover}}]+[{"fn":"post_page","args":{"page_path":p,"box":b} if b else {"page_path":p}} for p,b in pages]
    P.append({"id":f"post-{D}{day}-{slug}","kind":"carousel","publish_at":T(day,hm),"title":title,"caption":cap(lang,body,tags),"slides":sl})
def pack(day,hm,slug,title,lang,photo,body,tags):
    P.append({"id":f"post-{D}{day}-pack-{slug}","kind":"post","publish_at":T(day,hm),"title":"Pack · "+title,"caption":cap(lang,body,tags,"arp" if lang=="ar" else None),"slides":[{"fn":"post_photo","args":{"photo_path":photo}}]})
K={"fr":("Lecture du jour","Disponible sur iread.ma"),"en":("Today's read","Available on iread.ma"),"ar":("قراءة اليوم","متوفر على iread.ma")}
KE={"fr":("Lecture du soir","Disponible sur iread.ma"),"en":("Tonight's read","Available on iread.ma"),"ar":("قراءة المساء","متوفر على iread.ma")}
def sphoto(day,hm,n,title,photo,lang,ev=False):
    k,c=(KE if ev else K)[lang]
    P.append({"id":f"story-{D}{day}-{n}","kind":"story","publish_at":T(day,hm),"title":title,"slides":[{"fn":"story_photo","args":{"photo_path":photo,"title":title,"kicker":k,"cta":c,"lang":lang}}]})
def sext(day,n,title,author,cover,page,box,lang):
    k={"fr":("Extrait","Commande en DM"),"en":("Excerpt","Order via DM"),"ar":("مقتطف","اطلبه عبر الرسائل")}[lang]
    a={"cover_path":cover,"page_path":page,"title":title,"author":author,"kicker":k[0],"cta":k[1],"lang":lang}
    if box: a["box"]=box
    P.append({"id":f"story-{D}{day}-{n}","kind":"story","publish_at":T(day,"14:00"),"title":{"fr":"Extrait · ","en":"Extrait · ","ar":"مقتطف · "}[lang]+title,"slides":[{"fn":"story_extract_full","args":a}]})
def spack(day,hm,n,title,sub,slugs,lang,dark=True,layout=None):
    a={"cover_paths":[C(s) for s in slugs],"title":title,"sub":sub,"lang":lang,"dark":dark,"kicker":{"fr":"Pack","en":"Pack","ar":"باقة"}[lang],"cta":{"fr":"Commande en DM ou sur iread.ma","en":"Order via DM or on iread.ma","ar":"اطلب عبر الرسائل أو على iread.ma"}[lang]}
    if layout: a["layout"]=layout
    P.append({"id":f"story-{D}{day}-{n}","kind":"story","publish_at":T(day,hm),"title":"Pack · "+title,"slides":[{"fn":"story_pack","args":a}]})
def svis(day,n,title,src,kick,cta):
    P.append({"id":f"story-{D}{day}-{n}","kind":"story","publish_at":T(day,"18:30"),"title":title,"slides":[{"fn":"story_visual","args":{"src_path":"visuels-verifies/"+src,"kicker":kick,"cta":cta}}]})
def sduel(day,n,a,b,q,sub,lang):
    cta={"fr":"Réponds en message","en":"Reply in DM","ar":"أجب في رسالة"}[lang]
    kk={"fr":"A ou B ?","en":"A or B?","ar":"أ أم ب؟"}[lang]
    P.append({"id":f"story-{D}{day}-{n}","kind":"story","publish_at":T(day,"15:45"),"title":q,"slides":[{"fn":"story_duel","args":{"cover_a":a,"cover_b":b,"question":q,"sub":sub,"cta":cta,"kicker":"A ou B ?" if lang=="fr" else ("A or B?" if lang=="en" else "أيّهما تختار؟"),"lang":lang}}]})
def scoeur(day,n,cover,title,author,tag,lang):
    k={"fr":("Coup de cœur","Commande en DM"),"en":("Staff pick","Order via DM"),"ar":("اختيارنا","اطلبه عبر الرسائل")}[lang]
    P.append({"id":f"story-{D}{day}-{n}","kind":"story","publish_at":T(day,"15:45"),"title":("Coup de cœur · " if lang!="ar" else "اختيارنا · ")+title,"slides":[{"fn":"story_cover_full","args":{"cover_path":cover,"title":title,"author":author,"tagline":tag,"kicker":k[0],"cta":k[1],"lang":lang}}]})
C=lambda s:f"couvertures/{s}.jpg"

ph=lambda t,f:f"photos/{t}/{f}"


S,M,Tu,W,Th,F,Sa=[f"2027-01-0{i}" for i in range(3,10)]
SW="Swipe to read the page 👉"
# ---------------- Dimanche 03 (packs 11:15 et 13:15 déjà en place) ----------------
sphoto(S,"10:00",1,"بيتشيني",ph("بيتشيني","bitshini-maryam-al-haisi-ar-aesthetic-2.jpg"),"ar")
book(S,"12:00","jane-eyre","Jane Eyre","en",ph("Jane Eyre","jane-eyre-aesthetic-3.jpg"),
 [(ph("Jane Eyre","jane-eyre-page-2.jpg"),[0.07,0.13,1,0.631])],
 """🕯️ Jane Eyre – Charlotte Brontë

An orphan nobody wanted, a gloomy manor on the moors, a master with a secret… and a heroine who refuses to be anyone's lesser. One of the greatest love stories ever written, and one of the bravest voices in literature.

"There was no possibility of taking a walk that day." The perfect first line for a winter evening: swipe to read chapter 1 👉""",
 "#iRead #ireadma #JaneEyre #CharlotteBronte #ClassicBooks #WinterReads #BooksMorocco #Bookstagram")
sext(S,2,"الداء والدواء","ابن قيم الجوزية",C("al-daa-wal-dawaa"),ph("الداء والدواء","al-daa-wal-dawaa-page-1.jpg"),[0,0.06,1,0.88],"ar")
sduel(S,3,C("soufi-mon-amour"),C("la-batarde-d-istanbul"),"Soufi, mon amour ou La Bâtarde d'Istanbul ?","Deux romans d'Elif Shafak. Lequel ouvrez-vous ce soir ?","fr")
book(S,"16:30","li-yatmainna-qalbi","ليطمئن قلبي","ar",ph("ليطمئن قلبي","li-yatmainna-qalbi-aesthetic-1.jpg"),
 [(ph("ليطمئن قلبي","li-yatmainna-qalbi-page-1.jpg"),[0.03,0.19,1,0.725])],
 """🌅 ليطمئن قلبي – أدهم شرقاوي

رواية عن الحب والفراق، وعن أسئلة الإيمان والشك التي نخجل أحيانًا من طرحها. حوارات صادقة بين أصدقاء، وقلب يبحث عن طمأنينته.

« بودّي لو رأيتني الآن بعد فراقك، لن تعرفيني » اسحب لقراءة الصفحة 👈""",
 "#iRead #ireadma #ليطمئن_قلبي #أدهم_شرقاوي #روايات_عربية #كتب_عربية #كتب_المغرب #اقتباسات")
sphoto(S,"18:30",4,"Babel",ph("Babel","babel-aesthetic-3.jpg"),"en",ev=True)
# ---------------- Lundi 04 ----------------
sphoto(M,"10:00",1,"الخادمة",ph("الخادمة","al-khadima-aesthetic-1.jpg"),"ar")
spack(M,"11:15","pk1","Mieux vivre, mieux travailler","Relations, matinées, concentration : 3 livres pour bien commencer janvier",["attached","the-5am-club","deep-work-fr"],"fr")
book(M,"12:00","la-peste","La Peste","fr",ph("La Peste","lapeste-aesthetic-5.jpg"),
 [(ph("La Peste","la-peste-page-2.jpg"),[0.2,0.318,0.812,0.659])],
 """🐈‍⬛ La Peste – Albert Camus

Oran, les années 1940. Des rats meurent dans les rues, puis la ville se referme sur ses habitants. Un médecin, un prêtre, un journaliste : que fait-on, et qui devient-on, quand tout bascule ?

Le grand roman de la solidarité face à l'absurde. Faites glisser pour lire la page des carnets de Tarrou 👉

📚 Aussi dans notre pack Albert Camus, à prix réduit""",
 "#iRead #ireadma #LaPeste #AlbertCamus #Classique #LitteratureFrancaise #LivreMaroc #Bookstagram")
spack(M,"13:15","pk2","مجموعة سارة علي","أربعة كتب عن المرأة والقوة",["hayat-laysat-rajulan","taht-musamma-al-rujula","lan-yaksirani-rajul","min-rahmi-wuliditu-rajulan"],"ar",dark=False)
sext(M,2,"Meditations","Marcus Aurelius",C("meditations-marcus-aurelius"),ph("Meditations","meditations-page-2.jpg"),[0,0.158,0.955,0.985],"en")
scoeur(M,3,C("les-echelles-du-levant"),"Les Échelles du Levant","Amin Maalouf","Un homme, un grand amour, et l'Histoire qui les sépare.","fr")
book(M,"16:30","shoe-dog","Shoe Dog","en",ph("Shoe Dog","shoe-dog-aesthetic-5.jpg"),
 [(ph("Shoe Dog","shoe-dog-page-1-redresse.jpg"),[0.045,0.518,0.96,0.925])],
 """👟 Shoe Dog – Phil Knight

1962. A young man borrows a little money from his father to import running shoes from Japan. Everyone thinks he's crazy. The memoir of the creator of Nike: debts, doubts, betrayals and stubborn belief.

"Let everyone else call your idea crazy… just keep going." The page to read before you start your project this year: swipe 👉

📚 Also in our Power Moves pack (discounted pack price)""",
 "#iRead #ireadma #ShoeDog #PhilKnight #Entrepreneurship #BusinessBooks #BooksMorocco #Bookstagram")
svis(M,4,"The Let Them Theory","let-them-theory-1.jpg","Best-seller","Order via DM or on iread.ma")
book(M,"21:25","spectacular","Spectacular","en",ph("Spectacular","spectacular-aesthetic-1.jpg"),
 [(ph("Spectacular","spectacular-page-2.jpg"),[0.02,0.15,1,0.9])],
 """❄️ Spectacular – Stephanie Garber

A Caraval holiday novella: snow over Valenda, a Great Holiday ball, and Tella searching for the perfect gift for Legend. Magic, glitter and stolen kisses, with beautiful illustrations by Rosie Fowinkle.

For everyone who isn't ready to let the holidays go ✨ Swipe to read the page 👉""",
 "#iRead #ireadma #Spectacular #StephanieGarber #Caraval #Romantasy #BooksMorocco #Bookstagram")

# ---------------- Mardi 05 ----------------
sphoto(Tu,"10:00",1,"عقدك النفسية سجنك الأبدي",ph("عقدك النفسية سجنك الأبدي","uqadak-al-nafsiya-aesthetic-1.jpg"),"ar")
spack(Tu,"11:15","pk1","Self-Love","Three books to be kinder to yourself this year",["the-let-them-theory","101-essays","healing-is-the-new-high"],"en",dark=False,layout="cascade")
book(Tu,"12:00","the-fault-in-our-stars","The Fault in Our Stars","en",ph("The Fault in Our Stars","the-fault-in-our-stars-aesthetic-1.jpg"),
 [(ph("The Fault in Our Stars","the-fault-in-our-stars-page-2.jpg"),[0,0.291,1,0.8])],
 """💙 The Fault in Our Stars – John Green

Hazel and Augustus meet in a support group. They share a favourite book, a sharp sense of humour and very little time. Funny, tender, devastating: the love story that made a whole generation cry.

"I'm in love with you, and I'm not in the business of denying myself the simple pleasure of saying true things." Swipe to read the page 👉""",
 "#iRead #ireadma #TheFaultInOurStars #JohnGreen #YABooks #LoveStory #BooksMorocco #Bookstagram")
spack(Tu,"13:15","pk2","عقل وقلب","لعقل أقوى وقلب أهدأ",["quwwat-aqlak-al-batin","al-adat-al-sabaa-lil-nas","rasail-min-al-quran"],"ar",layout="vedette")
sext(Tu,2,"The Summer I Turned Pretty","Jenny Han",C("the-summer-i-turned-pretty"),ph("The Summer I Turned Pretty","the-summer-i-turned-pretty-page-2.jpg"),[0,0.375,1,0.625],"en")
sduel(Tu,3,C("heureux-les-feles"),C("et-ils-vecurent-heureux"),"Heureux les fêlés ou Et ils vécurent heureux ?","Deux romans lumineux de Raphaëlle Giordano. Votre choix ?","fr")
pack(Tu,"16:30","hassan-aourid-ar","حسن أوريد","ar",ph("PACK حسن أوريد","hassan-aourid-ar-kie-pack-hf-1.jpg"),
 """🇲🇦 باقة · حسن أوريد

رواء مكة · ربيع قرطبة · الشعبوية أو الخطر الداهم

سيرة روائية عن رحلة إلى مكة غيّرت صاحبها، ورواية تعيدنا إلى قرطبة في أوج الأندلس، وكتاب فكري عن الشعبوية في عالم اليوم. ثلاثة وجوه لكاتب مغربي واحد.

📚 الكتب 3 معًا بثمن مخفض في الباقة""",
 "#iRead #ireadma #حسن_أوريد #رواء_مكة #ربيع_قرطبة #أدب_مغربي #كتب_عربية #كتب_المغرب")
sphoto(Tu,"18:30",4,"Regretting You",ph("Regretting You","regretting-you-aesthetic-2.jpg"),"en",ev=True)
book(Tu,"21:25","rich-dad-poor-dad","Rich Dad Poor Dad","en",ph("Rich Dad Poor Dad","rich-dad-aesthetic-4.jpg"),
 [(ph("Rich Dad Poor Dad","rich-dad-page-1.jpg"),[0.05,0.35,0.93,0.63])],
 """💰 Rich Dad Poor Dad – Robert T. Kiyosaki

Two fathers, two ways of thinking about money. One works for it, the other makes it work for him. The personal finance classic that explains assets, liabilities and why school never taught you any of this.

"What I know makes me money. What I don't know loses me money." Swipe to read the page 👉

📚 Also in our Money Mindset pack (discounted pack price)""",
 "#iRead #ireadma #RichDadPoorDad #RobertKiyosaki #PersonalFinance #MoneyMindset #BooksMorocco #Bookstagram")

# ---------------- Mercredi 06 ----------------
sphoto(W,"10:00",1,"أرني أنظر إليك",ph("أرني أنظر إليك","arini-anzur-ilayk-aesthetic-2.jpg"),"ar")
spack(W,"11:15","pk1","Reprendre sa vie en main","Les 3 best-sellers pour changer d'habitudes en 2027",["la-theorie-let-them","un-rien-peut-tout-changer","miracle-morning"],"fr",layout="cascade")
book(W,"12:00","east-of-eden","East of Eden","en",ph("East of Eden","east-of-eden-aesthetic-1.jpg"),
 [(ph("East of Eden","east-of-eden-page-2.jpg"),[0,0.255,1,0.908])],
 """🌳 East of Eden – John Steinbeck

Two families in California's Salinas Valley, two generations of brothers, and one very old question: are we free to choose who we become? The novel Steinbeck considered his masterpiece.

"Sometimes a kind of glory lights up the mind of a man." Swipe to read one of its most beautiful pages 👉""",
 "#iRead #ireadma #EastOfEden #JohnSteinbeck #ClassicBooks #AmericanLiterature #BooksMorocco #Bookstagram")
spack(W,"13:15","pk2","إثارة نفسية","3 روايات لن تنام قبل نهايتها",["al-khadima","al-marida-al-samita","mutalazimat-frigoli"],"ar",layout="vedette")
sext(W,2,"عدّاء الطائرة الورقية","خالد حسيني",C("adda-al-taira-al-waraqiya"),ph("عدّاء الطائرة الورقية","adda-al-taira-al-waraqiya-page-1.jpg"),[0.1,0.182,1,0.535],"ar")
scoeur(W,3,C("le-pouvoir-des-habitudes"),"Le Pouvoir des habitudes","Charles Duhigg","Changer un rien pour tout changer : le bon livre pour vos résolutions.","fr")
pack(W,"16:30","elif-shafak-en","Elif Shafak","en",ph("PACK Elif Shafak","elif-shafak-en-kie-pack-hf-1.jpg"),
 """🌹 PACK · Elif Shafak

10 Minutes 38 Seconds in This Strange World · The Forty Rules of Love

Istanbul through the last memories of Leila and the five friends who refuse to forget her. Then Ella, a housewife whose life changes when she reads about Rumi and Shams of Tabriz. Two unforgettable novels about love, friendship and freedom.

📚 Both books together at a discounted pack price""",
 "#iRead #ireadma #ElifShafak #TheFortyRulesOfLove #10Minutes38Seconds #Istanbul #BooksMorocco #Bookstagram")
sphoto(W,"18:30",4,"The Housemaid Is Watching",ph("The Housemaid Is Watching","the-housemaid-is-watching-aesthetic-1.jpg"),"en",ev=True)
book(W,"21:25","november-9","November 9","en",ph("November 9","november-9-aesthetic-9.jpg"),
 [(ph("November 9","november-9-page-3.jpg"),[0.04,0.35,1,0.627])],
 """📅 November 9 – Colleen Hoover

Fallon meets Ben, an aspiring novelist, the day before she moves across the country. They agree to meet every year on the same date, and no contact in between. Until Fallon starts to doubt whether Ben has been telling her the truth.

One day a year, one story you'll read in a night 💙 Swipe to read the page 👉

📚 Also in our Colleen Hoover pack (discounted pack price)""",
 "#iRead #ireadma #November9 #ColleenHoover #BookTok #RomanceBooks #BooksMorocco #Bookstagram")

# ---------------- Jeudi 07 ----------------
sphoto(Th,"10:00",1,"فتاة الياقة الزرقاء",ph("فتاة الياقة الزرقاء","fatat-al-yaqa-al-zarqa-aesthetic-1.jpg"),"ar")
spack(Th,"11:15","pk1","Hormozi $100M","Offers, leads, money models: the complete trilogy",["100m-leads","100m-offers","100m-money-models"],"en",dark=False)
book(Th,"12:00","fi-qalbi-untha-ibriyya-ar","في قلبي أنثى عبرية","ar",ph("في قلبي أنثى عبرية","fi-qalbi-untha-ibriyya-ar-aesthetic-2.jpg"),
 [(ph("في قلبي أنثى عبرية","fi-qalbi-untha-ibriyya-ar-page-1.jpg"),[0.09,0.361,0.916,0.826])],
 """🤎 في قلبي أنثى عبرية – د. خولة حمدي

بين جنوب لبنان وتونس، تتقاطع حياة ندى، الفتاة اليهودية، وريما، اليتيمة المسلمة التي تربّت في بيت يهودي. رواية مستوحاة من قصة حقيقية عن الإيمان والحب والاختيار.

« هل تقبلين بالزواج من رجل مسلم؟ » اسحب لقراءة الصفحة 👈""",
 "#iRead #ireadma #في_قلبي_أنثى_عبرية #خولة_حمدي #روايات_عربية #كتب_عربية #كتب_المغرب #رواية")
spack(Th,"13:15","pk2","عمرو عبد الحميد","سلسلة أرض زيكولا كاملة",["ard-zikola","amarita","wadi-al-dhiab"],"ar")
sext(Th,2,"Without Merit","Colleen Hoover",C("without-merit"),ph("Without Merit","without-merit-page-2-redresse.jpg"),[0.035,0.255,0.842,0.783],"en")
sduel(Th,3,C("al-adat-al-sabaa-lil-nas"),C("quwwat-aqlak-al-batin"),"العادات السبع أم قوة عقلك الباطن؟","كتابان لبداية سنة جديدة، بأيهما تبدأ؟","ar")
book(Th,"16:30","norwegian-wood","Norwegian Wood","en",ph("Norwegian Wood","norwegian-wood-aesthetic-3.jpg"),
 [(ph("Norwegian Wood","norwegian-wood-page-1.jpg"),[0.07,0.623,0.955,0.821])],
 """🎵 Norwegian Wood – Haruki Murakami

A Beatles song on a plane, and Toru is twenty again: Tokyo in the late 1960s, fragile Naoko, lively Midori, and the losses that shape a life. Murakami's most intimate novel, melancholic and impossible to forget.

"Life is a box of cookies." Swipe to read Midori's theory 👉""",
 "#iRead #ireadma #NorwegianWood #HarukiMurakami #JapaneseLiterature #ModernClassics #BooksMorocco #Bookstagram")
svis(Th,4,"Books that made me fall in love with life again","LA-1.jpg","Our selection","Order via DM or on iread.ma")
pack(Th,"21:25","racines-marocaines","Racines marocaines","fr",ph("PACK Racines marocaines","racines-marocaines-kie-pack-1.jpg"),
 """🇲🇦 PACK · Racines marocaines

Le Passé simple · La Nuit sacrée · Le Dernier Ami · La Prisonnière

Driss Chraïbi et sa révolte, Tahar Ben Jelloun deux fois, dont son prix Goncourt, et le récit bouleversant de Malika Oufkir. Quatre voix pour lire le Maroc autrement.

Un beau programme pour les soirées de janvier, avec un verre de thé à la menthe 🌿

📚 Les 4 livres réunis, à prix réduit""",
 "#iRead #ireadma #LitteratureMarocaine #TaharBenJelloun #DrissChraibi #LaPrisonniere #LivreMaroc #Bookstagram")

# ---------------- Vendredi 08 ----------------
sphoto(F,"10:00",1,"أكتب حتى لا أصاب بالجنون",ph("أكتب حتى لا أصاب بالجنون - الجزء الثاني","aktub-hatta-la-2-aesthetic-2.jpg"),"ar")
spack(F,"11:15","pk1","Mode Discipline ON","Habits, consistency and a mind of steel",["atomic-habits","the-compound-effect","can-t-hurt-me"],"en",layout="cascade")
book(F,"12:00","the-count-of-monte-cristo","The Count of Monte Cristo","en",ph("The Count of Monte Cristo","the-count-of-monte-cristo-aesthetic-1.jpg"),
 [(ph("The Count of Monte Cristo","the-count-of-monte-cristo-page-1-redresse.jpg"),[0.025,0.285,0.96,0.535])],
 """⚓ The Count of Monte Cristo – Alexandre Dumas

Edmond Dantès is nineteen, in love and about to become captain. Then, at his own betrothal feast, he is arrested for a crime he didn't commit and locked up in the Château d'If. There he meets an old abbé, learns of a treasure… and plans the most patient revenge in literature.

"Because I have insinuated a feeling into your heart that was not previously there: the desire for revenge." Swipe to read the page 👉""",
 "#iRead #ireadma #TheCountOfMonteCristo #AlexandreDumas #ClassicBooks #RevengeStory #BooksMorocco #Bookstagram")
spack(F,"13:15","pk2","كلاسيكيات عالمية","أورويل، مكيافيلي ودوستويفسكي",["mazraat-al-hayawan","al-amir-machiavelli","al-layali-al-bayda"],"ar",dark=False,layout="vedette")
sext(F,2,"ليطمئن قلبي","أدهم شرقاوي",C("li-yatmainna-qalbi"),ph("ليطمئن قلبي","li-yatmainna-qalbi-page-2.jpg"),[0.1,0.09,0.96,0.588],"ar")
scoeur(F,3,C("la-mort-heureuse"),"La Mort heureuse","Albert Camus","Le tout premier roman de Camus, avant L'Étranger.","fr")
book(F,"16:30","well-always-have-summer","We'll Always Have Summer","en",ph("We'll Always Have Summer","well-always-have-summer-aesthetic-1.jpg"),
 [(ph("We'll Always Have Summer","well-always-have-summer-page-1.jpg"),[0.03,0.075,0.93,0.684])],
 """🐚 We'll Always Have Summer – Jenny Han

Two brothers, one girl, and the summer she finally has to choose. The last book of The Summer I Turned Pretty trilogy: are you Team Conrad or Team Jeremiah?

A little sunshine in the middle of January ☀️ Swipe to read the page 👉""",
 "#iRead #ireadma #WellAlwaysHaveSummer #JennyHan #TheSummerITurnedPretty #TeamConrad #BooksMorocco #Bookstagram")
sphoto(F,"18:30",4,"Twisted Lies",ph("Twisted Lies","twisted-lies-aesthetic-1.jpg"),"en",ev=True)
book(F,"21:25","one-dark-window","One Dark Window","en",ph("One Dark Window","one-dark-window-aesthetic-1.jpg"),
 [(ph("One Dark Window","one-dark-window-page-3.jpg"),[0,0.375,1,0.69])],
 """🌫️ One Dark Window – Rachel Gillig

Elspeth Spindle needs more than luck to survive in Blunder: she needs the Nightmare, an ancient spirit trapped in her head. Magical cards, a cursed mist, a highwayman with secrets… gothic fantasy at its most addictive.

"As if nothing else mattered but to hold one another." Swipe to read the page 👉""",
 "#iRead #ireadma #OneDarkWindow #RachelGillig #GothicFantasy #Romantasy #BooksMorocco #Bookstagram")

# ---------------- Samedi 09 ----------------
sphoto(Sa,"10:00",1,"السلام عليك يا صاحبي",ph("السلام عليك يا صاحبي","al-salam-alayka-ya-sahibi-aesthetic-2.jpg"),"ar")
spack(Sa,"11:15","pk1","أحمد آل حمدان","ثلاث روايات لا تُترك من اليد",["ababil","al-sijjil","arsas-1"],"ar",dark=False,layout="vedette")
book(Sa,"12:00","wuthering-heights","Wuthering Heights","en",ph("Wuthering Heights","wuthering-heights-aesthetic-1.jpg"),
 [(ph("Wuthering Heights","wuthering-heights-page-2.jpg"),[0.07,0.092,0.965,0.578])],
 """🌬️ Wuthering Heights – Emily Brontë

Catherine and Heathcliff, two wild souls on the Yorkshire moors, and a love so strong it destroys everything around it. The only novel Emily Brontë ever wrote, and it was enough.

"Nelly, I am Heathcliff!" Swipe to read the most famous declaration in English literature 👉""",
 "#iRead #ireadma #WutheringHeights #EmilyBronte #ClassicBooks #GothicRomance #BooksMorocco #Bookstagram")
spack(Sa,"13:15","pk2","المال","أهم 3 كتب لفهم المال",["al-ab-al-ghani","saykolojiyat-al-mal","aghna-rajul-fi-babil"],"ar",layout="cascade")
sext(Sa,2,"Can't Hurt Me","David Goggins",C("can-t-hurt-me"),ph("Can't Hurt Me","cant-hurt-me-page-1.jpg"),[0,0.388,1,0.728],"en")
sduel(Sa,3,C("un-rien-peut-tout-changer"),C("miracle-morning"),"Un rien peut tout changer ! ou Miracle Morning ?","Deux méthodes pour tenir ses résolutions. La vôtre ?","fr")
pack(Sa,"16:30","zikola-ar","أرض زيكولا 2 و 3","ar",ph("PACK أرض زيكولا 2 و 3","zikola-ar-kie-pack-2.jpg"),
 """🐺 باقة · أرض زيكولا 2 و 3

أماريتا · وادي الذئاب المنسية

عد إلى الأرض التي يتعامل أهلها بوحدات الذكاء بدل المال. جزآن من أشهر سلسلة لعمرو عبد الحميد، مغامرة وتشويق حتى آخر صفحة.

📚 الجزآن معًا بثمن مخفض في الباقة""",
 "#iRead #ireadma #أرض_زيكولا #أماريتا #وادي_الذئاب_المنسية #عمرو_عبد_الحميد #روايات_عربية #كتب_المغرب")
svis(Sa,4,"سلسلة رسائل · أدهم شرقاوي","LD-1.jpg","اختيارنا","اطلبها عبر الرسائل أو على iread.ma")

spack(Sa,"21:25","pk3","La Femme de ménage","La trilogie de Freida McFadden : 3 tomes, 3 nuits blanches",["la-femme-de-menage","les-secrets-de-la-femme-de-menage","la-femme-de-menage-voit-tout"],"fr",dark=False,layout="vedette")

P.sort(key=lambda x:x["publish_at"])
json.dump(P,open("plan.json","w"),ensure_ascii=False,indent=1)
print(len(P))
