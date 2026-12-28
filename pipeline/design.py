"""iRead — bibliothèque de visuels Instagram (stories 1080x1920, posts 1080x1350).

Charte (relevée sur les visuels publiés en oct. 2026) :
  crème #F3EDE1 · beige #E3D6C3 · marine #1B253E · or #C9A96E · texte #1E2533
  Titres : Playfair Display · Texte : Inter · Arabe : Amiri

Règles métier (voir claude/strategie-contenu.md) :
  - uniquement des livres vendus sur iread.ma, couverture = édition du site (05-Contenu-Instagram/couvertures-site)
  - jamais de prix ; arguments autorisés : livraison gratuite dès 3 livres (et à Casablanca), paiement à la livraison, prix réduit en pack
  - pas de logo/pseudo d'autres comptes, pas de citation tapée (extraits = vraies photos de pages)
"""
from __future__ import annotations
import os, re
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps, features

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")

CREAM = (243, 237, 225)
BEIGE = (227, 214, 195)
NAVY = (27, 37, 62)
GOLD = (201, 169, 110)
INK = (30, 37, 51)
MUTED = (110, 112, 120)
WHITE = (255, 255, 255)

SW, SH = 1080, 1920   # story
PW, PH = 1080, 1350   # post 4:5

FOOT_FR = "Livraison gratuite dès 3 livres · Paiement à la livraison"
FOOT_EN = "Free delivery from 3 books · Cash on delivery"
FOOT_AR = "توصيل مجاني في الدار البيضاء · الدفع عند الاستلام"
PACK_FR = "Prix réduit en pack · Livraison partout au Maroc"
PACK_EN = "Discounted as a pack · Delivery all over Morocco"
PACK_AR = "ثمن مخفض في الباقة · توصيل لجميع مدن المغرب"

RAQM = features.check("raqm")
# Chiffres : toujours occidentaux (0-9), même en arabe (demande d'Amine 19/10/2026)
DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")


def latin_digits(s: str) -> str:
    return (s or "").translate(DIGITS)
_AR = re.compile(r"[؀-ۿ]")


def is_ar(s: str) -> bool:
    return bool(_AR.search(s or ""))


def font(kind: str, size: int, weight: int = 400) -> ImageFont.FreeTypeFont:
    path = {
        "serif": "PlayfairDisplay[wght].ttf",
        "serif-i": "PlayfairDisplay-Italic[wght].ttf",
        "sans": "Inter[opsz,wght].ttf",
        "ar": "Amiri-Bold.ttf" if weight >= 600 else "Amiri-Regular.ttf",
    }[kind]
    f = ImageFont.truetype(os.path.join(FONTS, path), size,
                           layout_engine=ImageFont.Layout.RAQM if RAQM else ImageFont.Layout.BASIC)
    if kind != "ar":
        try:
            axes = f.get_variation_axes()
            vals = []
            for a in axes:
                n = a.get("name", b"")
                n = n.decode() if isinstance(n, bytes) else str(n)
                if "eight" in n or n.lower().startswith("wght"):
                    vals.append(max(a["minimum"], min(a["maximum"], weight)))
                elif "ptical" in n or n.lower().startswith("opsz"):
                    vals.append(max(a["minimum"], min(a["maximum"], size / 2)))
                else:
                    vals.append(a["default"])
            f.set_variation_by_axes(vals)
        except Exception:
            pass
    return f


def _prep(text: str):
    """Arabic: Raqm shapes natively; otherwise fall back to arabic_reshaper + bidi."""
    text = latin_digits(text)
    if is_ar(text):
        if RAQM:
            return text, {"direction": "rtl", "language": "ar"}
        try:
            import arabic_reshaper
            from bidi.algorithm import get_display
            return get_display(arabic_reshaper.reshape(text)), {}
        except ImportError:
            return text, {}
    return text, {}


def tfont(text, kind, size, weight=400):
    """Pick Amiri automatically for Arabic strings. NB: avoid ASCII '.' and ':' in Arabic strings."""
    return font("ar", int(size * 1.1), weight) if is_ar(text) else font(kind, size, weight)


def text_w(d, text, f):
    t, kw = _prep(text)
    b = d.textbbox((0, 0), t, font=f, **kw)
    return b[2] - b[0], b[3] - b[1]


def draw_center(d, cx, y, text, f, fill):
    t, kw = _prep(text)
    b = d.textbbox((0, 0), t, font=f, **kw)
    d.text((cx - (b[2] - b[0]) / 2 - b[0], y - b[1]), t, font=f, fill=fill, **kw)
    return y + (b[3] - b[1])


def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if text_w(d, t, f)[0] <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_block(d, cx, y, text, kind, size, weight, fill, maxw, gap=1.25, max_lines=3):
    f = tfont(text, kind, size, weight)
    lines = wrap(d, text, f, maxw)
    while len(lines) > max_lines and size > 20:
        size -= 4; f = tfont(text, kind, size, weight); lines = wrap(d, text, f, maxw)
    for ln in lines:
        draw_center(d, cx, y, ln, f, fill)
        y += int(size * gap)
    return y


def pill(img, cx, cy, text, bg=NAVY, fg=WHITE, size=26, padx=30, pady=14):
    d = ImageDraw.Draw(img)
    f = tfont(text, "sans", size, 600)
    w, h = text_w(d, text, f)
    h = max(h, int(size * 0.8))
    x0, y0, x1, y1 = cx - w / 2 - padx, cy - h / 2 - pady, cx + w / 2 + padx, cy + h / 2 + pady
    d.rounded_rectangle([x0, y0, x1, y1], radius=(y1 - y0) / 2, fill=bg)
    t, kw = _prep(text)
    b = d.textbbox((0, 0), t, font=f, **kw)
    d.text((cx - (b[2] - b[0]) / 2 - b[0], cy - (b[3] - b[1]) / 2 - b[1]), t, font=f, fill=fg, **kw)
    return y1


def shadow_paste(base, im, xy, radius=0, blur=28, offset=(0, 18), alpha=110):
    x, y = xy
    w, h = im.size
    sh = Image.new("L", (w + blur * 4, h + blur * 4), 0)
    ImageDraw.Draw(sh).rounded_rectangle([blur * 2, blur * 2, blur * 2 + w, blur * 2 + h], radius=radius, fill=alpha)
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    base.paste((0, 0, 0), (x - blur * 2 + offset[0], y - blur * 2 + offset[1]), sh)
    if radius:
        m = Image.new("L", (w, h), 0)
        ImageDraw.Draw(m).rounded_rectangle([0, 0, w, h], radius=radius, fill=255)
        base.paste(im, (x, y), m)
    else:
        base.paste(im, (x, y))


def load(path):
    return ImageOps.exif_transpose(Image.open(path)).convert("RGB")


def load_bytes(raw: bytes):
    import io as _io
    return ImageOps.exif_transpose(Image.open(_io.BytesIO(raw))).convert("RGB")


def fit(im, w, h):
    """Scale to fit inside w x h (no crop)."""
    im = im.copy(); im.thumbnail((w, h), Image.LANCZOS)
    if im.width < w and im.height < h:
        s = min(w / im.width, h / im.height); im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    return im


def cover_crop(im, w, h, cy=0.5):
    return ImageOps.fit(im, (w, h), Image.LANCZOS, centering=(0.5, cy))


def blurred_bg(photo, w, h, dark=0.35):
    bg = cover_crop(photo, w, h).filter(ImageFilter.GaussianBlur(40))
    return Image.blend(bg, Image.new("RGB", (w, h), (0, 0, 0)), dark)


def logo(img, cx, cy, r=34, dark_bg=False):
    d = ImageDraw.Draw(img)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=NAVY if not dark_bg else CREAM)
    f = font("serif-i", int(r * 0.62), 500)
    draw_center(d, cx, cy - r * 0.32, "iRead", f, CREAM if not dark_bg else NAVY)


def save(img, out, q=90):
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    img.convert("RGB").save(out, quality=q, optimize=True)
    return out


def foot_for(lang):
    return {"ar": FOOT_AR, "en": FOOT_EN}.get(lang, FOOT_FR)


def pack_line(lang):
    return {"ar": PACK_AR, "en": PACK_EN}.get(lang, PACK_FR)


# ───────────────────────────── STORIES 1080x1920 ─────────────────────────────

def story_photo(photo_path, title, out, kicker="Lecture du jour", cta="Disponible sur iread.ma", lang="fr"):
    """Vraie photo d'ambiance sur fond flouté + titre + CTA."""
    ph = load(photo_path)
    img = blurred_bg(ph, SW, SH)
    card = cover_crop(ph, 880, 1180)
    shadow_paste(img, card, (100, 300), radius=28)
    pill(img, SW // 2, 250, kicker, bg=CREAM, fg=INK)
    d = ImageDraw.Draw(img)
    y = draw_block(d, SW // 2, 1540, title, "serif", 64, 600, WHITE, 900, max_lines=2)
    y = pill(img, SW // 2, y + 70, cta)
    draw_center(d, SW // 2, y + 40, foot_for(lang), tfont(foot_for(lang), "sans", 24, 500), (235, 235, 235))
    return save(img, out)


def story_extract(cover_path, page_path, title, author, out, box=None, kicker="Extrait", cta="Commande en DM", lang="fr"):
    """Couverture du site + VRAIE photo de page recadrée (box=(l,t,r,b) en fraction 0-1)."""
    img = Image.new("RGB", (SW, SH), CREAM)
    d = ImageDraw.Draw(img)
    pill(img, SW // 2, 200, kicker)
    cov = fit(load(cover_path), 300, 430)
    shadow_paste(img, cov, ((SW - cov.width) // 2, 270), radius=6)
    y = 270 + cov.height + 40
    y = draw_block(d, SW // 2, y, title, "serif", 50, 600, INK, 900, max_lines=2)
    y = draw_block(d, SW // 2, y + 4, author, "sans", 28, 400, MUTED, 900, max_lines=1)
    page = load(page_path)
    if box:
        W, H = page.size; page = page.crop((int(box[0] * W), int(box[1] * H), int(box[2] * W), int(box[3] * H)))
    page = fit(page, 960, 1700 - y - 60 - 120)
    py = y + 50
    shadow_paste(img, page, ((SW - page.width) // 2, py), radius=14)
    by = pill(img, SW // 2, min(SH - 150, py + page.height + 80), cta)
    draw_center(d, SW // 2, by + 34, foot_for(lang), tfont(foot_for(lang), "sans", 23, 500), MUTED)
    return save(img, out)


def story_ab(cover_a, cover_b, question, sub, out, cta="Réponds en message"):
    img = Image.new("RGB", (SW, SH), CREAM)
    d = ImageDraw.Draw(img)
    y = draw_block(d, SW // 2, 330, question, "serif", 76, 600, INK, 940, max_lines=2)
    draw_block(d, SW // 2, y + 10, sub, "sans", 30, 400, MUTED, 940, max_lines=2)
    for i, c in enumerate((cover_a, cover_b)):
        cv = fit(load(c), 430, 640)
        x = (60 + 440 * i) + (440 - cv.width) // 2 + (10 if i else 0)
        shadow_paste(img, cv, (x, 640 + (640 - cv.height) // 2), radius=6)
        cx = 60 + 440 * i + 220 + (10 if i else 0)
        d.ellipse([cx - 44, 1330, cx + 44, 1418], fill=NAVY)
        draw_center(d, cx, 1352, "AB"[i], font("serif", 50, 700), WHITE)
    draw_center(d, SW // 2, 1500, cta, tfont(cta, "sans", 30, 600), INK)
    logo(img, SW // 2, 1680)
    return save(img, out)


def story_cover(cover_path, title, author, tagline, out, kicker="Coup de cœur", cta="Commande en DM", lang="fr"):
    img = Image.new("RGB", (SW, SH), BEIGE)
    d = ImageDraw.Draw(img)
    pill(img, SW // 2, 240, kicker)
    cv = fit(load(cover_path), 640, 900)
    shadow_paste(img, cv, ((SW - cv.width) // 2, 320), radius=6)
    y = 320 + cv.height + 60
    y = draw_block(d, SW // 2, y, title, "serif", 60, 600, INK, 920, max_lines=2)
    y = draw_block(d, SW // 2, y + 6, author, "sans", 30, 400, MUTED, 920, max_lines=1)
    if tagline:
        y = draw_block(d, SW // 2, y + 30, tagline, "serif-i", 34, 400, INK, 900, max_lines=2)
    by = pill(img, SW // 2, min(SH - 170, y + 90), cta)
    draw_center(d, SW // 2, by + 34, foot_for(lang), tfont(foot_for(lang), "sans", 23, 500), MUTED)
    return save(img, out)


def story_visual(src_path, out, kicker="Notre sélection", cta="Commande en DM"):
    """Visuel déjà vérifié (PUNCTUATIONS nettoyé, posts KIE) sur fond flouté."""
    src = load(src_path)
    img = blurred_bg(src, SW, SH, dark=0.15)
    card = fit(src, 940, 1460)
    shadow_paste(img, card, ((SW - card.width) // 2, 230 + (1460 - card.height) // 2), radius=22)
    pill(img, SW // 2, 180, kicker)
    pill(img, SW // 2, 1790, cta)
    return save(img, out)


PACK_LAYOUTS = {1: ["solo"], 2: ["cascade", "eventail"], 3: ["cascade", "vedette", "eventail"], 4: ["vedette", "grille"]}
PACK_LAYOUTS_MANY = ["grille"]   # 5 ou 6 livres (en vedette, la rangée du bas devient trop petite)


def _place(img, im, box, rot=0, alpha=150):
    """Colle la couverture entière, centrée dans box=(x, y, w, h), avec ombre ; rot en degrés."""
    x, y, w, h = [int(v) for v in box]
    cv = fit(im, w, h)
    if not rot:
        shadow_paste(img, cv, (x + (w - cv.width) // 2, y + (h - cv.height) // 2), radius=6, alpha=alpha)
        return
    cv = cv.convert("RGBA").rotate(rot, expand=True, resample=Image.BICUBIC)
    sh = Image.new("L", cv.size, 0); sh.paste(alpha, (0, 0), cv.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(26))
    px, py = x + (w - cv.width) // 2, y + (h - cv.height) // 2
    px = max(24, min(px, img.width - 24 - cv.width))   # jamais coupé par le bord
    img.paste((0, 0, 0), (px, py + 18), sh); img.paste(cv, (px, py), cv)


def _pack_boxes(n, layout, top, bot):
    """Cases (x, y, w, h, rot) dans l'ordre de dessin (le dernier passe devant).
    Règle du 19/11/2026 (Amine) : les livres remplissent l'écran, aucune bande vide, aucune couverture coupée par le bord."""
    H, M = bot - top, 40
    if layout == "solo":
        return [(M, top, SW - 2 * M, H, 0)]
    if layout == "cascade":
        bw = 460 if n == 3 else 540
        bh = min(bw * 1.5, H * (0.6 if n == 3 else 0.68)); bw = bh / 1.5
        sx = (SW - 2 * M - bw) / (n - 1); sy = (H - bh) / (n - 1)
        return [(M + i * sx, top + i * sy, bw, bh, 0) for i in range(n)]
    if layout == "eventail":
        if n == 2:
            bw, bh = 470, min(705, H * 0.85); y = top + (H - bh) / 2
            return [(M, y, bw, bh, 6), (SW - M - bw, y, bw, bh, -6)]
        ch = min(H * 0.92, 930); cy = top + (H - ch) / 2
        sh = ch * 0.68; sy = top + (H - sh) / 2
        # livres 1 et 3 derrière, inclinés ; livre 2 devant
        return [(70, sy, 420, sh, 9), (SW - 70 - 420, sy, 420, sh, -9), (230, cy, 620, ch, 0)]
    if layout == "grille":
        cols = 2 if n == 4 else 3; rows = (n + cols - 1) // cols; g = 30
        cw = (SW - 2 * M - (cols - 1) * g) / cols; rh = (H - (rows - 1) * g) / rows
        return [(M + (i % cols) * (cw + g), top + (i // cols) * (rh + g), cw, rh, 0) for i in range(n)]
    # vedette : livre 1 en grand en haut, les autres en rangée dessous (2 livres : l'un sous l'autre)
    g = 30
    if n == 2:
        rh = (H - g) / 2
        return [(M, top, SW - 2 * M, rh, 0), (M, top + rh + g, SW - 2 * M, rh, 0)]
    hh = H * (0.56 if n == 3 else 0.5); rest = n - 1
    rw = (SW - 2 * M - (rest - 1) * g) / rest
    if n == 3:
        rw = min(rw, 400)
    x0 = (SW - (rest * rw + (rest - 1) * g)) / 2
    return [(M, top, SW - 2 * M, hh, 0)] + [(x0 + i * (rw + g), top + hh + g, rw, H - hh - g, 0) for i in range(rest)]


def pack_layout_for(n, out, layout=None):
    """Rotation automatique entre les mises en page validées : change chaque jour (date du nom de fichier),
    deux stories pack du même jour n'ont pas la même. Déterministe : même fichier = même mise en page."""
    import zlib, datetime
    opts = PACK_LAYOUTS.get(n, PACK_LAYOUTS_MANY)
    if layout in opts:
        return layout
    name = os.path.basename(out)
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})-?(.*)", name)
    k = zlib.crc32(name.encode())
    if m:
        k = datetime.date(int(m[1]), int(m[2]), int(m[3])).toordinal() + zlib.crc32(m[4].encode()) % 3
    return opts[k % len(opts)]


def story_pack(cover_paths, title, sub, out, dark=True, kicker="Pack", lang="fr", cta="Commande en DM ou sur iread.ma", layout=None):
    """Pack en story : livres en grand qui remplissent l'écran (Amine, 19/11/2026).
    layout = "cascade" | "eventail" (2 livres), + "vedette" (3), "vedette" | "grille" (4), "grille" (5-6) ; vide = rotation automatique."""
    bg, fg, sub_c = (NAVY, WHITE, (200, 205, 215)) if dark else (BEIGE, INK, MUTED)
    img = Image.new("RGB", (SW, SH), bg)
    d = ImageDraw.Draw(img)
    pill(img, SW // 2, 215, kicker, bg=GOLD, fg=NAVY)
    y = draw_block(d, SW // 2, 262, title, "serif", 78, 600, fg, 960, max_lines=2)
    y = draw_block(d, SW // 2, y + 14, sub, "sans", 30, 400, sub_c, 960, max_lines=2)
    covs = [load(c) for c in cover_paths[:6]]
    lay = pack_layout_for(len(covs), out, layout)
    for c, (x, yy, w, h, r) in zip(covs if lay != "eventail" or len(covs) != 3 else [covs[0], covs[2], covs[1]],
                                   _pack_boxes(len(covs), lay, int(y) + 40, 1600)):
        _place(img, c, (x, yy, w, h), r)
    line = pack_line(lang)
    draw_center(d, SW // 2, 1648, line, tfont(line, "sans", 27, 500), sub_c)
    pill(img, SW // 2, 1745, cta, bg=GOLD, fg=NAVY)
    return save(img, out)


def story_pack_photo(photo_path, title, books, out, kicker="Pack", lang="fr", cta="Commande en DM ou sur iread.ma", n_label=None):
    """Pack : photo d'ambiance du pack (KIE) en grand + liste des titres + avantages. Style « magazine »."""
    ph = load(photo_path)
    img = Image.new("RGB", (SW, SH), NAVY)
    card = cover_crop(ph, 960, 1160)
    shadow_paste(img, card, (60, 200), radius=30, alpha=140)
    d = ImageDraw.Draw(img)
    pill(img, SW // 2, 120, kicker, bg=GOLD, fg=NAVY, size=28)
    y = draw_block(d, SW // 2, 1400, title, "serif", 70, 600, WHITE, 960, max_lines=2)
    lab = n_label or ({"fr": f"{len(books)} livres", "en": f"{len(books)} books", "ar": f"{len(books)} كتب"}.get(lang, ""))
    line = " · ".join(books) if len(" · ".join(books)) < 90 else lab
    # Titre arabe (Amiri) : les lettres descendantes (ي، ر، ح…) mordaient sur la liste des livres (contrôle E du 18/12)
    y = draw_block(d, SW // 2, y + (30 if is_ar(title) else 4), line, "sans", 28, 400, (205, 210, 222), 960, max_lines=2)
    pl = pack_line(lang)
    draw_center(d, SW // 2, max(y + 24, 1650), pl, tfont(pl, "sans", 27, 600), GOLD)
    pill(img, SW // 2, 1760, cta, bg=GOLD, fg=NAVY)
    return save(img, out)


# ── Versions « plein écran » (agent contenu, 30/11/2026) : règle d'Amine du 19/11 (livres ≥ 65 % de la hauteur, pas de bande vide > 190 px)
def story_extract_full(cover_path, page_path, title, author, out, box=None, kicker="Extrait", cta="Commande en DM", lang="fr"):
    """Comme story_extract, mais la couverture grandit quand la page est courte et le bloc est centré verticalement."""
    page = load(page_path)
    if box:
        W, H = page.size; page = page.crop((int(box[0] * W), int(box[1] * H), int(box[2] * W), int(box[3] * H)))
    top, bot = 260, 1650            # zone utile (pill du haut à 200, CTA + pied sous bot)
    tmp = Image.new("RGB", (SW, SH)); dd = ImageDraw.Draw(tmp)
    th = draw_block(dd, SW // 2, 0, title, "serif", 50, 600, INK, 900, max_lines=2)
    th = draw_block(dd, SW // 2, th + 4, author, "sans", 28, 400, MUTED, 900, max_lines=1)
    pg = fit(page, 960, 900)
    ch = int(min(760, max(430, (bot - top) - th - pg.height - 40 - 50)))
    cov = fit(load(cover_path), int(ch / 1.5) + 40, ch)
    total = cov.height + 40 + th + 50 + pg.height
    if total > bot - top:            # page très haute : on la réduit
        pg = fit(page, 960, max(300, bot - top - cov.height - 40 - th - 50))
        total = cov.height + 40 + th + 50 + pg.height
    y0 = top + max(0, (bot - top - total) // 2)
    img = Image.new("RGB", (SW, SH), CREAM)
    d = ImageDraw.Draw(img)
    pill(img, SW // 2, min(200, y0 - 60), kicker)
    shadow_paste(img, cov, ((SW - cov.width) // 2, y0), radius=6)
    y = y0 + cov.height + 40
    y = draw_block(d, SW // 2, y, title, "serif", 50, 600, INK, 900, max_lines=2)
    y = draw_block(d, SW // 2, y + (22 if is_ar(title) else 4), author, "sans", 28, 400, MUTED, 900, max_lines=1)
    py = y + 50
    shadow_paste(img, pg, ((SW - pg.width) // 2, py), radius=14)
    by = pill(img, SW // 2, min(SH - 170, py + pg.height + 70), cta)
    draw_center(d, SW // 2, by + 34, foot_for(lang), tfont(foot_for(lang), "sans", 23, 500), MUTED)
    return save(img, out)


def story_duel(cover_a, cover_b, question, sub, out, cta="Réponds en message", kicker="A ou B ?", lang="fr"):
    """Duel A/B plein écran : deux couvertures en cascade (mise en page validée des packs), pastilles A et B."""
    img = Image.new("RGB", (SW, SH), BEIGE)
    d = ImageDraw.Draw(img)
    pill(img, SW // 2, 215, kicker, bg=NAVY, fg=WHITE)
    y = draw_block(d, SW // 2, 262, question, "serif", 70, 600, INK, 960, max_lines=2)
    # Titre arabe (Amiri) : les lettres descendantes (ي، م، ن…) mordaient sur le sous-titre (contrôle E du 21/12)
    y = draw_block(d, SW // 2, y + (34 if is_ar(question) else 10), sub, "sans", 30, 400, MUTED, 960, max_lines=2)
    boxes = _pack_boxes(2, "cascade", int(y) + 40, 1600)
    for i, (c, (x, yy, w, h, r)) in enumerate(zip((cover_a, cover_b), boxes)):
        im = load(c); _place(img, im, (x, yy, w, h), r)
        cv = fit(im, int(w), int(h)); px = int(x + (w - cv.width) // 2); pyy = int(yy + (h - cv.height) // 2)
        cx, cy = (min(SW - 70, px + cv.width + 90), pyy + 120) if i == 0 else (max(70, px - 90), pyy + cv.height - 120)   # pastilles hors des couvertures
        d.ellipse([cx - 52, cy - 52, cx + 52, cy + 52], fill=NAVY, outline=WHITE, width=5)
        draw_center(d, cx, cy - 32, "AB"[i], font("serif", 58, 700), WHITE)
    draw_center(d, SW // 2, 1640, cta, tfont(cta, "sans", 30, 600), INK)
    line = foot_for(lang)
    draw_center(d, SW // 2, 1700, line, tfont(line, "sans", 23, 500), MUTED)
    return save(img, out)


def story_cover_full(cover_path, title, author, tagline, out, kicker="Coup de cœur", cta="Commande en DM", lang="fr"):
    """Coup de cœur plein écran : couverture en très grand."""
    img = Image.new("RGB", (SW, SH), BEIGE)
    d = ImageDraw.Draw(img)
    pill(img, SW // 2, 215, kicker)
    cv = fit(load(cover_path), 860, 1130)
    shadow_paste(img, cv, ((SW - cv.width) // 2, 275), radius=6)
    y = 275 + cv.height + 40
    y = draw_block(d, SW // 2, y, title, "serif", 56, 600, INK, 940, max_lines=1)
    # titre arabe (Amiri) : points et hampes descendent sous la boîte, laisser 30 px avant l'auteur (contrôle 28/12)
    y = draw_block(d, SW // 2, y + (30 if lang == "ar" else 4), author, "sans", 28, 400, MUTED, 920, max_lines=1)
    if tagline:
        y = draw_block(d, SW // 2, y + 18, tagline, "serif-i", 32, 400, INK, 920, max_lines=2)
    by = pill(img, SW // 2, min(SH - 175, y + 60), cta)
    draw_center(d, SW // 2, by + 34, foot_for(lang), tfont(foot_for(lang), "sans", 23, 500), MUTED)
    return save(img, out)


# ───────────────────────────── POSTS 1080x1350 ─────────────────────────────

def post_photo(photo_path, out, cy=0.5):
    """Vraie photo plein cadre 4:5 (slide 1 des carrousels livre)."""
    return save(cover_crop(load(photo_path), PW, PH, cy), out)


def post_page(page_path, out, box=None):
    """Vraie page surlignée sur fond crème (slide 2)."""
    img = Image.new("RGB", (PW, PH), CREAM)
    page = load(page_path)
    if box:
        W, H = page.size; page = page.crop((int(box[0] * W), int(box[1] * H), int(box[2] * W), int(box[3] * H)))
    page = fit(page, 900, 1180)
    shadow_paste(img, page, ((PW - page.width) // 2, (PH - page.height) // 2), radius=12)
    return save(img, out)


def post_cover_card(cover_path, title, author, tagline, out, kicker="Coup de cœur"):
    img = Image.new("RGB", (PW, PH), CREAM)
    d = ImageDraw.Draw(img)
    pill(img, PW // 2, 90, kicker)
    cv = fit(load(cover_path), 520, 760)
    shadow_paste(img, cv, ((PW - cv.width) // 2, 150), radius=6)
    y = 150 + cv.height + 50
    y = draw_block(d, PW // 2, y, title, "serif", 52, 600, INK, 900, max_lines=2)
    y = draw_block(d, PW // 2, y + 4, author, "sans", 28, 400, MUTED, 900, max_lines=1)
    if tagline:
        draw_block(d, PW // 2, y + 20, tagline, "serif-i", 30, 400, INK, 880, max_lines=2)
    logo(img, PW - 90, PH - 80, r=30)
    return save(img, out)


def post_pack(cover_paths, title, sub, out, foot="Disponible en pack sur iread.ma", kicker="PACK"):
    img = Image.new("RGB", (PW, PH), CREAM)
    d = ImageDraw.Draw(img)
    pill(img, PW // 2, 90, kicker)
    y = draw_block(d, PW // 2, 150, title, "serif", 66, 600, INK, 960, max_lines=2)
    y = draw_block(d, PW // 2, y + 4, sub, "sans", 28, 400, MUTED, 960, max_lines=2)
    covs = [load(c) for c in cover_paths[:4]]
    n = len(covs)
    top = y + 40
    avail = PH - top - 170
    if n == 4:
        cw, ch = 330, (avail - 30) // 2; xs = [PW // 2 - cw - 15, PW // 2 + 15]
        pos = [(xs[i % 2], top + (i // 2) * (ch + 30)) for i in range(4)]
    else:
        cw, ch = (300, avail) if n == 3 else (420, avail); gap = 30
        tot = n * cw + (n - 1) * gap; x0 = (PW - tot) // 2
        pos = [(x0 + i * (cw + gap), top) for i in range(n)]
    for c, (x, yy) in zip(covs, pos):
        cv = fit(c, cw, ch)
        shadow_paste(img, cv, (x + (cw - cv.width) // 2, yy + (ch - cv.height) // 2), radius=6)
    draw_center(d, PW // 2, PH - 120, foot, tfont(foot, "sans", 28, 600), INK)
    logo(img, PW - 90, PH - 80, r=30)
    return save(img, out)


def contact_sheet(paths, out, cols=5, w=270):
    ims = [Image.open(p).convert("RGB") for p in paths]
    hs = [int(w * im.height / im.width) for im in ims]
    h = max(hs) if hs else w
    rows = (len(ims) + cols - 1) // cols
    S = Image.new("RGB", (cols * w, rows * h), WHITE)
    for i, im in enumerate(ims):
        S.paste(im.resize((w, int(w * im.height / im.width))), ((i % cols) * w, (i // cols) * h))
    return save(S, out, q=80)
