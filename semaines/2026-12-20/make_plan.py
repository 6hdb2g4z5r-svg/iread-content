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

ph=lambda t,f:f"photos/{t}/{f}"

# ---------------- Dimanche 20 ----------------
sphoto("20","10:00",1,"مملكة الأشرار",ph("مملكة الأشرار","mamlakat-al-ashrar-aesthetic-1.jpg"),"ar")
book("20","12:00","all-your-perfects","All Your Perfects","en",ph("All Your Perfects","all-your-perfects-aesthetic-4.jpg"),
 [(ph("All Your Perfects","all-your-perfects-page-3.jpg"),[0.055,0.15,0.96,0.565])],
 """🌼 All Your Perfects – Colleen Hoover

Quinn and Graham met at the worst moment of their lives… and fell in love at first sight. Years later, their marriage is quietly breaking under everything they can't say to each other. Can a love this perfect survive its imperfections?

One of Colleen's most emotional books. Have tissues ready 🤍 Swipe to read the page 👉""",
 "#iRead #ireadma #AllYourPerfects #ColleenHoover #BookTok #RomanceBooks #BooksMorocco #Bookstagram")
sext("20",2,"This Is How You Heal","Brianna Wiest",C("this-is-how-you-heal"),ph("This Is How You Heal","this-is-how-you-heal-page-3.jpg"),None,"en")
scoeur("20",3,C("leon-l-africain"),"Léon l'Africain","Amin Maalouf","De Grenade à Fès, Tombouctou et Rome : la vie d'un voyageur hors du commun.","fr")
book("20","16:30","mutalazimat-frigoli","متلازمة فريجولي","ar",ph("متلازمة فريجولي","mutalazimat-frigoli-aesthetic-1.jpg"),
 [(ph("متلازمة فريجولي","mutalazimat-frigoli-page-1.jpg"),None)],
 """🎭 متلازمة فريجولي – منال معشي

ماذا لو رأيت الوجه نفسه في كل مكان؟ في الشارع، في العمل، في كل غريب يمر بجانبك… رواية إثارة نفسية تلعب بأعصابك وتجعلك تشك في كل ما تراه حتى الصفحة الأخيرة.

اسحب واقرأ الصفحة… «حتى وجود هذا الكتاب بين كفيك الآن ليس صدفة» 👈

📚 متوفرة أيضًا في باقة روايات الإثارة النفسية بثمن مخفض""",
 "#iRead #ireadma #متلازمة_فريجولي #منال_معشي #روايات_إثارة #روايات_عربية #كتب_عربية #كتب_المغرب")
sphoto("20","18:30",4,"The Deal",ph("The Deal","the-deal-aesthetic-2.jpg"),"en",ev=True)
book("20","21:25","ego-is-the-enemy","Ego Is the Enemy","en",ph("Ego Is the Enemy","ego-is-the-enemy-aesthetic-4.jpg"),
 [(ph("Ego Is the Enemy","ego-is-the-enemy-page-1.jpg"),[0.1,0.07,1,0.632])],
 """🗿 Ego Is the Enemy – Ryan Holiday

Starting out, at the top, or after a failure: at every stage, ego is the voice that tells you you've already made it. Drawing on Stoic philosophy and stories from history, Ryan Holiday shows how to stay humble, focused and hungry.

The perfect book to close the year and plan the next one with a clear head 💪 Swipe to read the page 👉""",
 "#iRead #ireadma #EgoIsTheEnemy #RyanHoliday #Stoicism #SelfGrowth #BooksMorocco #Bookstagram")

# ---------------- Lundi 21 ----------------
sphoto("21","10:00",1,"Stratégie Océan Bleu",ph("Stratégie Océan Bleu","strategie-ocean-bleu-aesthetic-1.jpg"),"fr")
book("21","12:00","miracle-morning","Miracle Morning","fr",ph("Miracle Morning","miracle-morning-kie-aesthetic-1.jpg"),
 [(ph("Miracle Morning","miracle-morning-page-4.jpg"),None)],
 """☀️ Miracle Morning – Hal Elrod

Et si la première heure de votre journée changeait toutes les autres ? Silence, affirmations, visualisation, exercice, lecture, écriture : 6 habitudes simples, avant que le monde se réveille, pour reprendre la main sur sa vie.

Le livre idéal pour commencer la nouvelle année du bon pied ✨ Faites glisser pour lire la page 👉""",
 "#iRead #ireadma #MiracleMorning #HalElrod #RoutineDuMatin #DeveloppementPersonnel #LivreMaroc #Bookstagram")
sext("21",2,"أبي الذي أكره","د. عماد رشاد عثمان",C("abi-alladhi-akrah"),ph("أبي الذي أكره","abi-alladhi-akrah-page-2.jpg"),None,"ar")
sduel("21",3,C("sauve-moi"),C("un-appartement-a-paris"),"Sauve-moi ou Un appartement à Paris ?","Deux Musso, deux nuits blanches. Lequel ouvrez-vous en premier ?","fr")
book("21","16:30","iron-flame","Iron Flame","en",ph("Iron Flame","iron-flame-aesthetic-3.jpg"),
 [(ph("Iron Flame","iron-flame-page-1.jpg"),[0,0.15,1,0.53])],
 """🐉 Iron Flame – Rebecca Yarros

Violet survived her first year at Basgiath War College. Now the real war begins: secrets, betrayals, new dragons… and Xaden, who's hiding more than ever.

Book 2 of The Empyrean, after Fourth Wing. Fly or die 🔥 Swipe to read Xaden's words 👉""",
 "#iRead #ireadma #IronFlame #RebeccaYarros #TheEmpyrean #Romantasy #BooksMorocco #Bookstagram")
sphoto("21","18:30",4,"Crooked Kingdom",ph("Crooked Kingdom","crooked-kingdom-aesthetic-4.jpg"),"en",ev=True)
book("21","21:25","saykolojiyat-al-mal","سيكولوجية المال","ar",ph("سيكولوجية المال","saykolojiyat-al-mal-aesthetic-2.jpg"),
 [(ph("سيكولوجية المال","saykolojiyat-al-mal-page-1.jpg"),None)],
 """💰 سيكولوجية المال – مورجان هاوسل

«لا أحد مجنون»… كل واحد منا يتعامل مع المال حسب تجربته الخاصة. في 19 قصة قصيرة، يشرح مورجان هاوسل لماذا لا تتعلق الثروة بالذكاء، بل بالسلوك والصبر.

من أكثر الكتب مبيعًا في العالم، بترجمة كنان القرحالي ✨ اسحب واقرأ الصفحة 👈

📚 متوفر أيضًا في باقة المال بثمن مخفض""",
 "#iRead #ireadma #سيكولوجية_المال #مورجان_هاوسل #المال #تطوير_الذات #كتب_عربية #كتب_المغرب")

# ---------------- Mardi 22 ----------------
sphoto("22","10:00",1,"السجيل",ph("السجيل","al-sijjil-aesthetic-3.jpg"),"ar")
book("22","12:00","fan-al-lamubalat-ar","فن اللامبالاة","ar",ph("فن اللامبالاة","fan-al-lamubalat-ar-aesthetic-1.jpg"),
 [(ph("فن اللامبالاة","fan-al-lamubalat-ar-page-1.jpg"),None)],
 """🧡 فن اللامبالاة – مارك مانسون

كتاب لا يعدك بأن كل شيء سيكون رائعًا، بل يعلمك أن تختار بذكاء ما يستحق اهتمامك… وأن تترك الباقي. صريح، ساخر، ومريح على نحو غريب.

«لا تكن خاصًا، ولا تكن فريدًا»… اسحب واقرأ الصفحة 👈 بترجمة الحارث النبهان""",
 "#iRead #ireadma #فن_اللامبالاة #مارك_مانسون #تطوير_الذات #علم_النفس #كتب_عربية #كتب_المغرب")
sext("22",2,"Never Lie","Freida McFadden",C("never-lie"),ph("Never Lie","never-lie-page-3.jpg"),[0,0.06,1,1],"en")
scoeur("22",3,C("la-bibliotheque-des-reves-secrets"),"La Bibliothèque des rêves secrets","Michiko Aoyama","Une bibliothécaire qui recommande toujours le livre dont vous avez besoin.","fr")
book("22","16:30","the-art-of-laziness","The Art of Laziness","en",ph("The Art of Laziness","library-mindset-aesthetic-3.jpg"),
 [(ph("The Art of Laziness","library-mindset-page-3.jpg"),None)],
 """🛋️ The Art of Laziness – Library Mindset

Procrastination isn't a time problem, it's an energy problem. Short, punchy chapters to stop being busy and start being productive: say no, protect your focus, and climb the right ladder.

The perfect little book for a new year without excuses 🎯 Swipe to read the page 👉""",
 "#iRead #ireadma #TheArtOfLaziness #LibraryMindset #Productivity #SelfImprovement #BooksMorocco #Bookstagram")
sphoto("22","18:30",4,"Good Girl Complex",ph("Good Girl Complex","good-girl-complex-aesthetic-1.jpg"),"en",ev=True)
pack("22","21:25","classiques-monde-ar","Classiques du monde (arabe)","ar",ph("PACK Classiques du monde (arabe)","classiques-monde-ar-kie-pack-hf-1.jpg"),
 """📚 باقة · كلاسيكيات عالمية

1984 · مزرعة الحيوان · الأم · الخيميائي

أورويل الذي تنبأ بعالم المراقبة، وغوركي وثورة أم بسيطة، وكويلو ورحلة البحث عن الكنز… أربع روايات غيّرت الأدب العالمي، بين يديك بالعربية ✨

📚 الكتب الأربعة معًا بثمن مخفض في الباقة""",
 "#iRead #ireadma #كلاسيكيات #جورج_أورويل #1984 #الخيميائي #كتب_عربية #كتب_المغرب")

# ---------------- Mercredi 23 ----------------
sphoto("23","10:00",1,"الوحش الذي يسكنك يمكن أن يكون لطيفًا",ph("الوحش الذي يسكنك يمكن أن يكون لطيفًا","al-wahsh-aesthetic-1.jpg"),"ar")
book("23","12:00","a-promised-land","A Promised Land","en",ph("A Promised Land","a-promised-land-aesthetic-3.jpg"),
 [(ph("A Promised Land","a-promised-land-page-1.jpg"),None)],
 """🇺🇸 A Promised Land – Barack Obama

"When I was a kid, my aspirations were simple." From a boy who wanted a dog to the first Black president of the United States: the first volume of Barack Obama's memoirs, honest about doubt, family and the weight of every decision.

A long winter read you won't want to put down ☕ Swipe to read the first page 👉""",
 "#iRead #ireadma #APromisedLand #BarackObama #Memoir #Biography #BooksMorocco #Bookstagram")
sext("23",2,"الجلاد تحت جلدي","د. عماد رشاد عثمان",C("al-jallad-tahta-jildi"),ph("الجلاد تحت جلدي","al-jallad-tahta-jildi-page-3.jpg"),None,"ar")
sduel("23",3,C("sama-bila-diya"),C("ayna-al-mafar"),"سماء بلا ضياء أم أين المفر؟","روايتان لخولة حمدي، بأيهما تبدأ؟","ar")
book("23","16:30","rasail-min-al-nabi","رسائل من النبي ﷺ","ar",ph("رسائل من النبي ﷺ","rasail-min-al-nabi-aesthetic-1.jpg"),
 [(ph("رسائل من النبي ﷺ","rasail-min-al-nabi-page-2.jpg"),None)],
 """🤍 رسائل من النبي ﷺ – أدهم شرقاوي

رسائل قصيرة مستوحاة من أحاديث النبي ﷺ ومواقفه، يكتبها أدهم شرقاوي بأسلوبه الذي يلامس القلب: رسالة في كل صفحة، تذكّرك وتواسيك وتعيدك إلى الطريق.

«لا تسأل متى ستنهض هذه الأمة؟! انهض أولًا أنت!» اسحب واقرأ الصفحة 👈

📚 متوفر أيضًا في باقة رسائل بثمن مخفض""",
 "#iRead #ireadma #رسائل_من_النبي #أدهم_شرقاوي #كتب_دينية #تطوير_الذات #كتب_عربية #كتب_المغرب")
sphoto("23","18:30",4,"Before We Say Goodbye",ph("Before We Say Goodbye","before-we-say-goodbye-aesthetic-3.jpg"),"en",ev=True)
pack("23","21:25","mental-de-champion","Mental de champion","fr",ph("PACK Mental de champion","mental-de-champion-kie-pack-hf-1.jpg"),
 """🏆 PACK · Mental de champion

Plus rien ne pourra me blesser · Réfléchissez et devenez riche – Le Journal · 365 lois

Le mental d'acier de David Goggins, les principes de Napoleon Hill à mettre en pratique chaque jour, et une loi de Robert Greene pour chaque jour de l'année. Le trio parfait pour attaquer la nouvelle année 💪

📚 Les 3 livres ensemble à prix réduit en pack""",
 "#iRead #ireadma #DavidGoggins #NapoleonHill #RobertGreene #Discipline #LivreMaroc #Bookstagram")

# ---------------- Jeudi 24 ----------------
sphoto("24","10:00",1,"الجساسة",ph("الجساسة","al-jassasa-aesthetic-1.jpg"),"ar")
book("24","12:00","the-poppy-war","The Poppy War","en",ph("The Poppy War","the-poppy-war-aesthetic-3.jpg"),
 [(ph("The Poppy War","the-poppy-war-page-1.jpg"),[0,0,1,0.645])],
 """🔥 The Poppy War – R. F. Kuang

A war orphan from the countryside passes the empire's hardest exam and enters Sinegard, the elite military academy. There, Rin discovers a power linked to a vengeful god… and the price of using it.

A dark, brilliant fantasy inspired by 20th-century Chinese history, by the author of Babel ⚔️ Swipe to read the page 👉""",
 "#iRead #ireadma #ThePoppyWar #RFKuang #Fantasy #GrimdarkFantasy #BooksMorocco #Bookstagram")
sext("24",2,"The Power of Now","Eckhart Tolle",C("the-power-of-now"),ph("The Power of Now","the-power-of-now-page-6.jpg"),[0,0,0.9,1],"en")
scoeur("24",3,C("l-envol"),"L'Envol","Aurélie Valognes","Une histoire de famille, de courage et de nouveaux départs.","fr")
book("24","16:30","zero-to-one","Zero to One","en",ph("Zero to One","zero-to-one-aesthetic-4.jpg"),
 [(ph("Zero to One","zero-to-one-page-2.jpg"),None)],
 """🚀 Zero to One – Peter Thiel with Blake Masters

Copying what works takes the world from 1 to n. Creating something new takes it from 0 to 1. The PayPal co-founder explains why great companies avoid competition and build monopolies of value.

A must-read before launching anything in the new year 💡 Swipe to read the page 👉""",
 "#iRead #ireadma #ZeroToOne #PeterThiel #Startups #Entrepreneurship #BooksMorocco #Bookstagram")
sphoto("24","18:30",4,"Unite Me",ph("Unite Me","unite-me-aesthetic-1.jpg"),"en",ev=True)

# ---------------- Vendredi 25 ----------------
sphoto("25","10:00",1,"أكتب حتى لا يأكلني الشيطان",ph("أكتب حتى لا يأكلني الشيطان","aktub-hatta-la-yakulani-aesthetic-3.jpg"),"ar")
book("25","12:00","lights-out","Lights Out","en",ph("Lights Out","lights-out-aesthetic-1.jpg"),
 [(ph("Lights Out","lights-out-page-1.jpg"),[0.02,0.418,1,0.73])],
 """💀 Lights Out – Navessa Allen

The couple who slays together stays together. A TikTok-viral dark romance: Josh, a hacker who watches over Aubrey from the shadows, and a story that is far more twisted than it looks. 18+

Swipe to read the page… and decide if you're brave enough 🖤

📚 Also in our Into Darkness pack (discounted pack price)""",
 "#iRead #ireadma #LightsOut #NavessaAllen #DarkRomance #BookTok #BooksMorocco #Bookstagram")
sext("25",2,"أنوثة طاغية","هالة بنت محمد غبان",C("unuthat-taghiya"),ph("أنوثة طاغية","unuthat-taghiya-page-2.jpg"),None,"ar")
sduel("25",3,C("l-homme-qui-voulait-etre-heureux"),C("un-monde-presque-parfait"),"L'homme qui voulait être heureux ou Un monde presque parfait ?","Deux Laurent Gounelle pour finir l'année plus léger. Votre choix ?","fr")
book("25","16:30","good-vibes-good-life","Good Vibes, Good Life","en",ph("Good Vibes, Good Life","good-vibes-good-life-aesthetic-7.jpg"),
 [(ph("Good Vibes, Good Life","good-vibes-good-life-page-5.jpg"),None)],
 """✨ Good Vibes, Good Life – Vex King

"Self-love is the balance between accepting yourself as you are while knowing you deserve better, and then working towards it."

How self-love unlocks your greatness: protect your energy, let go of what drains you, and choose yourself without guilt. The gentle reset everyone needs before a new year 🤍 Swipe to read the page 👉""",
 "#iRead #ireadma #GoodVibesGoodLife #VexKing #SelfLove #SelfGrowth #BooksMorocco #Bookstagram")
sphoto("25","18:30",4,"Twisted",ph("Twisted Hate","twisted-hate-aesthetic-3.jpg"),"en",ev=True)

# ---------------- Samedi 26 ----------------
sphoto("26","10:00",1,"العادات السبع للناس الأكثر فعالية",ph("العادات السبع للناس الأكثر فعالية","al-adat-al-sabaa-lil-nas-aesthetic-1.jpg"),"ar")
book("26","12:00","it-starts-with-us","It Starts with Us","en",ph("It Starts with Us","it-starts-with-us-aesthetic-2.jpg"),
 [(ph("It Starts with Us","it-starts-with-us-page-1.jpg"),[0,0.05,1,1])],
 """🌊 It Starts with Us – Colleen Hoover

Lily and Atlas finally get their second chance… but Ryle isn't ready to let go. The sequel to It Ends with Us, told by both of them: tender, hopeful and impossible to put down.

"Before you, I had never met love at all." Swipe to read the page 👉""",
 "#iRead #ireadma #ItStartsWithUs #ColleenHoover #BookTok #RomanceBooks #BooksMorocco #Bookstagram")
sext("26",2,"جلسات نفسية","د. محمد إبراهيم",C("jalasat-nafsiya"),ph("جلسات نفسية","jalasat-nafsiya-page-1.jpg"),None,"ar")
scoeur("26",3,C("au-pays-tahar-ben-jelloun"),"Au pays","Tahar Ben Jelloun","Le retour au Maroc d'un homme qui a passé sa vie en France.","fr")
book("26","16:30","the-compound-effect","The Compound Effect","en",ph("The Compound Effect","the-compound-effect-aesthetic-2.jpg"),
 [(ph("The Compound Effect","the-compound-effect-page-4.jpg"),None)],
 """📈 The Compound Effect – Darren Hardy

"Small, smart choices + consistency + time = radical difference."

No magic trick, no overnight success: just tiny daily decisions that add up to a completely different life. The perfect book to set your goals for the new year 💪 Swipe to read the page 👉""",
 "#iRead #ireadma #TheCompoundEffect #DarrenHardy #Habits #Discipline #BooksMorocco #Bookstagram")
sphoto("26","18:30",4,"The Cousins",ph("The Cousins","the-cousins-aesthetic-3.jpg"),"en",ev=True)

for it in P:
    if it["id"].endswith("mutalazimat-frigoli"): it["slides"][0]["args"]["cy"]=1.0
P.sort(key=lambda x:x["publish_at"])
json.dump(P,open("plan.json","w"),ensure_ascii=False,indent=1)
print(len(P))
