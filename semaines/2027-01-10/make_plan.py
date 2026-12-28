# Génère plan.json de la semaine du 10 au 16/01/2027 (agent contenu, 28/12/2026)
import json, os
D = os.path.dirname(os.path.abspath(__file__))
CTA = {"fr": "👉 Commandez dès maintenant via DM, WhatsApp ou sur www.iread.ma ✅",
       "en": "👉 Order now via DM, WhatsApp or on www.iread.ma ✅",
       "ar": "👉 اطلبه الآن عبر الرسائل الخاصة أو واتساب أو من موقعنا www.iread.ma ✅",
       "arp": "👉 اطلبها الآن عبر الرسائل الخاصة أو واتساب أو من موقعنا www.iread.ma ✅"}
LIV = {"fr": "🚚 Livraison gratuite dès 3 livres · Paiement à la livraison",
       "en": "🚚 Free delivery from 3 books · Cash on delivery",
       "ar": "🚚 توصيل مجاني ابتداءً من 3 كتب · الدفع عند الاستلام"}
PACKL = {"fr": "💸 Prix réduit en pack · Livraison gratuite dès 3 livres · Paiement à la livraison",
         "en": "💸 Discounted as a pack · Free delivery from 3 books · Cash on delivery",
         "ar": "💸 ثمن مخفض في الباقة · توصيل مجاني ابتداءً من 3 كتب · الدفع عند الاستلام"}
def cap(lang, body, tags, pack=False):
    c = CTA["arp"] if (lang == "ar" and pack) else CTA[lang]
    return f"{body}\n\n{(PACKL if pack else LIV)[lang]}\n\n{tags}\n\n{c}"
plan = []
def T(day, hm): return f"2027-01-{day:02d}T{hm}:00+00:00"
def book(day, hm, slug, title, lang, photo, pages, body, tags, cy=0.5):
    slides = [{"fn": "post_photo", "args": {"photo_path": photo, "cy": cy}}]
    for p, box in pages:
        slides.append({"fn": "post_page", "args": {"page_path": p, "box": box}})
    plan.append({"id": f"post-2027-01-{day:02d}-{slug}", "kind": "carousel", "publish_at": T(day, hm), "title": title,
                 "caption": cap(lang, body, tags), "slides": slides})
def packpost(day, hm, slug, title, lang, photo, body, tags, cy=0.5):
    plan.append({"id": f"post-2027-01-{day:02d}-pack-{slug}", "kind": "post", "publish_at": T(day, hm), "title": f"Pack · {title}",
                 "caption": cap(lang, body, tags, pack=True), "slides": [{"fn": "post_photo", "args": {"photo_path": photo, "cy": cy}}]})
def story(day, n, hm, title, fn, args):
    plan.append({"id": f"story-2027-01-{day:02d}-{n}", "kind": "story", "publish_at": T(day, hm), "title": title, "slides": [{"fn": fn, "args": args}]})
K = {"fr": ("Lecture du jour", "Disponible sur iread.ma"), "en": ("Read of the day", "Available on iread.ma"), "ar": ("قراءة اليوم", "متوفر على iread.ma")}
K2 = {"fr": ("Lecture du soir", "Disponible sur iread.ma"), "en": ("Tonight's read", "Available on iread.ma"), "ar": ("قراءة الليلة", "متوفر على iread.ma")}
def sphoto(day, n, hm, title, lang, photo, evening=False):
    k, c = (K2 if evening else K)[lang]
    story(day, n, hm, title, "story_photo", {"photo_path": photo, "title": title, "kicker": k, "cta": c, "lang": lang})
EX = {"fr": ("Extrait", "Commande en DM"), "en": ("Excerpt", "Order via DM"), "ar": ("مقتطف", "اطلبه عبر الرسائل")}
def sextract(day, title, author, lang, cover, page, box):
    k, c = EX[lang]
    pre = {"fr": "Extrait", "en": "Extrait", "ar": "مقتطف"}[lang]
    story(day, 2, "14:00", f"{pre} · {title}", "story_extract_full", {"cover_path": cover, "page_path": page, "title": title, "author": author, "kicker": k, "cta": c, "lang": lang, "box": box})
PK = {"fr": ("Pack", "Commande en DM ou sur iread.ma"), "en": ("Pack", "Order via DM or on iread.ma"), "ar": ("باقة", "اطلب عبر الرسائل أو على iread.ma")}
def spack(day, n, hm, title, sub, lang, slugs, dark=True):
    k, c = PK[lang]
    story(day, n, hm, f"Pack · {title}", "story_pack", {"cover_paths": [f"couvertures/{s}.jpg" for s in slugs], "title": title, "sub": sub, "lang": lang, "dark": dark, "kicker": k, "cta": c})
DU = {"fr": ("A ou B ?", "Réponds en message"), "en": ("A or B?", "Reply in DM"), "ar": ("أيّهما تختار؟", "أجب في الرسائل")}
def sduel(day, a, b, q, sub, lang):
    k, c = DU[lang]
    story(day, 3, "15:45", q, "story_duel", {"cover_a": f"couvertures/{a}.jpg", "cover_b": f"couvertures/{b}.jpg", "question": q, "sub": sub, "cta": c, "kicker": k, "lang": lang})
CC = {"fr": ("Coup de cœur", "Commande en DM"), "en": ("Staff pick", "Order via DM"), "ar": ("اختيارنا", "اطلبه عبر الرسائل")}
def scover(day, slug, title, author, tag, lang):
    k, c = CC[lang]
    pre = {"fr": "Coup de cœur", "en": "Staff pick", "ar": "اختيارنا"}[lang]
    story(day, 3, "15:45", f"{pre} · {title}", "story_cover_full", {"cover_path": f"couvertures/{slug}.jpg", "title": title, "author": author, "tagline": tag, "kicker": k, "cta": c, "lang": lang})

# ───────── Dimanche 10/01 ─────────
d = 10
sphoto(d, 1, "10:00", "لج", "ar", "photos/لج (ملحمة البحور السبعة 1)/lujj-aesthetic-1.jpg")
spack(d, "pk1", "11:15", "التعافي النفسي", "ثلاثة كتب لفهم الجروح النفسية والتعافي منها", "ar", ["jismuka-yatadhakkar-kull-shay", "al-jallad-tahta-jildi", "abi-alladhi-akrah"], dark=False)
book(d, "12:00", "start-with-why", "Start With Why", "en", "photos/Start With Why/start-with-why-aesthetic-3.jpg",
     [("photos/Start With Why/start-with-why-page-3.jpg", [0, 0, 1, 1]), ("photos/Start With Why/start-with-why-page-1.jpg", [0, 0, 1, 1])],
     "🔥 Start With Why – Simon Sinek\n\nWhy do some people and companies inspire loyalty while others are forgotten? Simon Sinek's answer changed how millions of leaders, founders and creators think: people don't buy what you do, they buy why you do it.\n\nNew year, new projects? Start here. Swipe to read two pages from the book 👉",
     "#iRead #ireadma #StartWithWhy #SimonSinek #Leadership #Entrepreneur #BooksMorocco #Bookstagram")
spack(d, "pk2", "13:15", "Self-Discipline", "Brian Tracy, Robin Sharma & Duke Robinson: routine, focus and confidence", "en", ["no-excuses", "the-5am-club", "too-nice-for-your-own-good"])
sextract(d, "Man's Search for Meaning", "Viktor E. Frankl", "en", "couvertures/mans-search-for-meaning.jpg", "photos/Man's Search for Meaning/mans-search-for-meaning-page-1-redresse.jpg", [0.08, 0.125, 0.95, 0.648])
scover(d, "comment-je-vois-le-monde", "Comment je vois le monde", "Albert Einstein", "La science, la paix, la liberté : Einstein raconte sa vision du monde.", "fr")
book(d, "16:30", "alf-shams-satia", "ألف شمس ساطعة", "ar", "photos/ألف شمس ساطعة/alf-shams-satia-aesthetic-1.jpg",
     [("photos/ألف شمس ساطعة/alf-shams-satia-page-2.jpg", [0.02, 0.0, 0.9, 0.64])],
     "☀️ ألف شمس ساطعة – خالد حسيني\n\nمريم وليلى، امرأتان من جيلين مختلفين، جمعتهما الحرب في بيت واحد في كابول. رواية عن الصبر والصداقة والأمومة، وعن قوة المرأة حين يضيق العالم من حولها. من كاتب «عدّاء الطائرة الورقية».\n\n« مثل إبرة البوصلة التي تشير إلى الشمال… » اسحب لقراءة الصفحة 👈",
     "#iRead #ireadma #ألف_شمس_ساطعة #خالد_حسيني #روايات_مترجمة #كتب_عربية #كتب_المغرب #قراءة")
sphoto(d, 4, "18:30", "Powerless", "en", "photos/Powerless/powerless-lauren-roberts-aesthetic-1.jpg", evening=True)
packpost(d, "21:25", "marc-levy", "Marc Levy", "fr", "photos/PACK Marc Levy/marc-levy-kie-pack-hf-1.jpg",
         "🍂 Pack Marc Levy\n\nQuatre romans de Marc Levy réunis : Elle & lui, Si c'était à refaire, L'étrange voyage de Monsieur Daldry et Noa. Des histoires d'amour, de hasard et de seconde chance, de Paris à New York et Istanbul. Parfait pour les soirées d'hiver sous un plaid.",
         "#iRead #ireadma #MarcLevy #RomanFrançais #PackLivres #LectureDuSoir #LivresMaroc #Bookstagram")

# ───────── Lundi 11/01 ─────────
d = 11
sphoto(d, 1, "10:00", "L'Art subtil de s'en foutre", "fr", "photos/L'Art subtil de s'en foutre/l-art-subtil-de-s-en-foutre-aesthetic-1.jpg")
spack(d, "pk1", "11:15", "Nuits blanches garanties", "Trois thrillers impossibles à lâcher avant la dernière page", "fr", ["le-roi-du-silence", "l-enfant-aux-cailloux", "la-voisine-sans-histoire"])
book(d, "12:00", "al-ayyam-allati-sata-ti", "الأيام التي ستأتي", "ar", "photos/الأيام التي ستأتي/al-ayyam-allati-sata-ti-aesthetic-5.jpg",
     [("photos/الأيام التي ستأتي/al-ayyam-allati-sata-ti-page-1.jpg", [0.08, 0.0, 1, 1])],
     "🌷 الأيام التي ستأتي – ميليسا دا كوستا\n\nرواية دافئة عن البدايات الجديدة، عن الخسارة وعن الحياة التي تستمر رغم كل شيء. «لا شيء ثابت أو أبدي، كل شيء يتلاشى أو يتغير».\n\nصفحة تهدئ القلب في بداية الأسبوع، اسحب لقراءتها 👈",
     "#iRead #ireadma #الأيام_التي_ستأتي #ميليسا_دا_كوستا #روايات_مترجمة #كتب_عربية #كتب_المغرب #قراءة")
spack(d, "pk2", "13:15", "نجيب محفوظ", "ملحمة الحرافيش وأولاد حارتنا لصاحب نوبل", "ar", ["malhamat-al-harafish", "awlad-haratina"], dark=False)
sextract(d, "صاحب الظل الطويل", "جين ويبستر", "ar", "couvertures/sahib-al-zill-al-tawil.jpg", "photos/صاحب الظل الطويل/sahib-al-zill-al-tawil-page-1.jpg", [0.05, 0.345, 0.99, 0.585])
sduel(d, "zill-al-rih", "lubat-al-malak", "ظل الريح أم لعبة الملاك؟", "روايتان لكارلوس زافون في برشلونة الغامضة. بأيّهما تبدأ؟", "ar")
book(d, "16:30", "the-cruel-prince", "The Cruel Prince", "en", "photos/The Cruel Prince/the-cruel-prince-aesthetic-1.jpg",
     [("photos/The Cruel Prince/the-cruel-prince-page-1.jpg", [0.02, 0.19, 0.98, 0.99])],
     "👑 The Cruel Prince – Holly Black\n\nJude was seven when her parents were murdered and she was stolen away to the High Court of Faerie. Ten years later, she wants to belong… even if it means crossing the cruelest prince of all, Cardan. The first book of the Folk of the Air trilogy.\n\nA faerie feast, a dangerous prince, honey on her tongue: swipe to read the page 👉",
     "#iRead #ireadma #TheCruelPrince #HollyBlack #Romantasy #FantasyBooks #BooksMorocco #Bookstagram")
sphoto(d, 4, "18:30", "أزمة رجولة", "ar", "photos/أزمة رجولة/azmat-rujula-aesthetic-1.jpg", evening=True)
packpost(d, "21:25", "culpables-1-3", "Culpables – Tomes 1 à 3", "en", "photos/PACK Culpables – Tomes 1 à 3/culpables-1-3-kie-pack-hf-1.jpg",
         "🌅 Culpables – My Fault, Your Fault & Our Fault\n\nNoah and Nick: stepsiblings, sworn enemies… and the love story that took over BookTok and the screen. Mercedes Ron's complete trilogy in one pack, so you never have to wait for the next one.",
         "#iRead #ireadma #Culpables #MyFault #MercedesRon #RomanceBooks #BooksMorocco #Bookstagram")

# ───────── Mardi 12/01 ─────────
d = 12
sphoto(d, 1, "10:00", "أول مرة أتدبر القرآن", "ar", "photos/أول مرة أتدبر القرآن/awwal-marra-atadabbar-aesthetic-2.jpg")
spack(d, "pk1", "11:15", "Shatter Me", "Tahereh Mafi's cult saga, books 1 to 6", "en", ["shatter-me", "unravel-me", "ignite-me", "restore-me", "defy-me", "imagine-me"])
book(d, "12:00", "talk-like-ted", "Talk Like TED", "en", "photos/Talk Like TED/talk-like-ted-aesthetic-1.jpg",
     [("photos/Talk Like TED/talk-like-ted-page-4.jpg", [0, 0, 1, 1]), ("photos/Talk Like TED/talk-like-ted-page-6.jpg", [0, 0, 1, 1])],
     "🎤 Talk Like TED – Carmine Gallo\n\nThe 9 public speaking secrets of the world's top minds, drawn from hundreds of TED talks: tell stories, teach something new, make it memorable. For students, founders and anyone who has ever been afraid of a microphone.\n\n\"Your brain never stops growing\": swipe to read the pages 👉",
     "#iRead #ireadma #TalkLikeTED #CarmineGallo #PublicSpeaking #SelfImprovement #BooksMorocco #Bookstagram")
spack(d, "pk2", "13:15", "ابدأ من جديد", "أربعة كتب كلاسيكية في تطوير الذات", "ar", ["al-adat-al-sabaa-lil-nas", "quwwat-aqlak-al-batin", "quwwat-al-tafkir-al-ijabi", "al-sirr-rhonda-byrne"], dark=False)
sextract(d, "The Song of Achilles", "Madeline Miller", "en", "couvertures/the-song-of-achilles.jpg", "photos/The Song of Achilles/the-song-of-achilles-page-2.jpg", [0.03, 0.08, 0.92, 0.80])
scover(d, "kafka-ala-al-shati", "كافكا على الشاطئ", "هاروكي موراكامي", "فتى يهرب من بيته، ورجل عجوز يكلّم القطط… رواية لا تُنسى", "ar")
book(d, "16:30", "tales-from-the-cafe", "Tales from the Cafe", "en", "photos/Tales from the Cafe/tales-from-the-cafe-aesthetic-3.jpg",
     [("photos/Tales from the Cafe/tales-from-the-cafe-page-2.jpg", [0.03, 0, 0.97, 1])],
     "☕ Tales from the Cafe – Toshikazu Kawaguchi\n\nIn a small Tokyo café, one chair lets you travel back in time… as long as you return before your coffee gets cold. Four new visitors, four reunions, and a lot of quiet hope. Book 2 of the Before the Coffee Gets Cold series.\n\n\"Drink the coffee before it gets cold.\" Swipe to read the page 👉",
     "#iRead #ireadma #TalesFromTheCafe #BeforeTheCoffeeGetsCold #ToshikazuKawaguchi #JapaneseFiction #BooksMorocco #Bookstagram")
sphoto(d, 4, "18:30", "Part of Your World", "en", "photos/Part of Your World/part-of-your-world-aesthetic-2.jpg", evening=True)
packpost(d, "21:25", "thrillers-psy-ar", "Thrillers psychologiques (arabe)", "ar", "photos/PACK Thrillers psychologiques (arabe)/thrillers-psy-ar-kie-pack-hf-1.jpg",
         "🌧️ باقة الإثارة النفسية\n\nالخادمة لفريدا ماكفادن، المريضة الصامتة لأليكس ميكايليديس، ومتلازمة فريجولي لمنال معشي: ثلاث روايات من النوع الذي لا تستطيع تركه قبل الصفحة الأخيرة. جديدنا لعشاق التشويق.",
         "#iRead #ireadma #الخادمة #المريضة_الصامتة #متلازمة_فريجولي #روايات_إثارة #كتب_المغرب #باقة_كتب")

# ───────── Mercredi 13/01 ─────────
d = 13
sphoto(d, 1, "10:00", "The First 90 Days", "en", "photos/The First 90 Days/the-first-90-days-aesthetic-1.jpg")
spack(d, "pk1", "11:15", "Dose de bonne humeur", "Trois romans feel-good de Raphaëlle Giordano", "fr", ["le-bazar-du-zebre-a-pois", "cupidon-a-des-ailes-en-carton", "le-spleen-du-pop-corn"], dark=False)
book(d, "12:00", "la-librairie-de-teheran", "La Librairie de Téhéran", "fr", "photos/La Librairie de Téhéran/la-librairie-de-teheran-aesthetic-5.jpg",
     [("photos/La Librairie de Téhéran/la-librairie-de-teheran-page-1.jpg", [0.14, 0.44, 0.93, 0.745])],
     "📚 La Librairie de Téhéran – Marjan Kamali\n\nTéhéran, 1953. Dans une petite librairie, Roya rencontre Bahman, un jeune idéaliste. Ils se promettent tout, puis l'Histoire les sépare… pendant soixante ans. Une histoire d'amour aux deux parfums, l'Iran et l'Amérique.\n\nUn poème de Rûmî sur la première page d'un carnet : lisez la suite en glissant 👉",
     "#iRead #ireadma #LaLibrairieDeTeheran #MarjanKamali #RomanDAmour #LectureDuSoir #LivresMaroc #Bookstagram")
spack(d, "pk2", "13:15", "Dostoevsky", "The Double and Poor Folk: the early Dostoevsky", "en", ["the-double", "poor-folk"])
sextract(d, "For One More Day", "Mitch Albom", "en", "couvertures/for-one-more-day.jpg", "photos/For One More Day/for-one-more-day-page-3.jpg", [0.27, 0.26, 1, 0.8])
sduel(d, "les-amants-de-casablanca", "samarcande", "Les amants de Casablanca ou Samarcande ?", "Ben Jelloun ou Maalouf : lequel ouvrez-vous ce soir ?", "fr")
book(d, "16:30", "yours-truly", "Yours Truly", "en", "photos/Yours Truly/yours-truly-aesthetic-1.jpg",
     [("photos/Yours Truly/yours-truly-page-1.jpg", [0.03, 0.43, 0.97, 1])],
     "💌 Yours Truly – Abby Jimenez\n\nDr. Briana Ortiz's life is falling apart, and the new doctor at the hospital is not helping. Then he writes her a letter… A funny, tender, swoony romance about letting someone love all the broken pieces.\n\n\"We are a mosaic.\" Swipe to read the page 👉",
     "#iRead #ireadma #YoursTruly #AbbyJimenez #RomanceBooks #RomCom #BooksMorocco #Bookstagram")
sphoto(d, 4, "18:30", "قواعد جارتين", "ar", "photos/قواعد جارتين/qawaid-jartin-aesthetic-2.jpg", evening=True)
packpost(d, "21:25", "kingdom-of-the-wicked-ar", "Trilogie Kingdom of the Wicked", "ar", "photos/PACK Trilogie Kingdom of the Wicked/kingdom-of-the-wicked-ar-kie-pack-hf-1.jpg",
         "🥀 ثلاثية مملكة الأشرار – كيري مانيسكالكو\n\nمملكة الأشرار، مملكة الملعونين ومملكة المرعبين: إميليا تبحث عن قاتل أختها، فتعقد صفقة مع أمير من أمراء الجحيم… فانتازيا مظلمة ورومانسية تحبس الأنفاس، الثلاثية كاملة في باقة واحدة.",
         "#iRead #ireadma #مملكة_الأشرار #كيري_مانيسكالكو #روايات_فانتازيا #روايات_مترجمة #كتب_المغرب #باقة_كتب")

# ───────── Jeudi 14/01 ─────────
d = 14
sphoto(d, 1, "10:00", "Le Roi du silence", "fr", "photos/Le Roi du silence/le-roi-du-silence-kie-aesthetic-1.jpg")
spack(d, "pk1", "11:15", "روبرت غرين", "القوة، الإتقان، الطبيعة البشرية والاستراتيجية", "ar", ["qawaid-al-satwa", "qawanin-al-tabia-al-bashariya", "al-itqan", "33-istratijiya-lil-harb"])
book(d, "12:00", "alaqat-khatira", "علاقات خطرة", "ar", "photos/علاقات خطرة/alaqat-khatira-aesthetic-1.jpg",
     [("photos/علاقات خطرة/alaqat-khatira-page-1.jpg", [0, 0, 1, 0.52])],
     "🌿 علاقات خطرة – د. محمد طه\n\nكيف نعرف أن علاقة ما تؤذينا؟ لماذا نتعلق بمن يستنزفنا؟ يشرح الطبيب النفسي محمد طه بلغة قريبة وبسيطة أنواع العلاقات المؤذية، وكيف نحمي أنفسنا ونبني علاقات صحية.\n\n« ما ينفعش يكون أي حد هو المصدر الوحيد لكل حاجة » اسحب لقراءة الصفحة 👈",
     "#iRead #ireadma #علاقات_خطرة #محمد_طه #علم_النفس #تطوير_الذات #كتب_المغرب #كتب_عربية")
spack(d, "pk2", "13:15", "Startup Starter Kit", "Launch, sell and find your first customers", "en", ["zero-to-one", "the-lean-startup", "start-with-why", "100m-leads"])
sextract(d, "The Way I Used to Be", "Amber Smith", "en", "couvertures/the-way-i-used-to-be.jpg", "photos/The Way I Used to Be/the-way-i-used-to-be-page-2.jpg", [0.02, 0, 0.925, 1])
scover(d, "l-age-de-la-connaissance", "L'Âge de la connaissance", "Idriss Aberkane", "Et si la connaissance était la ressource la plus précieuse du siècle ?", "fr")
book(d, "16:30", "the-stranger", "The Stranger", "en", "photos/The Stranger/the-stranger-aesthetic-2.jpg",
     [("photos/The Stranger/the-stranger-page-1.jpg", [0, 0, 1, 1])],
     "☀️ The Stranger – Albert Camus\n\n\"Maman died today. Or yesterday maybe, I don't know.\" Meursault doesn't cry at his mother's funeral, and a few weeks later, under a blinding Algerian sun, everything changes. A short, haunting classic that still asks the biggest questions.\n\nSwipe to read the page 👉",
     "#iRead #ireadma #TheStranger #AlbertCamus #ClassicBooks #Philosophy #BooksMorocco #Bookstagram")
sphoto(d, 4, "18:30", "Harry Potter and the Cursed Child", "en", "photos/Harry Potter and the Cursed Child/harry-potter-cursed-child-aesthetic-1.jpg", evening=True)
packpost(d, "21:25", "femme-de-menage", "La Femme de ménage", "fr", "photos/PACK La Femme de ménage/femme-de-menage-kie-pack-2.jpg",
         "🗝️ Pack La Femme de ménage – Freida McFadden\n\nLa Femme de ménage, Les Secrets de la femme de ménage et La Femme de ménage voit tout : la trilogie qui a rendu des millions de lecteurs accros. Millie voit tout, entend tout… et ne dit rien. Trois tomes, trois nuits blanches.",
         "#iRead #ireadma #LaFemmeDeMenage #FreidaMcFadden #Thriller #PackLivres #LivresMaroc #Bookstagram")

# ───────── Vendredi 15/01 ─────────
d = 15
sphoto(d, 1, "10:00", "الزمهرير", "ar", "photos/الزمهرير/al-zamharir-aesthetic-3.jpg")
spack(d, "pk1", "11:15", "Musso Addict", "Six romans de Guillaume Musso, entre suspense, amour et destin", "fr", ["un-appartement-a-paris", "sept-ans-apres", "la-fille-de-papier", "que-serais-je-sans-toi", "je-reviens-te-chercher", "sauve-moi"])
book(d, "12:00", "the-magic-of-thinking-big", "The Magic of Thinking Big", "en", "photos/The Magic of Thinking Big/the-magic-of-thinking-big-aesthetic-1.jpg",
     [("photos/The Magic of Thinking Big/the-magic-of-thinking-big-page-1.jpg", [0.05, 0.02, 0.99, 0.93])],
     "🚀 The Magic of Thinking Big – David J. Schwartz\n\nMore than 6 million readers have used this classic to change the way they think about success: believe you can succeed, cure yourself of excuses, think big about your goals. Simple, practical, and still powerful.\n\nChapter 1, \"Believe you can succeed and you will\": swipe to read it 👉",
     "#iRead #ireadma #TheMagicOfThinkingBig #DavidSchwartz #Mindset #SelfImprovement #BooksMorocco #Bookstagram")
spack(d, "pk2", "13:15", "Into Darkness", "Lights Out and Game On by Navessa Allen (18+)", "en", ["lights-out", "game-on"])
sextract(d, "The Body Keeps the Score", "Bessel van der Kolk", "en", "couvertures/the-body-keeps-the-score.jpg", "photos/The Body Keeps the Score/the-body-keeps-the-score-page-1.jpg", [0, 0.19, 1, 0.995])
sduel(d, "heartless-marissa-meyer", "the-house-saphir", "Heartless or The House Saphir?", "Two dark fairy tales by Marissa Meyer. Which one tonight?", "en")
book(d, "16:30", "the-wicked-king", "The Wicked King", "en", "photos/The Wicked King/wicked-king-aesthetic-6.jpg",
     [("photos/The Wicked King/wicked-king-page-1.jpg", [0, 0.135, 1, 0.995])],
     "🗡️ The Wicked King – Holly Black\n\nJude has bound the wicked king Cardan to her for a year and a day. Now she has to keep the throne… and her heart. Book 2 of the Folk of the Air, more twists, more scheming, more Cardan.\n\nSwipe to read the page 👉",
     "#iRead #ireadma #TheWickedKing #HollyBlack #Romantasy #FantasyBooks #BooksMorocco #Bookstagram")
sphoto(d, 4, "18:30", "The Double", "en", "photos/The Double/the-double-kie-aesthetic-1.jpg", evening=True)
packpost(d, "21:25", "sira-ar", "Sur les pas du Prophète", "ar", "photos/PACK Sur les pas du Prophète/sira-ar-kie-pack-hf-1.jpg",
         "🌙 باقة على خطى النبي ﷺ\n\nعلى منهاج النبوة، السلام عليك يا صاحبي، عندما التقيت عمر بن الخطاب لأدهم شرقاوي، ومدرسة محمد ﷺ لجهاد الترباني: أربعة كتب تقرّبك من السيرة ومن الصحابة بأسلوب قصصي جميل. جمعة مباركة.",
         "#iRead #ireadma #السيرة_النبوية #أدهم_شرقاوي #مدرسة_محمد #كتب_إسلامية #كتب_المغرب #باقة_كتب")

# ───────── Samedi 16/01 ─────────
d = 16
sphoto(d, 1, "10:00", "Blue Lock – Tome 1", "fr", "photos/Blue Lock – Tome 1/blue-lock-1-aesthetic-1.jpg")
spack(d, "pk1", "11:15", "If Love", "Ana Huang's complete If Love series, books 1 to 4", "en", ["if-we-ever-meet-again", "if-the-sun-never-sets", "if-love-had-a-price", "if-we-were-perfect"])
book(d, "12:00", "it-happened-one-summer", "It Happened One Summer", "en", "photos/It Happened One Summer/it-happened-one-summer-aesthetic-4.jpg",
     [("photos/It Happened One Summer/it-happened-one-summer-page-3.jpg", [0.06, 0, 0.95, 1])],
     "🌊 It Happened One Summer – Tessa Bailey\n\nLA party girl Piper is exiled to a tiny fishing town… where a grumpy sea captain named Brendan wants nothing to do with her. Sun, sea, banter and a slow burn that will warm up your winter.\n\nSwipe to read the page 👉",
     "#iRead #ireadma #ItHappenedOneSummer #TessaBailey #RomCom #RomanceBooks #BooksMorocco #Bookstagram")
spack(d, "pk2", "13:15", "أنا هي الحرب", "العرش الأسود ومملكة الكوابيس والضباب", "ar", ["al-arsh-al-aswad", "mamlakat-al-kawabis"])
sextract(d, "Shadow and Bone", "Leigh Bardugo", "en", "couvertures/shadow-and-bone.jpg", "photos/Shadow and Bone/shadow-and-bone-page-1.jpg", [0.05, 0.245, 1, 0.805])
scover(d, "awlad-haratina", "أولاد حارتنا", "نجيب محفوظ", "الرواية التي أثارت الجدل، من صاحب جائزة نوبل", "ar")
book(d, "16:30", "no-longer-human", "No Longer Human", "en", "photos/No Longer Human/no-longer-human-aesthetic-1-4x5.jpg",
     [("photos/No Longer Human/no-longer-human-page-2.jpg", [0, 0, 1, 1])],
     "🖤 No Longer Human – Osamu Dazai\n\nThe confessions of Ōba Yōzō, a man who hides behind a clown's mask because he cannot understand other people. One of the most-read novels in Japan, short, raw and unforgettable.\n\nSwipe to read the page 👉",
     "#iRead #ireadma #NoLongerHuman #OsamuDazai #JapaneseLiterature #ClassicBooks #BooksMorocco #Bookstagram")
sphoto(d, 4, "18:30", "قنديشة", "ar", "photos/قنديشة: اللعنة المدفونة/qandisha-kie-aesthetic-1.jpg", evening=True)
packpost(d, "21:25", "al-hamdan-box", "أحمد آل حمدان", "ar", "photos/PACK أحمد آل حمدان/al-hamdan-box-kie-pack-hf-2.jpg",
         "📖 باقة أحمد آل حمدان\n\nأبابيل، السجيل وآرسس: ثلاث روايات من عالم أحمد آل حمدان، بين الحب والفانتازيا والمغامرة. جديدنا لعشاق «سلسلة الطين والنار»، الكتب الثلاثة معًا في باقة واحدة.",
         "#iRead #ireadma #أحمد_آل_حمدان #أبابيل #السجيل #آرسس #كتب_المغرب #باقة_كتب")

plan.sort(key=lambda x: x["publish_at"])
json.dump(plan, open(os.path.join(D, "plan.json"), "w"), ensure_ascii=False, indent=1)
print(len(plan), "items")
