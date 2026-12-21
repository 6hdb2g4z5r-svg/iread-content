"""Contrôle 1 bis du 21/12 : visuels refaits au même chemin (id et heure inchangés)."""
import sys, os; sys.dont_write_bytecode = True
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0,R+'/pipeline')
import design as D
L=R+'/library/'; ph=L+'photos/'
D.post_page(ph+'A Promised Land/a-promised-land-page-2.jpg',R+'/posts/2026-12-23-a-promised-land/2.jpg',box=[0,0,1,1])
D.post_page(ph+'The Art of Spending Money/the-art-of-spending-money-page-2.jpg',R+'/posts/2026-12-28-the-art-of-spending-money/2.jpg',box=[0,0.383,1,0.807])
D.story_extract_full(L+'couvertures/never-lie.jpg',ph+'Never Lie/never-lie-page-3.jpg','Never Lie','Freida McFadden',R+'/stories/2026-12-22-2.jpg',box=[0,0.06,1,0.984],kicker='Excerpt',cta='Order via DM',lang='en')
D.story_extract_full(L+'couvertures/al-layali-al-bayda.jpg',ph+'الليالي البيضاء/al-layali-al-bayda-page-3.jpg','الليالي البيضاء','دوستويفسكي',R+'/stories/2026-12-31-2.jpg',box=[0,0.128,1,1],kicker='مقتطف',cta='اطلبه عبر الرسائل',lang='ar')
