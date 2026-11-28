# Inspiration — vidéos d'avis de livres

Rempli par l'**agent G, inspiration vidéos** (tâche planifiée cloud, chaque jour).
But : trouver des vidéos courtes (TikTok, Reels Instagram, YouTube Shorts) où quelqu'un parle d'un livre **vendu sur iread.ma**, en français, anglais ou arabe, pour s'en inspirer (accroches, formats, décors, angles). **Inspiration seulement : on ne republie jamais ces vidéos.**

## Fichiers
- `videos.csv` : une ligne par vidéo. Colonnes : `date_ajout, slug, titre, langue_livre, plateforme, url, createur, langue_video, format, popularite, angle, idee_iread`.
- `par-livre/<slug>.md` : les vidéos d'un livre, lisibles directement sur GitHub (lien vers la fiche iread.ma).
- `_cherches.txt` : `slug | date | nb de vidéos trouvées` — livres déjà cherchés (pour ne pas refaire les mêmes recherches).
- `semaines/<AAAA-MM-JJ>.md` : sélection du dimanche, les meilleures idées de la semaine.

## Règles
- Seulement des liens directs vers une vidéo (`tiktok.com/@…/video/…`, `instagram.com/reel/…`, `youtube.com/shorts/…`) ; jamais une page de recherche ni une vidéo longue.
- Pas de résumé complet, de livre audio, de PDF ni de lien de téléchargement.
- Une vidéo sur une autre édition ou une autre langue du même livre est acceptée, avec la précision dans `angle`.
