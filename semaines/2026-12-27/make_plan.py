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
def sduel(day,n,a,b,q,sub,lang):
    cta={"fr":"Réponds en message","en":"Reply in DM","ar":"أجب في رسالة"}[lang]
    kk={"fr":"A ou B ?","en":"A or B?","ar":"أ أم ب؟"}[lang]
    P.append({"id":f"story-{D}{day}-{n}","kind":"story","publish_at":T(day,"15:45"),"title":q,"slides":[{"fn":"story_duel","args":{"cover_a":a,"cover_b":b,"question":q,"sub":sub,"cta":cta,"kicker":"A ou B ?" if lang=="fr" else ("A or B?" if lang=="en" else "أيّهما تختار؟"),"lang":lang}}]})
def scoeur(day,n,cover,title,author,tag,lang):
    k={"fr":("Coup de cœur","Commande en DM"),"en":("Staff pick","Order via DM"),"ar":("اختيارنا","اطلبه عبر الرسائل")}[lang]
    P.append({"id":f"story-{D}{day}-{n}","kind":"story","publish_at":T(day,"15:45"),"title":("Coup de cœur · " if lang!="ar" else "اختيارنا · ")+title,"slides":[{"fn":"story_cover_full","args":{"cover_path":cover,"title":title,"author":author,"tagline":tag,"kicker":k[0],"cta":k[1],"lang":lang}}]})
C=lambda s:f"couvertures/{s}.jpg"

ph=lambda t,f:f"photos/{t}/{f}"

d27,d28,d29,d30,d31,d01,d02="2026-12-27","2026-12-28","2026-12-29","2026-12-30","2026-12-31","2027-01-01","2027-01-02"

# ---------------- Dimanche 27 ----------------
sphoto(d27,"10:00",1,"ثلاثية غرناطة",ph("ثلاثية غرناطة","thulathiyat-gharnata-aesthetic-1.jpg"),"ar")
book(d27,"12:00","breaking-the-habit-of-being-yourself","Breaking the Habit of Being Yourself","en",ph("Breaking the Habit of Being Yourself","breaking-the-habit-of-being-yourself-aesthetic-2.jpg"),
 [(ph("Breaking the Habit of Being Yourself","breaking-the-habit-of-being-yourself-page-3.jpg"),[0,0.108,1,0.635]),
  (ph("Breaking the Habit of Being Yourself","breaking-the-habit-of-being-yourself-page-2.jpg"),[0,0.24,1,0.552])],
 """🧠 Breaking the Habit of Being Yourself – Dr. Joe Dispenza

Same thoughts, same feelings, same choices… and the same life, year after year. Joe Dispenza explains why your body gets "addicted" to the emotions of the past, and how to rewire your mind to create a new version of yourself.

The perfect book to start the new year as someone new ✨ Swipe to read the pages 👉""",
 "#iRead #ireadma #BreakingTheHabit #JoeDispenza #Mindset #SelfGrowth #BooksMorocco #Bookstagram")
sext(d27,2,"ألف شمس ساطعة","خالد حسيني",C("alf-shams-satia"),ph("ألف شمس ساطعة","alf-shams-satia-page-1.jpg"),[0.15,0.12,0.85,0.64],"ar")
sduel(d27,3,C("samarcande"),C("le-rocher-de-tanios"),"Samarcande ou Le Rocher de Tanios ?","Deux voyages signés Amin Maalouf. Lequel ouvrez-vous ce soir ?","fr")
book(d27,"16:30","la-chute","La Chute","fr",ph("La Chute","lachute-aesthetic-2-4x5.jpg"),
 [(ph("La Chute","lachute-page-2.jpg"),[0,0.415,1,0.885])],
 """🌊 La Chute – Albert Camus

Dans un bar d'Amsterdam, Jean-Baptiste Clamence, ancien avocat parisien admiré de tous, se confesse à un inconnu. Un monologue brillant et dérangeant, qui finit par nous tendre un miroir.

« L'homme est ainsi, cher monsieur, il a deux faces : il ne peut pas aimer sans s'aimer. » Faites glisser pour lire la page 👉

📚 Aussi dans notre pack Albert Camus, à prix réduit""",
 "#iRead #ireadma #LaChute #AlbertCamus #Classique #LitteratureFrancaise #LivreMaroc #Bookstagram")
sphoto(d27,"18:30",4,"Six of Crows",ph("Six of Crows","six-of-crows-aesthetic-3.jpg"),"en",ev=True)

# ---------------- Lundi 28 ----------------
sphoto(d28,"10:00",1,"أبي الذي أكره",ph("أبي الذي أكره","abi-alladhi-akrah-aesthetic-1.jpg"),"ar")
book(d28,"12:00","fearless-lauren-roberts","Fearless","en",ph("Fearless","fearless-aesthetic-4.jpg"),
 [(ph("Fearless","fearless-page-1-redresse.jpg"),[0.01,0.207,0.99,0.557])],
 """👑 Fearless – Lauren Roberts

Betrothed. Betrayed. Destined for each other? The explosive finale of the Powerless trilogy: Paedyn and Kai, one last time, between love, loyalty and a kingdom that wants them apart.

"You are my inevitable." Swipe to read the page… if your heart can take it 🖤

📚 Also in our Romantasy pack (discounted pack price)""",
 "#iRead #ireadma #Fearless #LaurenRoberts #PowerlessTrilogy #Romantasy #BooksMorocco #Bookstagram")
sext(d28,2,"Atomic Habits","James Clear",C("atomic-habits"),ph("Atomic Habits","atomic-habits-page-5.jpg"),None,"en")
scoeur(d28,3,C("la-boite-a-merveilles"),"La Boîte à merveilles","Ahmed Sefrioui","L'enfance à Fès racontée avec tendresse : un classique marocain à relire.","fr")
book(d28,"16:30","the-art-of-spending-money","The Art of Spending Money","en",ph("The Art of Spending Money","the-art-of-spending-money-aesthetic-2.jpg"),
 [(ph("The Art of Spending Money","the-art-of-spending-money-page-2.jpg"),[0,0.385,1,0.805]),
  (ph("The Art of Spending Money","the-art-of-spending-money-page-1.jpg"),None)],
 """💸 The Art of Spending Money – Morgan Housel

After The Psychology of Money, Morgan Housel looks at the other side: how to spend well. Why the same purchase makes one person happy and another anxious, and how to use money to buy what really matters: freedom, time, peace of mind.

The best book to set your money goals for the new year 💡 Swipe to read the pages 👉

📚 Also in our Money Mindset pack (discounted pack price)""",
 "#iRead #ireadma #TheArtOfSpendingMoney #MorganHousel #PersonalFinance #MoneyMindset #BooksMorocco #Bookstagram")
sphoto(d28,"18:30",4,"Believe Me",ph("Believe Me","believe-me-mafi-aesthetic-4.jpg"),"en",ev=True)

# ---------------- Mardi 29 ----------------
sphoto(d29,"10:00",1,"قوانين التحرر من الصراع النفسي",ph("قوانين التحرر من الصراع النفسي","qawanin-al-taharrur-aesthetic-1.jpg"),"ar")
book(d29,"12:00","ikigai","Ikigai","en",ph("Ikigai","ikigai-aesthetic-1.jpg"),
 [(ph("Ikigai","ikigai-page-2.jpg"),[0,0,1,0.82]),(ph("Ikigai","ikigai-page-1.jpg"),[0,0.06,1,1])],
 """🌸 Ikigai – Héctor García & Francesc Miralles

Why do so many people in Okinawa live past 100, happy and active? The Japanese call it ikigai: a reason to get up every morning. Flow, friendship, simple food, movement… small secrets for a long and happy life.

"The happiest people are not the ones who achieve the most." Swipe to read the pages 👉""",
 "#iRead #ireadma #Ikigai #JapaneseWisdom #HappyLife #SelfGrowth #BooksMorocco #Bookstagram")
sext(d29,2,"رسائل من القرآن","أدهم شرقاوي",C("rasail-min-al-quran"),ph("رسائل من القرآن","rasail-min-al-quran-page-1.jpg"),[0,0,1,0.82],"ar")
sduel(d29,3,C("quarante-regles-de-l-amour-ar"),C("l-alchimiste-ar"),"قواعد العشق الأربعون أم الخيميائي؟","روايتان عن الرحلة والبحث عن الذات، بأيهما تبدأ؟","ar")
book(d29,"16:30","le-pouvoir-du-moment-present","Le Pouvoir du moment présent","fr",ph("Le Pouvoir du moment présent","le-pouvoir-du-moment-present-kie-aesthetic-1.jpg"),
 [(ph("Le Pouvoir du moment présent","le-pouvoir-du-moment-present-page-1.jpg"),[0,0.118,1,1])],
 """🌿 Le Pouvoir du moment présent – Eckhart Tolle

Et si l'essentiel de nos souffrances venait du passé que l'on rumine et du futur que l'on redoute ? Eckhart Tolle nous apprend à revenir ici et maintenant, là où la vie se passe vraiment.

Un guide d'éveil spirituel vendu à des millions d'exemplaires, à lire doucement avant la nouvelle année 🤍 Faites glisser pour lire la page 👉

📚 Aussi dans notre pack Nouveau départ, à prix réduit""",
 "#iRead #ireadma #LePouvoirDuMomentPresent #EckhartTolle #Spiritualite #DeveloppementPersonnel #LivreMaroc #Bookstagram")
sphoto(d29,"18:30",4,"Tales from the Cafe",ph("Tales from the Cafe","tales-from-the-cafe-aesthetic-2.jpg"),"en",ev=True)

# ---------------- Mercredi 30 ----------------
sphoto(d30,"10:00",1,"الأيام التي ستأتي",ph("الأيام التي ستأتي","al-ayyam-allati-sata-ti-aesthetic-4.jpg"),"ar")
sext(d30,2,"La Chute","Albert Camus",C("la-chute"),ph("La Chute","lachute-page-4.jpg"),[0.12,0.31,0.92,0.577],"fr")
scoeur(d30,3,C("candide"),"Candide","Voltaire","« Il faut cultiver notre jardin » : le conte philosophique le plus drôle de Voltaire.","fr")
book(d30,"16:30","layla","Layla","en",ph("Layla","layla-aesthetic-6.jpg"),
 [(ph("Layla","layla-page-1.jpg"),[0,0.418,0.81,0.905])],
 """🕯️ Layla – Colleen Hoover

Leeds almost lost Layla once. To save their love, he takes her back to the bed and breakfast where they met… but strange things start happening in the house, and Layla isn't quite herself anymore.

A paranormal love story with that Colleen Hoover twist you never see coming 👻 Swipe to read the page 👉

📚 Also in our Colleen Hoover pack (discounted pack price)""",
 "#iRead #ireadma #Layla #ColleenHoover #BookTok #ParanormalRomance #BooksMorocco #Bookstagram")
sphoto(d30,"18:30",4,"The Deal",ph("The Deal","the-deal-aesthetic-3.jpg"),"en",ev=True)

# ---------------- Jeudi 31 ----------------
sphoto(d31,"10:00",1,"مملكة الأشرار",ph("مملكة الأشرار","mamlakat-al-ashrar-aesthetic-2.jpg"),"ar")
book(d31,"12:00","how-to-talk-to-anyone","How to Talk to Anyone","en",ph("How to Talk to Anyone","how-to-talk-to-anyone-aesthetic-1.jpg"),
 [(ph("How to Talk to Anyone","how-to-talk-to-anyone-page-1.jpg"),None),(ph("How to Talk to Anyone","how-to-talk-to-anyone-page-4.jpg"),None)],
 """💬 How to Talk to Anyone – Leil Lowndes

92 little tricks for big success in relationships: the flooding smile, epoxy eyes, the parrot… Simple techniques to make a great first impression, keep any conversation going and be remembered.

Perfect for all those New Year's Eve conversations 🥂 Swipe to try technique 1 👉

📚 Also in our People Skills pack (discounted pack price)""",
 "#iRead #ireadma #HowToTalkToAnyone #LeilLowndes #Communication #SelfImprovement #BooksMorocco #Bookstagram")
sext(d31,2,"الليالي البيضاء","دوستويفسكي",C("al-layali-al-bayda"),ph("الليالي البيضاء","al-layali-al-bayda-page-3.jpg"),[0,0.012,1,1],"ar")
sduel(d31,3,C("que-serais-je-sans-toi"),C("sept-ans-apres"),"Que serais-je sans toi ? ou 7 ans après… ?","Deux Musso pour finir l'année. Votre choix ?","fr")
sphoto(d31,"18:30",4,"King of Wrath",ph("King of Wrath","king-of-wrath-aesthetic-1.jpg"),"en",ev=True)
pack(d31,"21:25","rire-et-rougir","Rire & rougir","en",ph("PACK Rire & rougir","rire-et-rougir-kie-pack-hf-1.jpg"),
 """😂❤️ PACK · Rire & rougir

The Unhoneymooners · Fix Her Up

Olive and Ethan, sworn enemies stuck on the same free honeymoon in Maui… and Georgie, who decides to fix up her life (and Travis Ford's reputation) in a small-town fake relationship. Two rom-coms full of banter, laughs and swoony moments.

The perfect duo to start the new year with a smile 🥂

📚 Both books together at a discounted pack price""",
 "#iRead #ireadma #TheUnhoneymooners #ChristinaLauren #FixHerUp #TessaBailey #RomCom #Bookstagram")

# ---------------- Vendredi 01 ----------------
sphoto(d01,"10:00",1,"عدّاء الطائرة الورقية",ph("عدّاء الطائرة الورقية","adda-al-taira-al-waraqiya-aesthetic-1.jpg"),"ar")
book(d01,"12:00","the-laws-of-human-nature","The Laws of Human Nature","en",ph("The Laws of Human Nature","the-laws-of-human-nature-robert-greene-aesthetic-1.jpg"),
 [(ph("The Laws of Human Nature","the-laws-of-human-nature-robert-greene-page-1.jpg"),[0.15,0.11,0.9,0.56])],
 """🧩 The Laws of Human Nature – Robert Greene

Why do people act the way they do? From the author of The 48 Laws of Power: 18 laws to decode the people around you (and yourself), master your emotions, see through masks and stay calm when others lose control.

Law 1 for the first day of the year: master your emotional self 🔥 Swipe to read the page 👉""",
 "#iRead #ireadma #TheLawsOfHumanNature #RobertGreene #Psychology #SelfMastery #BooksMorocco #Bookstagram")
sext(d01,2,"The 48 Laws of Power","Robert Greene",C("the-48-laws-of-power"),ph("The 48 Laws of Power","48-laws-page-6.jpg"),[0,0.15,1,0.88],"en")
sduel(d01,3,C("pour-l-amour-d-elena"),C("le-sel-de-tous-les-oublis"),"Pour l'amour d'Elena ou Le Sel de tous les oublis ?","Deux romans de Yasmina Khadra pour la nouvelle année. Lequel ?","fr")
sphoto(d01,"18:30",4,"Anatomy: A Love Story",ph("Anatomy: A Love Story","anatomy-a-love-story-aesthetic-1.jpg"),"en",ev=True)

# ---------------- Samedi 02 ----------------
sphoto(d02,"10:00",1,"فاستجبنا له",ph("فاستجبنا له","fastajabna-lah-aesthetic-2.jpg"),"ar")
pack(d02,"12:00","heal-and-breathe","Heal & Breathe","en",ph("PACK Heal & Breathe","heal-and-breathe-kie-pack-hf-1.jpg"),
 """🌿 PACK · Heal & Breathe

This Is How You Heal · Don't F*cking Panic · Healing Is the New High

Brianna Wiest on letting go and rebuilding yourself, Kelsey Darragh's honest guide to anxiety and panic attacks, and Vex King's gentle path out of emotional turmoil. Three books to start the year lighter, calmer and kinder to yourself 🤍

📚 The 3 books together at a discounted pack price""",
 "#iRead #ireadma #ThisIsHowYouHeal #BriannaWiest #VexKing #Healing #SelfCare #Bookstagram")
sext(d02,2,"إلى المنكسرة قلوبهم","أدهم شرقاوي",C("ila-al-munkasira-qulubuhum"),ph("إلى المنكسرة قلوبهم","ila-al-munkasira-qulubuhum-page-2.jpg"),None,"ar")
scoeur(d02,3,C("le-dernier-ami"),"Le Dernier Ami","Tahar Ben Jelloun","Tanger, deux amis inséparables, et le secret qui va tout changer.","fr")
sphoto(d02,"18:30",4,"Yellowface",ph("Yellowface","yellowface-aesthetic-2.jpg"),"en",ev=True)

P.sort(key=lambda x:x["publish_at"])
json.dump(P,open("plan.json","w"),ensure_ascii=False,indent=1)
print(len(P))
