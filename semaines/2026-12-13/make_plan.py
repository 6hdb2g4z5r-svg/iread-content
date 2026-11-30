import json
D="2026-12-"
FOOT={"fr":"🚚 Livraison gratuite dès 3 livres · Paiement à la livraison","en":"🚚 Free delivery from 3 books · Cash on delivery","ar":"🚚 توصيل مجاني ابتداءً من 3 كتب · الدفع عند الاستلام"}
CTA={"fr":"👉 Commandez dès maintenant via DM, WhatsApp ou sur www.iread.ma ✅","en":"👉 Order now via DM, WhatsApp or on www.iread.ma ✅","ar":"👉 اطلبه الآن عبر الرسائل الخاصة أو واتساب أو من موقعنا www.iread.ma ✅","arp":"👉 اطلبها الآن عبر الرسائل الخاصة أو واتساب أو من موقعنا www.iread.ma ✅"}
def cap(lang,body,tags,cta=None):
    return body.strip()+"\n\n"+FOOT[lang]+"\n\n"+tags+"\n\n"+CTA[cta or lang]
P=[]
def T(day,hm): return f"{D}{day}T{hm}:00+00:00"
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
def sduel(day,n,a,b,q,sub,lang):
    cta={"fr":"Réponds en message","en":"Reply in DM","ar":"أجب في رسالة"}[lang]
    kk={"fr":"A ou B ?","en":"A or B?","ar":"أ أم ب؟"}[lang]
    P.append({"id":f"story-{D}{day}-{n}","kind":"story","publish_at":T(day,"15:45"),"title":q,"slides":[{"fn":"story_duel","args":{"cover_a":a,"cover_b":b,"question":q,"sub":sub,"cta":cta,"kicker":"A ou B ?" if lang=="fr" else ("A or B?" if lang=="en" else "أيّهما تختار؟"),"lang":lang}}]})
def scoeur(day,n,cover,title,author,tag,lang):
    k={"fr":("Coup de cœur","Commande en DM"),"en":("Staff pick","Order via DM"),"ar":("اختيارنا","اطلبه عبر الرسائل")}[lang]
    P.append({"id":f"story-{D}{day}-{n}","kind":"story","publish_at":T(day,"15:45"),"title":("Coup de cœur · " if lang!="ar" else "اختيارنا · ")+title,"slides":[{"fn":"story_cover_full","args":{"cover_path":cover,"title":title,"author":author,"tagline":tag,"kicker":k[0],"cta":k[1],"lang":lang}}]})
C=lambda s:f"couvertures/{s}.jpg"

# ---------------- Dimanche 13 ----------------
sphoto("13","10:00",1,"جومانا","photos/جومانا/jumana-aesthetic-2.jpg","ar")
book("13","12:00","limadha-nanam","لماذا ننام","ar","photos/لماذا ننام/limadha-nanam-aesthetic-1.jpg",
 [("photos/لماذا ننام/limadha-nanam-page-1.jpg",None),("photos/لماذا ننام/limadha-nanam-page-2.jpg",None)],
 """🌙 لماذا ننام – ماثيو ووكر

هل تظن أنك استوفيت حاجتك من النوم هذا الأسبوع؟ عالم الأعصاب ماثيو ووكر يكشف كيف يصلح النوم ذاكرتنا ومشاعرنا ومناعتنا… ولماذا قد تكون ليلة جيدة أهم قرار تتخذه اليوم.

من أكثر الكتب مبيعًا في العالم، بترجمة الحارث النبهان 🤍 اسحب واقرأ الصفحة الأولى من الفصل الأول 👈""",
 "#iRead #ireadma #لماذا_ننام #ماثيو_ووكر #النوم #علم_النفس #كتب_عربية #كتب_المغرب")
sext("13",2,"فاستجبنا له","فهد البشارة",C("fastajabna-lah"),"photos/فاستجبنا له/fastajabna-lah-page-3.jpg",None,"ar")
sduel("13",3,C("twisted-love"),C("king-of-wrath"),"Twisted Love or King of Wrath?","Two Ana Huang heroes. Which one do you read first?","en")
book("13","16:30","babel","Babel","en","photos/Babel/babel-aesthetic-1.jpg",
 [("photos/Babel/babel-page-2.jpg",[0,0.3815,1,0.535])],
 """🗼 Babel – R. F. Kuang

Oxford, 1830s. Robin, an orphan from Canton, is trained in the Royal Institute of Translation, the tower where words are turned into silver and magic… and into power for an empire. How far will he go to break it?

A dark academia masterpiece about language, loyalty and revolution 📚 Swipe to read the page 👉""",
 "#iRead #ireadma #Babel #RFKuang #DarkAcademia #Fantasy #BooksMorocco #Bookstagram")
sphoto("13","18:30",4,"Iron Flame","photos/Iron Flame/iron-flame-aesthetic-2.jpg","en",ev=True)
pack("13","21:25","reprendre-sa-vie-en-main","Reprendre sa vie en main","fr","photos/PACK Reprendre sa vie en main/reprendre-sa-vie-en-main-kie-pack-hf-1.jpg",
 """🌱 NOUVEAU PACK · Reprendre sa vie en main

La Théorie Let Them · Un rien peut tout changer ! · Miracle Morning

Arrêter de porter ce qui ne dépend pas de vous, changer par de toutes petites habitudes, et gagner une heure chaque matin. Les 3 best-sellers qui donnent envie de commencer lundi… ou tout de suite ☕

📚 Les 3 livres ensemble à prix réduit en pack""",
 "#iRead #ireadma #LetThem #AtomicHabits #MiracleMorning #DeveloppementPersonnel #LivreMaroc #Bookstagram")

# ---------------- Lundi 14 ----------------
sphoto("14","10:00",1,"Le Pouvoir des habitudes","photos/Le Pouvoir des habitudes/le-pouvoir-des-habitudes-kie-aesthetic-1.jpg","fr")
book("14","12:00","heart-bones","Heart Bones","en","photos/Heart Bones/heart-bones-aesthetic-2.jpg",
 [("photos/Heart Bones/heart-bones-page-1.jpg",[0,0.05,1,0.364])],
 """🌊 Heart Bones – Colleen Hoover

Beyah has survived everything life threw at her. One summer on a peninsula in Texas, one boy next door, Samson… and a past neither of them wants to talk about.

Raw, tender and full of secrets, the way only Colleen can write it 💛 Swipe to read the page 👉""",
 "#iRead #ireadma #HeartBones #ColleenHoover #BookTok #RomanceBooks #BooksMorocco #Bookstagram")
sext("14",2,"The Kite Runner","Khaled Hosseini",C("the-kite-runner"),"photos/The Kite Runner/the-kite-runner-page-5.jpg",None,"en")
scoeur("14",3,C("samarcande"),"Samarcande","Amin Maalouf","Omar Khayyam, un manuscrit perdu et mille ans d'histoire de l'Orient.","fr")
book("14","16:30","a-promised-land","A Promised Land","en","photos/A Promised Land/a-promised-land-aesthetic-2.jpg",
 [("photos/A Promised Land/a-promised-land-page-2.jpg",[0,0,1,0.97])],
 """🇺🇸 A Promised Land – Barack Obama

From a young organizer in Chicago to the White House: the first volume of Barack Obama's memoirs, honest about doubts, family, power and the weight of every decision.

"It will be up to you… to build on what we've done." Swipe to read the page 👉""",
 "#iRead #ireadma #APromisedLand #BarackObama #Memoir #Biography #BooksMorocco #Bookstagram")
sphoto("14","18:30",4,"سكوربيوس","photos/سكوربيوس/scorpius-1-kie-aesthetic-1.jpg","ar",ev=True)
pack("14","21:25","al-najah-box","النجاح","ar","photos/PACK النجاح/al-najah-box-kie-pack-hf-1.jpg",
 """✨ باقة جديدة · النجاح

العادات السبع للناس الأكثر فعالية · كيف تكسب الأصدقاء وتؤثر في الناس · قوة عقلك الباطن

ثلاثة كتب غيّرت حياة الملايين: عادات تصنع النجاح، وفن التعامل مع الناس، وقوة الأفكار التي تزرعها في عقلك كل يوم 🎯

📚 الكتب الثلاثة معًا بثمن مخفض""",
 "#iRead #ireadma #العادات_السبع #ديل_كارنيجي #قوة_عقلك_الباطن #تطوير_الذات #كتب_عربية #كتب_المغرب")

# ---------------- Mardi 15 ----------------
sphoto("15","10:00",1,"موت صغير","photos/موت صغير/mawt-saghir-aesthetic-1.jpg","ar")
book("15","12:00","kill-joy","Kill Joy","en","photos/Kill Joy/kill-joy-aesthetic-5.jpg",
 [("photos/Kill Joy/kill-joy-page-1.jpg",[0,0.1,1,0.83])],
 """🔪 Kill Joy – Holly Jackson

Before A Good Girl's Guide to Murder, there was a murder mystery party. Pip and her friends play a game set in 1924… and Pip discovers she's very, very good at solving murders.

The perfect short prequel for a cozy, clue-filled night 🕵️‍♀️ Swipe to read the page 👉

📚 Also in our YA Mystery pack (discounted pack price)""",
 "#iRead #ireadma #KillJoy #HollyJackson #AGoodGirlsGuideToMurder #Mystery #BooksMorocco #Bookstagram")
sext("15",2,"November 9","Colleen Hoover",C("november-9"),"photos/November 9/november-9-page-4.jpg",[0,0.15,1,0.905],"en")
sduel("15",3,C("saykolojiyat-al-mal"),C("al-ab-al-ghani"),"سيكولوجية المال أم الأب الغني والأب الفقير؟","كتابان غيّرا نظرة الملايين إلى المال، بأيهما تبدأ؟","ar")
book("16","12:00","betting-on-you","Betting on You","en","photos/Betting on You/betting-on-you-aesthetic-1.jpg",
 [("photos/Betting on You/betting-on-you-page-1.jpg",[0,0.172,1,0.655])],
 """🎲 Betting on You – Lynn Painter

Bailey and Charlie can't stand each other. So they make a bet: whoever falls first loses. Fake dating, a road trip and a lot of banter… what could go wrong?

The funniest rom-com of the season, with a piggyback ride you'll never forget 🥹 Swipe to read the page 👉""",
 "#iRead #ireadma #BettingOnYou #LynnPainter #RomCom #FakeDating #BooksMorocco #Bookstagram")
sphoto("15","18:30",4,"Yellowface","photos/Yellowface/yellowface-aesthetic-1.jpg","en",ev=True)
pack("15","21:25","hormozi-100m","Hormozi $100M","en","photos/PACK Hormozi $100M/hormozi-100m-kie-pack-hf-1.jpg",
 """💼 NEW PACK · Hormozi $100M

$100M Offers · $100M Leads · $100M Money Models

Make offers so good people feel stupid saying no, get strangers to want your stuff, and turn it all into a business that makes money. The complete Alex Hormozi playbook for anyone building something 🚀

📚 The 3 books together at a discounted pack price""",
 "#iRead #ireadma #AlexHormozi #100MOffers #Entrepreneurship #Business #BooksMorocco #Bookstagram")

# ---------------- Mercredi 16 ----------------
sphoto("16","10:00",1,"L'Obstacle est le chemin","photos/L'Obstacle est le chemin/l-obstacle-est-le-chemin-kie-aesthetic-1.jpg","fr")
sext("16",2,"لا تكذب أبدًا","فريدا مكفادن",C("la-takdhib-abadan"),"photos/لا تكذب أبدًا/la-takdhib-abadan-page-2.jpg",[0,0.36,1,1],"ar")
scoeur("16",3,C("qandisha"),"قنديشة","إيمان الناضفي","رعب من الأساطير المغربية… هل تجرؤ على قراءتها ليلًا؟","ar")
sphoto("16","18:30",4,"The Poppy War","photos/The Poppy War/the-poppy-war-aesthetic-2.jpg","en",ev=True)
pack("16","21:25","sharkawi-box","أدهم شرقاوي","ar","photos/PACK أدهم شرقاوي/sharkawi-box-kie-pack-hf-1.jpg",
 """🤍 باقة جديدة · أدهم شرقاوي

إلى المنكسرة قلوبهم · رسائل من القرآن · نبض

كلمات تجبر الخاطر، ووقفات مع آيات الله، ورواية عن الحب والقلب… ثلاثة كتب لأدهم شرقاوي بأسلوبه الذي يلامس الروح 🌙

📚 الكتب الثلاثة معًا بثمن مخفض""",
 "#iRead #ireadma #أدهم_شرقاوي #إلى_المنكسرة_قلوبهم #رسائل_من_القرآن #نبض #كتب_عربية #كتب_المغرب")

# ---------------- Jeudi 17 ----------------
sphoto("17","10:00",1,"نار بلا شرار","photos/نار بلا شرار/nar-bila-sharar-aesthetic-1.jpg","ar")
book("17","12:00","powerless","Powerless","en","photos/Powerless/powerless-lauren-roberts-aesthetic-2.jpg",
 [("photos/Powerless/powerless-lauren-roberts-page-2.jpg",[0.12,0.6,0.858,0.885])],
 """🗡️ Powerless – Lauren Roberts

In Ilya, the Ordinaries without powers are hunted. Paedyn is one of them, hiding in plain sight… until she saves the prince who was raised to kill people like her.

Enemies to lovers, deadly trials and a slow burn that will ruin you 💙 Swipe to read the page 👉""",
 "#iRead #ireadma #Powerless #LaurenRoberts #Romantasy #EnemiesToLovers #BooksMorocco #Bookstagram")
sext("17",2,"No Longer Human","Osamu Dazai",C("no-longer-human"),"photos/No Longer Human/no-longer-human-page-5.jpg",[0,0.095,1,0.505],"en")
sduel("17",3,C("chanson-douce"),C("l-attentat"),"Chanson douce ou L'Attentat ?","Deux romans qui ne vous lâchent plus. Lequel ouvrez-vous ce soir ?","fr")
sphoto("17","18:30",4,"Immortality: A Love Story","photos/Immortality: A Love Story/immortality-a-love-story-aesthetic-1.jpg","en",ev=True)
pack("17","21:25","career-boost","Career Boost","en","photos/PACK Career Boost/career-boost-kie-pack-hf-1.jpg",
 """🚀 PACK · Career Boost

The 1-Page Marketing Plan · Six Thinking Hats · The First 90 Days · Limitless

A new job, a new project, a new year: four books to think clearly, learn faster, market anything and nail your first 90 days 💼

📚 The 4 books together at a discounted pack price""",
 "#iRead #ireadma #CareerBoost #Limitless #TheFirst90Days #Productivity #BooksMorocco #Bookstagram")

# ---------------- Vendredi 18 ----------------
sphoto("18","10:00",1,"La Femme de ménage voit tout","photos/La Femme de ménage voit tout/la-femme-de-menage-voit-tout-kie-aesthetic-1.jpg","fr")
book("18","12:00","believe-me","Believe Me","en","photos/Believe Me/believe-me-mafi-aesthetic-3.jpg",
 [("photos/Believe Me/believe-me-mafi-page-1.jpg",[0,0.37,1,1])],
 """💍 Believe Me – Tahereh Mafi

Warner and Juliette's wedding day, told by Warner himself. After everything they survived, one last Shatter Me story full of nerves, love and "I do" 🥹

A must for every Shatter Me fan. Swipe to read the page 👉""",
 "#iRead #ireadma #BelieveMe #TaherehMafi #ShatterMe #Romantasy #BooksMorocco #Bookstagram")
sext("18",2,"The Stranger","Albert Camus",C("the-stranger"),"photos/The Stranger/the-stranger-page-2.jpg",[0,0,0.86,1],"en")
scoeur("18",3,C("the-song-of-achilles"),"The Song of Achilles","Madeline Miller","The Trojan War, retold as the most beautiful love story.","en")
sphoto("18","18:30",4,"King of Wrath","photos/King of Wrath/king-of-wrath-aesthetic-2.jpg","en",ev=True)
pack("18","21:25","thrillers-psy-ar","Thrillers psychologiques (arabe)","ar","photos/PACK Thrillers psychologiques (arabe)/thrillers-psy-ar-kie-pack-hf-1.jpg",
 """🖤 باقة جديدة · روايات الإثارة النفسية

الخادمة · المريضة الصامتة · متلازمة فريجولي

خادمة تخفي أكثر مما تقول، ومريضة صامتة منذ سنوات، ورجل يرى الوجوه نفسها في كل مكان… ثلاث روايات لن تتركها قبل الصفحة الأخيرة ☕🌧️

📚 الروايات الثلاث معًا بثمن مخفض""",
 "#iRead #ireadma #الخادمة #المريضة_الصامتة #متلازمة_فريجولي #روايات_إثارة #كتب_عربية #كتب_المغرب")

# ---------------- Samedi 19 ----------------
sphoto("19","10:00",1,"حالات نادرة 5","photos/حالات نادرة 5/halat-nadira-5-kie-aesthetic-1.jpg","ar")
book("19","12:00","regretting-you","Regretting You","en","photos/Regretting You/regretting-you-aesthetic-1.jpg",
 [("photos/Regretting You/regretting-you-page-1.jpg",[0.07,0.08,0.96,0.548])],
 """💔 Regretting You – Colleen Hoover

A mother and a daughter who can't understand each other. A tragedy that reveals a secret. And two love stories, years apart, that change everything.

One of Colleen's most emotional books, about family, forgiveness and first love 🎞️ Swipe to read the page 👉""",
 "#iRead #ireadma #RegrettingYou #ColleenHoover #BookTok #RomanceBooks #BooksMorocco #Bookstagram")
sext("19",2,"Reasons to Stay Alive","Matt Haig",C("reasons-to-stay-alive"),"photos/Reasons to Stay Alive/reasons-to-stay-alive-page-1.jpg",None,"en")
sduel("19",3,C("ard-zikola"),C("al-jassasa"),"أرض زيكولا أم الجساسة؟","روايتان فانتازيا عربيتان، بأيهما تبدأ؟","ar")
sphoto("19","18:30",4,"Lights Out","photos/Lights Out/lights-out-aesthetic-3.jpg","en",ev=True)
pack("19","21:25","amr-abdelhamid-box","عمرو عبد الحميد","ar","photos/PACK عمرو عبد الحميد/amr-abdelhamid-box-kie-pack-hf-1.jpg",
 """🏜️ باقة جديدة · عمرو عبد الحميد

أرض زيكولا · أماريتا · وادي الذئاب المنسية

في زيكولا يدفع الناس ثمن كل شيء من ذكائهم… ثلاثية الفانتازيا العربية التي أحبها الملايين، كاملة 🔥

📚 الأجزاء الثلاثة معًا بثمن مخفض""",
 "#iRead #ireadma #أرض_زيكولا #عمرو_عبد_الحميد #أماريتا #فانتازيا #كتب_عربية #كتب_المغرب")

P.sort(key=lambda x:x["publish_at"])
json.dump(P,open("plan.json","w"),ensure_ascii=False,indent=1)
print(len(P))
