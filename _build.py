#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Génère les pages HTML statiques du site The Maedeup Studio.
Modifier ici puis relancer : python3 _build.py"""
from pathlib import Path
import time
VER = int(time.time())

ROOT = Path(__file__).parent
STEP = 34.03 / 36  # durée d'un « index » d'image extrait du film N&B

# plans du film N&B : (fichier still, titre, lieu, catégories, index début, index fin)
SCENES = {
    'embrace':     ('Hana & Joon',      'Brume, Jeju',            'portrait film', 0, 2),
    'greenhouse':  ('Seo-yeon & Min',   'Serre botanique',        'portrait',      3, 4),
    'window-light':('Ara & Taemin',     'Hôtel, Séoul',           'preparatifs',   5, 6),
    'seated':      ('Yuna & Ji-ho',     'Atelier fleuri',         'portrait',      7, 8),
    'meadow-run':  ('Mirae & Dohyun',   'Prairie, Gangwon',       'film exterieur',9, 11),
    'veil':        ('Soo & Hyun',       'Lumière du nord',        'portrait',      12, 13),
    'mirror':      ('Eun-ji',           'Le miroir',              'preparatifs',   14, 15),
    'wildflowers': ('Nari & Woo',       'Fleurs sauvages',        'exterieur',     16, 17),
    'wall':        ('Haeun & Jun',      'Lumière de fin de jour', 'portrait',      18, 19),
    'hanbok':      ('Da-in',            'Hanbok, clair-obscur',   'portrait',      20, 21),
    'dinner':      ('Bora & Sung',      'Le dîner',               'reception',     22, 24),
    'hill-run':    ('Jiwoo & Kai',      'Collines, Paju',         'exterieur film',25, 26),
    'corridor':    ('Chaeyoung',        'Le couloir',             'preparatifs',   27, 28),
    'toast':       ('Min-ah & Theo',    'Le toast',               'reception',     29, 30),
    'white-suit':  ('Rin & Seojun',     'Roseraie',               'exterieur',     31, 32),
    'silhouette':  ('Hana & Joon',      'Le dernier plan',        'film portrait', 33, 35),
}

def mp(key, cls='', tag='a', href='histoires.html', extra=''):
    title, place, cat, a, b = SCENES[key]
    s, e = round(a * STEP + .15, 2), round((b + 1) * STEP - .15, 2)
    attrs = f'href="{href}"' if tag == 'a' else 'type="button"'
    return (f'<{tag} {attrs} class="mp {cls}" data-start="{s}" data-end="{e}" data-cat="{cat}" '
            f'data-title="{title} · {place}" {extra} aria-label="{title}, {place}">'
            f'<img src="assets/img/still-{key}.jpg" alt="" loading="lazy" width="900" height="1600">'
            f'<span class="cap"><span><b>{title}</b><small>{place}</small></span><i class="play-i" aria-hidden="true"></i></span>'
            f'</{tag}>')

CUR = ' aria-current="page"'
NAV_L = [('mariage.html', 'Wedding'), ('planners.html', 'Planners')]
NAV_R = [('approche.html', 'Approche'), ('histoires.html', 'Stories')]

def head(title, desc, page):
    def links(items):
        return ''.join(f'<a href="{h}"{CUR if h == page else ""}>{t}</a>' for h, t in items)
    mob = [('index.html', 'Accueil', 'Le film du studio', 'poster-film.jpg'),
           ('mariage.html', 'Wedding', 'Formules &amp; tarifs', 'color-flowers.jpg'),
           ('planners.html', 'Planners', 'Collaborer avec nous', 'still-dinner.jpg'),
           ('approche.html', 'Approche', 'Notre façon de filmer', 'still-corridor.jpg'),
           ('histoires.html', 'Stories', 'Mariages filmés', 'still-meadow-run.jpg'),
           ('contact.html', 'Contact', 'Réserver une date', 'color-greenhouse.jpg')]
    mnav = ''.join(f'<a href="{h}" data-img="assets/img/{im}"{CUR if h == page else ""} style="--i:{i}">'
                   f'<small>0{i+1}</small><span class="t">{t}<em>{d}</em></span><span class="go" aria-hidden="true">→</span></a>'
                   for i, (h, t, d, im) in enumerate(mob))
    cur_img = next((im for h, _, _, im in mob if h == page), 'poster-film.jpg')
    on_dark = ' on-dark' if page in ('planners.html', 'index.html') else ''
    return f'''<!DOCTYPE html>
<html lang="__HL__">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="Site vitrine de six pages pour The Maedeup Studio, studio fictif de films et portraits de mariage cinématographiques. On y parcourt un film noir et blanc, des portraits qui s'animent au survol, des formules et tarifs, une page pour les wedding planners et un formulaire de réservation avec compte à rebours J-. Ambiance crème, noir charbon et or mat, typographie Cormorant et script, ruban noué en motif.">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#f8f5f0">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;1,400&family=Jost:wght@300;400;500&family=Pinyon+Script&family=Noto+Sans+KR:wght@300;400;500&family=Noto+Serif+KR:wght@300;400;500&display=swap" rel="stylesheet">
__ALT__
<link rel="stylesheet" href="css/style.css?v={VER}">
</head>
<body>
<a class="skip" href="#main">Aller au contenu</a>
<header class="hdr{on_dark}">
  <div class="wrap">
    <nav class="l" aria-label="Principal">{links(NAV_L)}</nav>
    <a href="index.html" class="brand" aria-label="The Maedeup Studio, accueil">
      <img class="li" src="assets/img/logo-ink.png" alt="The Maedeup Studio" width="1103" height="608">
      <img class="lc" src="assets/img/logo-cream.png" alt="" width="1103" height="608">
    </a>
    <nav class="r" aria-label="Secondaire">{links(NAV_R)}__LANG__<a href="contact.html" class="cta"{CUR if page == "contact.html" else ""}>Réserver</a></nav>
    <button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="mnav"><span></span><span></span></button>
  </div>
</header>
<div class="mnav" id="mnav" inert>
  <div class="mnav-in">
    <nav class="mnav-links" aria-label="Menu">{mnav}</nav>
    <figure class="mnav-ph" aria-hidden="true"><img src="assets/img/{cur_img}" alt=""></figure>
  </div>
  <div class="mnav-foot">
    <a class="btn mnav-cta" href="contact.html">Réserver ma date <span class="arr">→</span></a>
    <p class="mnav-avail"><i></i>Saison 2027 · 13 samedis encore libres</p>
    <div class="mnav-meta"><a href="mailto:hello@themaedeupstudio.com">hello@themaedeupstudio.com</a><a href="#">Instagram</a>__LANGM__</div>
  </div>
</div>
<main id="main">
'''

FOOT = '''</main>
<footer class="ftr">
  <div class="wrap">
    <div class="top">
      <div>
        <img class="logo" src="assets/img/logo-cream.png" alt="The Maedeup Studio" width="1103" height="608">
        <p>Films et portraits de mariage cinématographiques. Un moment unique, beau &amp; sincère, noué pour toujours.</p>
      </div>
      <div><h4>Studio</h4><ul><li><a href="approche.html">Notre approche</a></li><li><a href="histoires.html">Stories</a></li><li><a href="planners.html">Collab planners</a></li></ul></div>
      <div><h4>Wedding</h4><ul><li><a href="mariage.html">Formules</a></li><li><a href="mariage.html#faq">Questions</a></li><li><a href="contact.html">Réserver une date</a></li></ul></div>
      <div><h4>Nous suivre</h4><ul><li><a href="#" aria-label="Instagram (lien de démonstration)">Instagram</a></li><li><a href="#" aria-label="Pinterest (lien de démonstration)">Pinterest</a></li><li><a href="mailto:hello@themaedeupstudio.com">hello@themaedeupstudio.com</a></li></ul></div>
    </div>
    <div class="giant" aria-hidden="true">forever tied</div>
    <div class="bot"><span>© <span data-year>2026</span> The Maedeup Studio · 더 매듭 스튜디오 · Séoul · Paris</span><span>Projet fictif · Identité &amp; site <a href="https://designbystelva.com">Design by Stelva</a></span></div>
  </div>
</footer>
<button class="totop" type="button" aria-label="Revenir en haut de la page"><span aria-hidden="true">↑</span></button>
<a class="mcta" href="contact.html">Vérifier ma date <span>→</span></a>
<script src="js/main.js?v=__VER__" defer></script>
</body>
</html>
'''

def final_cta(img='color-greenhouse.jpg'):
    return f'''<section class="final dark sec">
  <div class="bg"><img src="assets/img/{img}" alt="" loading="lazy"></div>
  <div class="wrap">
    <span class="eyebrow no-line rv">Dates 2027 et 2028 ouvertes</span>
    <h2 class="display rv d1">Let's plan your<span class="script">perfect</span>wedding</h2>
    <div class="rv d2"><a href="contact.html" class="btn light">Vérifier notre disponibilité <span class="arr">→</span></a></div>
  </div>
</section>'''

def marquee(words, cls=''):
    items = ''.join(f'<span>{w}</span>' for w in words) * 2
    return f'<div class="marquee {cls}" aria-hidden="true"><div class="track">{items}</div></div>'

# ───────────────────────────── ACCUEIL ─────────────────────────────
index = head('The Maedeup Studio · Films & portraits de mariage cinématographiques',
             'Studio de films et portraits de mariage cinématographiques. Cinematic Moving Portraits, entre Séoul et Paris.',
             'index.html') + f'''
<section class="hero full">
  <div class="wrap">
    <div class="hero-side l rv d2">
      <span class="script">Jour J</span>
      <p>Un moment unique, beau &amp; sincère, filmé comme un long-métrage.</p>
      <div class="hero-cta">
        <button class="btn solid hero-play" data-lightbox data-title="Le film manifeste · 0'34" data-start="0">Regarder le film <span class="arr">▶</span></button>
        <a class="link" href="contact.html">Racontez votre histoire</a>
      </div>
    </div>
    <div class="hero-film">
      <div class="frame mask-in">
        <video autoplay muted loop playsinline preload="auto" poster="assets/img/poster-film.jpg" aria-label="Extrait du film noir et blanc du studio">
          <source src="assets/video/film-nb.mp4" type="video/mp4">
        </video>
      </div>
      <h1 class="visually-logo"><img class="logo" src="assets/img/logo-cream.png" alt="The Maedeup Studio, Cinematic Moving Portraits" width="1103" height="608"></h1>
      <div class="tag"><span class="rec">Rec</span><span>Séoul · Paris</span></div>
    </div>
    <div class="hero-side r rv d3">
      <div class="meta">
        <div><b>140+</b><span>Mariages filmés</span></div>
        <div><b>16 mm</b><span>Esthétique argentique</span></div>
        <div><b>2</b><span>Studios, 1 regard</span></div>
      </div>
      <p class="langs">On vous parle en <b>français</b>, <b lang="ko">한국어</b> &amp; <b>English</b></p>
      <p class="sample">Studio fictif · chiffres et témoignages d'exemple</p>
      <span class="scroll-cue">Défiler<i></i></span>
    </div>
  </div>
</section>

{marquee(['Cinematic Moving Portraits', 'Films de mariage', 'Portraits en mouvement', '더 매듭 스튜디오', 'Forever tied'])}

<section class="sec">
  <div class="wrap manifesto">
    <div class="knot rv">
      <div class="kr-big kr" lang="ko">매듭</div>
      <p class="def"><em>maedeup</em> &nbsp;·&nbsp; nom &nbsp;·&nbsp; le nœud</p>
    </div>
    <div>
      <span class="eyebrow rv">Le studio</span>
      <p class="lead rv d1">En coréen, <em>maedeup</em> désigne l'art du nœud : ce fil qu'on noue à la main, patiemment, pour qu'il tienne une vie entière. C'est exactement ce que nous filmons : deux histoires qui se lient.</p>
      <p class="body rv d2">Nous réalisons des films et des portraits de mariage à l'esthétique cinéma : grain, lumière naturelle, plans lents et regards vrais. Pas de poses figées, mais des <em>moving portraits</em>, des images qui respirent.</p>
      <div class="rv d3" style="margin-top:2.2rem"><a class="link" href="approche.html">Découvrir notre approche</a></div>
    </div>
  </div>
</section>

<section class="sec" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow rv">Glimpse of story</span><h2 class="h2 rv d1">Des portraits qui <span class="script">bougent</span></h2></div>
      <p class="body rv d2">Survolez une image : chaque portrait reprend vie, quelques secondes, comme dans le film.</p>
    </div>
    <div class="reel">
      {mp('greenhouse', 'rv')}{mp('meadow-run', 'rv d1')}{mp('veil', 'rv d2')}{mp('corridor', 'rv d3')}
    </div>
    <div class="center" style="margin-top:3.5rem"><a href="histoires.html" class="btn">Toutes les stories <span class="arr">→</span></a></div>
  </div>
</section>

<section class="sec dark sig">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow rv">Notre signature</span><h2 class="h2 rv d1">Le <span class="script">moving portrait</span></h2></div>
      <p class="body rv d2">Ce que les couples viennent chercher chez nous, et qu'on ne trouve pas ailleurs : des portraits qui ne sont ni tout à fait des photos, ni tout à fait des films.</p>
    </div>
    <div class="sig-grid">
      <figure class="sig-main rv">{mp('embrace', '', href='histoires.html')}</figure>
      <div class="sig-list">
        <article class="rv"><h3>Pensé pour l'écran que vous tenez</h3><p>Chaque film existe aussi en 9:16 : votre mariage se regarde d'abord sur un téléphone, on le cadre pour ça dès le tournage.</p></article>
        <article class="rv d1"><h3>Trois secondes qui respirent</h3><p>Une vingtaine de portraits livrés en boucle vidéo : un voile qui bouge, un rire qui part. Parfaits pour les faire-part et les remerciements.</p></article>
        <article class="rv d2"><h3>Du vrai grain</h3><p>Une bobine Super 8 tournée en parallèle, développée et scannée. Pas un filtre : de la pellicule.</p></article>
        <article class="rv d3"><h3>Le son de vos vœux</h3><p>Micros-cravate discrets pendant la cérémonie : vos voix guident le montage, pas une musique de banque.</p></article>
      </div>
    </div>
  </div>
</section>

<section class="sec paper">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow rv">Wedding</span><h2 class="h2 rv d1">Trois façons de raconter votre Jour J</h2></div>
      <a class="link rv d2" href="mariage.html">Voir les formules &amp; tarifs</a>
    </div>
    <div class="svc">
      <article class="rv">
        <div class="ph"><img src="assets/img/color-flowers.jpg" alt="Couple assis parmi les fleurs, robe en dentelle" loading="lazy"></div>
        <span class="num">01</span><h3 class="h3">Le Film</h3>
        <p class="body">Un court-métrage de 6 à 10 minutes, monté comme un film d'auteur, et son teaser vertical pour les réseaux.</p>
        <a class="link" href="mariage.html#offres">Dès 2 400 €</a>
      </article>
      <article class="rv d1">
        <div class="ph"><img src="assets/img/color-veil.jpg" alt="Mariée souriante sous son voile, rosiers en fond" loading="lazy"></div>
        <span class="num">02</span><h3 class="h3">Les Portraits</h3>
        <p class="body">Photographie argentique et numérique, 400 images retouchées à la main, tirages fine art en option.</p>
        <a class="link" href="mariage.html#offres">Dès 2 400 €</a>
      </article>
      <article class="rv d2">
        <div class="ph"><img src="assets/img/color-window.jpg" alt="Couple appuyé contre un mur, lumière douce" loading="lazy"></div>
        <span class="num">03</span><h3 class="h3">Le Pre-wedding</h3>
        <p class="body">Une séance à la coréenne avant le grand jour : tenues, décors, et des portraits en mouvement pour vos faire-part.</p>
        <a class="link" href="mariage.html#offres">Dès 1 300 €</a>
      </article>
    </div>
  </div>
</section>


<section class="sec">
  <div class="wrap split">
    <div>
      <span class="eyebrow rv">Qui filme</span>
      <h2 class="h2 rv d1">Trois regards venus du <span class="script">cinéma</span></h2>
      <p class="body rv d2">Avant les mariages, il y a eu les courts-métrages, les clips et les plateaux. On filme votre journée avec les mêmes outils : la lumière, le rythme, le son. Et une règle : une seule prise, pas de seconde chance, donc une attention totale.</p>
      <p class="body rv d2">Ce sont toujours nous qui tournons et qui montons. Rien n'est sous-traité.</p>
      <a href="approche.html" class="link rv d3">Rencontrer l'équipe</a>
    </div>
    <div class="crew rv d1">
      <figure><img src="assets/img/still-hanbok.jpg" alt="Portrait en noir et blanc de Ha-eun" loading="lazy"><figcaption><b>Ha-eun</b>Réalisatrice</figcaption></figure>
      <figure><img src="assets/img/still-white-suit.jpg" alt="Portrait en extérieur de Louis" loading="lazy"><figcaption><b>Louis</b>Chef opérateur</figcaption></figure>
      <figure><img src="assets/img/still-mirror.jpg" alt="Portrait au miroir de Min-ji" loading="lazy"><figcaption><b>Min-ji</b>Photographe</figcaption></figure>
    </div>
  </div>
</section>
<section class="sec dark">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow rv">Our approach</span><h2 class="h2 rv d1">Du premier café au <span class="script">générique</span></h2></div>
      <a class="link rv d2" href="approche.html">Notre méthode en détail</a>
    </div>
    <ol class="steps">
      <li data-j="365" class="rv"><h3>La rencontre</h3><p>On se découvre autour d'un café ou en visio. Votre histoire, vos envies, vos références.</p></li>
      <li data-j="180" class="rv d1"><h3>Le scénario</h3><p>Repérages, moodboard, planning lumière. On écrit le film avant de le tourner.</p></li>
      <li data-j="0" class="rv d2"><h3>Le tournage</h3><p>Deux opérateurs, discrets. On capte les gestes, pas les poses.</p></li>
      <li data-j="+60" class="rv d3"><h3>La projection</h3><p>Votre film, vos portraits, un coffret noué à la main. Et une soirée de projection.</p></li>
    </ol>
  </div>
</section>


<section class="sec">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow rv">Où nous filmons</span><h2 class="h2 rv d1">Deux pays, <span class="script">mille</span> décors</h2></div>
      <p class="body rv d2">Nous connaissons les lieux, leurs heures de lumière et leurs autorisations de tournage. On construit le planning autour, avec toujours un plan B météo.</p>
    </div>
    <div class="places"><article class="rv d0"><img src="assets/img/still-corridor.jpg" alt="" loading="lazy"><div><span class="kr" lang="ko">서울</span><h3>Séoul</h3><p>Hanoks de Bukchon, hôtels de Seongsu</p></div></article><article class="rv d1"><img src="assets/img/still-embrace.jpg" alt="" loading="lazy"><div><span class="kr" lang="ko">제주</span><h3>Jeju</h3><p>Brumes, champs de colza, falaises</p></div></article><article class="rv d2"><img src="assets/img/still-hill-run.jpg" alt="" loading="lazy"><div><span class="kr" lang="ko">강원</span><h3>Gangwon & Paju</h3><p>Prairies et collines à perte de vue</p></div></article><article class="rv d3"><img src="assets/img/still-toast.jpg" alt="" loading="lazy"><div><span class="kr" lang="ko">파리</span><h3>Paris</h3><p>Hôtels particuliers, mairies, quais</p></div></article><article class="rv d0"><img src="assets/img/still-white-suit.jpg" alt="" loading="lazy"><div><span class="kr" lang="ko">프로방스</span><h3>Provence</h3><p>Mas, oliviers, lumière de juin</p></div></article><article class="rv d1"><img src="assets/img/still-wildflowers.jpg" alt="" loading="lazy"><div><span class="kr" lang="ko">어디든지</span><h3>Partout ailleurs</h3><p>Destination : on fait la valise</p></div></article></div>
  </div>
</section>
<section class="plan">
  <div class="bg"><img src="assets/img/still-dinner.jpg" alt="" loading="lazy"></div>
  <div class="card rv">
    <img class="logo" src="assets/img/logo-ink.png" alt="The Maedeup Studio" width="1103" height="608">
    <div class="ph"><img src="assets/img/color-greenhouse.jpg" alt="Couple souriant dans une serre, la mariée regarde l'objectif" loading="lazy"></div>
    <h2 class="display">Let's plan your<span class="script">perfect</span>wedding</h2>
    <a href="contact.html" class="btn solid">Parlons de votre Jour J <span class="arr">→</span></a>
    <div class="foot"><span>Films &amp; portraits</span><span>@themaedeupstudio</span></div>
  </div>
</section>

<section class="sec reviews-sec">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow rv">Ils racontent</span><h2 class="h2 rv d1">Ce qu'en disent <span class="script">les mariés</span></h2></div>
      <div class="rv d2 rv-ctrl"><p class="score"><b>5,0</b> · 48 avis <small>(avis d'exemple)</small></p>
        <div class="arrows"><button type="button" data-dir="-1" aria-label="Avis précédent">←</button><button type="button" data-dir="1" aria-label="Avis suivant">→</button></div></div>
    </div>
    <ul class="reviews" tabindex="0" aria-label="Avis des mariés"><li><blockquote><p class="stars" aria-label="5 sur 5">★★★★★</p><p>On a regardé notre film dix fois la première semaine. On ne se souvenait pas de la moitié de ces regards. Eux, ils les avaient vus.</p><cite><b>Mirae &amp; Dohyun</b>Mariés en mai · Gangwon</cite></blockquote></li><li><blockquote><p class="stars" aria-label="5 sur 5">★★★★★</p><p>Deux langues, deux familles, et pas une seule seconde où l'on a senti la caméra. Le film est sorti en français et en coréen pour nos grands-parents.</p><cite><b>Claire &amp; Jun</b>Mariés en septembre · Paris</cite></blockquote></li><li><blockquote><p class="stars" aria-label="5 sur 5">★★★★★</p><p>Les moving portraits ont fait le tour de la famille avant même le mariage. On les a mis sur nos faire-part numériques.</p><cite><b>Ara &amp; Taemin</b>Pre-wedding · Séoul</cite></blockquote></li><li><blockquote><p class="stars" aria-label="5 sur 5">★★★★★</p><p>La brume devait tout gâcher. Ils ont décalé la séance d'une heure et c'est devenu le plus beau plan du film.</p><cite><b>Yuna &amp; Ji-ho</b>Mariés en juin · Jeju</cite></blockquote></li><li><blockquote><p class="stars" aria-label="5 sur 5">★★★★★</p><p>Ils ont enregistré nos vœux et construit tout le montage autour. Ma mère pleure encore à chaque visionnage.</p><cite><b>Léa &amp; Hyun</b>Mariés en octobre · Provence</cite></blockquote></li></ul>
  </div>
</section>



<section class="sec paper">
  <div class="wrap split">
    <div>
      <span class="eyebrow rv">Saison 2027</span>
      <h2 class="h2 rv d1">Une trentaine de mariages <span class="script">par an</span>, pas plus</h2>
      <p class="body rv d2">Pour monter chaque film nous-mêmes, nous limitons le nombre de dates. Voici ce qu'il reste pour les samedis de 2027.</p>
      <a href="contact.html" class="btn solid rv d3">Bloquer ma date <span class="arr">→</span></a>
      <p class="sample rv d3" style="margin-top:1.2rem">Disponibilités d'exemple.</p>
    </div>
    <ul class="avail rv d1" aria-label="Samedis disponibles en 2027"><li class="full"><span class="m">Avr</span><span class="bar"><i style="width:0%"></i></span><span class="n">Complet</span></li><li class=""><span class="m">Mai</span><span class="bar"><i style="width:25%"></i></span><span class="n">1 date</span></li><li class=""><span class="m">Juin</span><span class="bar"><i style="width:50%"></i></span><span class="n">2 dates</span></li><li class="full"><span class="m">Juil</span><span class="bar"><i style="width:0%"></i></span><span class="n">Complet</span></li><li class=""><span class="m">Août</span><span class="bar"><i style="width:25%"></i></span><span class="n">1 date</span></li><li class=""><span class="m">Sept</span><span class="bar"><i style="width:75%"></i></span><span class="n">3 dates</span></li><li class=""><span class="m">Oct</span><span class="bar"><i style="width:50%"></i></span><span class="n">2 dates</span></li><li class=""><span class="m">Nov</span><span class="bar"><i style="width:100%"></i></span><span class="n">4 dates</span></li></ul>
  </div>
</section>
<div class="lb" aria-hidden="true" role="dialog" aria-label="Lecteur du film">
  <video controls playsinline preload="none" src="assets/video/film-nb.mp4"></video>
  <button class="x">Fermer ✕</button>
  <p class="ttl"></p>
</div>
<section class="sec-sm" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow rv">@themaedeupstudio</span></div><a href="#" class="link rv">Suivre sur Instagram</a></div>
  </div>
  <div class="ig">
    <a href="#" aria-label="Publication Instagram"><img src="assets/img/color-sofa.jpg" alt="" loading="lazy"></a>
    <a href="#" aria-label="Publication Instagram"><img src="assets/img/still-hanbok.jpg" alt="" loading="lazy"></a>
    <a href="#" aria-label="Publication Instagram"><img src="assets/img/color-bride-light.jpg" alt="" loading="lazy"></a>
    <a href="#" aria-label="Publication Instagram"><img src="assets/img/still-toast.jpg" alt="" loading="lazy"></a>
    <a href="#" aria-label="Publication Instagram"><img src="assets/img/color-veil.jpg" alt="" loading="lazy"></a>
    <a href="#" aria-label="Publication Instagram"><img src="assets/img/still-white-suit.jpg" alt="" loading="lazy"></a>
  </div>
</section>
''' + FOOT

# ───────────────────────────── STORIES ─────────────────────────────
order = [('embrace', ''), ('greenhouse', ''), ('window-light', ''), ('seated', ''),
         ('meadow-run', ''), ('veil', ''), ('mirror', ''), ('wildflowers', ''),
         ('wall', ''), ('hanbok', ''), ('dinner', ''), ('hill-run', ''),
         ('corridor', ''), ('toast', ''), ('white-suit', ''), ('silhouette', '')]
# chaque vignette ouvre la lightbox au début de son plan (data-start)
grid = ''.join(mp(k, 'rv', tag='button', extra='data-lightbox') for k, c in order)

histoires = head('Stories · The Maedeup Studio', 'Glimpse of story : films et portraits de mariage en mouvement.', 'histoires.html') + f'''
<section class="phero">
  <div class="wrap">
    <span class="eyebrow rv">Glimpse of story</span>
    <h1 class="display rv d1">Seize histoires,<span class="script">un seul</span>fil</h1>
    <p class="lead rv d2">Chaque vignette est un plan de notre film noir &amp; blanc. Survolez pour la voir bouger, cliquez pour la regarder en grand.</p>
  </div>
</section>

<section class="sec-sm" style="padding-top:0">
  <div class="wrap">
    <div class="filters" role="group" aria-label="Filtrer les stories">
      <button data-f="all" aria-pressed="true">Tout</button>
      <button data-f="portrait" aria-pressed="false">Portraits</button>
      <button data-f="exterieur" aria-pressed="false">Extérieur</button>
      <button data-f="preparatifs" aria-pressed="false">Préparatifs</button>
      <button data-f="reception" aria-pressed="false">Réception</button>
      <button data-f="film" aria-pressed="false">Extraits du film</button>
    </div>
    <div class="stories">{grid}</div>
  </div>
</section>

<section class="sec dark">
  <div class="wrap feature">
    <div class="film-frame rv">
      <video controls playsinline preload="none" poster="assets/img/still-silhouette.jpg"><source src="assets/video/film-nb.mp4" type="video/mp4"></video>
    </div>
    <div>
      <span class="eyebrow rv">Le film manifeste</span>
      <h2 class="h2 rv d1" style="margin:1.2rem 0 1.6rem">Noir &amp; blanc, <span class="script">sans filtre</span></h2>
      <p class="body rv d2">34 secondes pour dire ce que nous cherchons sur chaque tournage : la lumière qui tombe juste, un rire volé, une main qui se resserre. Tourné au format vertical, pensé pour être regardé de près.</p>
      <dl class="credits rv d3">
        <dt>Format</dt><dd>9:16 · noir &amp; blanc</dd>
        <dt>Durée</dt><dd>0'34</dd>
        <dt>Lieux</dt><dd>Jeju, Gangwon, Paju, Séoul</dd>
        <dt>Direction artistique</dt><dd>Design by Stelva</dd>
      </dl>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow rv">En couleur</span><h2 class="h2 rv d1">La palette du <span class="script">grand jour</span></h2></div>
      <p class="body rv d2">Or mat, crème, noir charbon : nos étalonnages couleur gardent la douceur d'une pellicule.</p></div>
    <div class="color-row">
      <figure class="rv"><img src="assets/img/color-greenhouse.jpg" alt="Couple dans une serre" loading="lazy"></figure>
      <figure class="rv d1"><img src="assets/img/color-bride-light.jpg" alt="Mariée de profil près d'une fenêtre" loading="lazy"></figure>
      <figure class="rv d2"><img src="assets/img/color-sofa.jpg" alt="Couple assis dans la lumière du matin" loading="lazy"></figure>
    </div>
  </div>
</section>

{final_cta('still-hill-run.jpg')}

<div class="lb" aria-hidden="true" role="dialog" aria-label="Lecteur du film">
  <video controls playsinline preload="none" src="assets/video/film-nb.mp4"></video>
  <button class="x">Fermer ✕</button>
  <p class="ttl"></p>
</div>
''' + FOOT

# ───────────────────────────── WEDDING ─────────────────────────────
mariage = head('Wedding · Formules & tarifs · The Maedeup Studio',
               'Formules films et portraits de mariage, pre-wedding et options. Tarifs 2027.', 'mariage.html') + f'''
<section class="phero ps">
  <div class="wrap">
    <div>
      <span class="eyebrow rv">Wedding · Tarifs 2027</span>
      <h1 class="display rv d1">Votre jour,<span class="script">notre</span>film</h1>
      <p class="lead rv d2">Trois formules, pensées comme des formats de cinéma. Chacune se compose, se raccourcit, se noue à votre image.</p>
    </div>
    <figure class="ph mask-in"><img src="assets/img/still-veil.jpg" alt="Gros plan d'un couple, la mariée sous son voile"></figure>
  </div>
</section>

{marquee(['Court-métrage', 'Portraits fine art', 'Pre-wedding', 'Super 8', 'Coffret noué main'])}

<section class="sec" id="offres">
  <div class="wrap">
    <div class="offers">
      <article class="offer rv">
        <p class="eyebrow no-line">Format court</p>
        <h2 class="name">Le Teaser</h2>
        <p class="price"><b>2 400 €</b><small>Portraits ou film · 6 h</small></p>
        <p class="body">Pour un mariage intime ou une mairie : l'essentiel, filmé avec le même soin.</p>
        <ul><li>1 opérateur·rice, 6 heures</li><li>Film de 3 min ou 250 portraits</li><li>Teaser vertical 30 s</li><li>Galerie privée en ligne</li></ul>
        <a href="contact.html?formule=teaser" class="btn">Choisir <span class="arr">→</span></a>
      </article>
      <article class="offer star rv d1">
        <span class="badge">Le plus choisi</span>
        <p class="eyebrow no-line">Long-métrage</p>
        <h2 class="name">Le <span class="script">Cinéma</span></h2>
        <p class="price"><b>4 900 €</b><small>Film + portraits · journée complète</small></p>
        <p class="body">Notre signature : le film et les portraits, du premier bouton de robe à la dernière danse.</p>
        <ul><li>2 opérateur·rice·s, 11 heures</li><li>Film de 8 à 10 min + teaser</li><li>400 portraits retouchés main</li><li>Séquences Super 8</li><li>Coffret noué main &amp; clé USB</li></ul>
        <a href="contact.html?formule=cinema" class="btn">Choisir <span class="arr">→</span></a>
      </article>
      <article class="offer rv d2">
        <p class="eyebrow no-line">Avant le Jour J</p>
        <h2 class="name">Le Pre-wedding</h2>
        <p class="price"><b>1 300 €</b><small>Séance · 3 h · 2 tenues</small></p>
        <p class="body">La tradition coréenne du portrait avant le mariage, en studio ou en extérieur.</p>
        <ul><li>Repérage &amp; moodboard</li><li>2 tenues, 2 décors</li><li>60 portraits + 3 moving portraits</li><li>Visuels pour vos faire-part</li></ul>
        <a href="contact.html?formule=prewedding" class="btn">Choisir <span class="arr">→</span></a>
      </article>
    </div>
  </div>
</section>

<section class="sec paper">
  <div class="wrap split">
    <div>
      <span class="eyebrow rv">À la carte</span>
      <h2 class="h2 rv d1">Les <span class="script">petits</span> nœuds en plus</h2>
      <div class="addons rv d2" style="grid-template-columns:1fr">
        <div><span>Heure supplémentaire<em>par opérateur·rice</em></span><b>180 €</b></div>
        <div><span>Bobine Super 8<em>3 min développées et scannées</em></span><b>450 €</b></div>
        <div><span>Album fine art<em>30 × 30, lin crème, 40 pages</em></span><b>690 €</b></div>
        <div><span>Livraison express<em>votre film en 3 semaines</em></span><b>350 €</b></div>
        <div><span>Déplacement hors Île-de-France / Séoul<em>sur devis, voyages inclus</em></span><b>devis</b></div>
      </div>
    </div>
    <figure class="duo rv d1">
      <img src="assets/img/color-bride-light.jpg" alt="Mariée près d'une fenêtre" loading="lazy">
      <img src="assets/img/still-mirror.jpg" alt="La mariée devant un miroir, noir et blanc" loading="lazy">
    </figure>
  </div>
</section>

<section class="sec" id="faq">
  <div class="wrap">
    <div class="center" style="margin-bottom:3rem"><span class="eyebrow no-line rv">Questions</span><h2 class="h2 rv d1" style="margin-top:1rem">Avant de <span class="script">dire oui</span></h2></div>
    <div class="faq rv d2">
      <details><summary>Combien de temps à l'avance faut-il réserver ?<i></i></summary><p>Nous filmons une trentaine de mariages par an. Les samedis de mai à septembre partent souvent 12 à 18 mois avant : écrivez-nous dès que vous avez la date.</p></details>
      <details><summary>Travaillez-vous en dehors de Séoul et Paris ?<i></i></summary><p>Oui, partout en France, en Corée et en Europe. Les frais de déplacement sont calculés au réel et indiqués dans le devis.</p></details>
      <details><summary>Quand recevons-nous notre film ?<i></i></summary><p>Les portraits arrivent en 4 semaines, le film en 8 à 10 semaines. Un aperçu d'une vingtaine d'images vous attend sous 72 h.</p></details>
      <details><summary>Peut-on choisir la musique du film ?<i></i></summary><p>Bien sûr. Nous vous proposons une sélection de morceaux sous licence, et nous pouvons intégrer vos vœux ou vos discours au montage.</p></details>
      <details><summary>Comment se passe le paiement ?<i></i></summary><p>30 % d'acompte à la signature pour bloquer la date, le solde un mois avant le mariage. Paiement en trois fois possible.</p></details>
      <details><summary>Vous collaborez avec notre wedding planner ?<i></i></summary><p>Avec plaisir : c'est même notre façon préférée de travailler. Voir notre page <a class="link" href="planners.html">Planners</a>.</p></details>
    </div>
  </div>
</section>

{final_cta('color-flowers.jpg')}
''' + FOOT

# ───────────────────────────── PLANNERS ─────────────────────────────
planners = head('Collab with planners · The Maedeup Studio',
                'Wedding planners : travaillons ensemble. Programme partenaires de The Maedeup Studio.', 'planners.html') + f'''
<section class="phero dark" style="padding-bottom:clamp(5rem,10vw,8rem)">
  <div class="wrap">
    <span class="eyebrow rv">Collab with planners</span>
    <h1 class="display rv d1">Deux métiers,<span class="script">un même</span>Jour J</h1>
    <p class="lead rv d2" style="color:rgba(248,245,240,.7)">Vous orchestrez la journée, nous la racontons. Wedding planners, décoratrices, lieux : nouons quelque chose ensemble.</p>
    <div class="rv d3" style="margin-top:2.6rem"><a href="contact.html?profil=planner" class="btn light">Devenir partenaire <span class="arr">→</span></a></div>
  </div>
</section>

<section class="dark" style="padding-bottom:clamp(4rem,8vw,6rem)">
  <div class="wrap">
    <div class="stats">
      <div class="rv"><b>38</b><span>Planners partenaires</span></div>
      <div class="rv d1"><b>72 h</b><span>Aperçu livré</span></div>
      <div class="rv d2"><b>10 %</b><span>Remise clients référés</span></div>
      <div class="rv d3"><b>∞</b><span>Images pour votre portfolio</span></div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap split">
    <figure class="rv"><img src="assets/img/still-dinner.jpg" alt="Couple à table lors de la réception, noir et blanc" loading="lazy" style="aspect-ratio:4/5"></figure>
    <div>
      <span class="eyebrow rv">Pourquoi nous</span>
      <h2 class="h2 rv d1">Une équipe qui <span class="script">suit</span> votre rétroplanning</h2>
      <p class="body rv d2">Nous nous calons sur votre déroulé, pas l'inverse. Brief commun, repérage du lieu avec vous, un seul interlocuteur le jour J, et jamais de trépied au milieu de la cérémonie.</p>
      <p class="body rv d2">Chaque mariage que nous filmons ensemble vous revient en images : sélection décor, détails de table, plans larges du lieu, libres de droits pour votre communication.</p>
      <a href="contact.html?profil=planner" class="btn rv d3">Proposer une collaboration <span class="arr">→</span></a>
    </div>
  </div>
</section>

<section class="sec paper">
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow rv">Comment ça marche</span><h2 class="h2 rv d1">Le rétroplanning <span class="script">partagé</span></h2></div></div>
    <ol class="steps light-steps">
      <li data-j="300" class="rv"><h3>Le brief commun</h3><p>Un appel à trois : vous, les mariés, nous. On aligne l'histoire et le ton.</p></li>
      <li data-j="90" class="rv d1"><h3>Le repérage</h3><p>Visite du lieu avec vous, plan lumière, emplacements, timing des moments clés.</p></li>
      <li data-j="7" class="rv d2"><h3>Le déroulé final</h3><p>Nous intégrons votre run-sheet minute par minute. Aucune surprise.</p></li>
      <li data-j="+3" class="rv d3"><h3>Vos images</h3><p>Sélection décor et ambiance livrée en 72 h pour vos réseaux.</p></li>
    </ol>
  </div>
</section>

<section class="sec">
  <div class="wrap quote">
    <figure class="rv"><img src="assets/img/still-wildflowers.jpg" alt="Couple dans un champ de fleurs sauvages" loading="lazy"></figure>
    <blockquote class="rv d1">
      <p>Ils comprennent un déroulé du premier coup d'œil et savent se rendre invisibles. Nos mariés repartent avec un film, et nous avec les plus belles images de nos décors.</p>
      <cite><b>Jour•J</b>Wedding planner partenaire</cite>
    </blockquote>
  </div>
</section>

{final_cta('still-toast.jpg')}
''' + FOOT

# ───────────────────────────── APPROCHE ─────────────────────────────
approche = head('Notre approche · The Maedeup Studio',
                'Notre approche du film de mariage : lumière naturelle, esthétique argentique, regards vrais.', 'approche.html') + f'''
<section class="phero ps">
  <div class="wrap">
    <div>
      <span class="eyebrow rv">Our approach</span>
      <h1 class="display rv d1">Filmer ce qui<span class="script">se noue</span></h1>
      <p class="lead rv d2">Nous ne mettons pas en scène votre mariage. Nous attendons la lumière, nous écoutons, et nous laissons les choses arriver devant l'objectif.</p>
    </div>
    <figure class="ph mask-in"><img src="assets/img/still-wall.jpg" alt="Couple appuyé contre un mur, lumière rasante"></figure>
  </div>
</section>

<section class="sec">
  <div class="wrap values">
    <article class="rv"><span class="kr" lang="ko">빛 · bit</span><h3>La lumière</h3><p>Naturelle avant tout. Nous construisons le planning de la journée autour des heures dorées, pas l'inverse.</p></article>
    <article class="rv d1"><span class="kr" lang="ko">결 · gyeol</span><h3>Le grain</h3><p>Une esthétique argentique : optiques anciennes, Super 8, étalonnage doux. Des images qui vieillissent bien.</p></article>
    <article class="rv d2"><span class="kr" lang="ko">진심 · jinsim</span><h3>La sincérité</h3><p>Pas de poses imposées. Quelques indications, beaucoup de patience, et des regards vrais.</p></article>
  </div>
</section>

<section class="sec dark">
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow rv">La méthode</span><h2 class="h2 rv d1">Le compte à rebours <span class="script">du Jour J</span></h2></div>
      <p class="body rv d2">Comme une production de cinéma : écriture, préparation, tournage, post-production.</p></div>
    <ol class="steps">
      <li data-j="365" class="rv"><h3>La rencontre</h3><p>Un café, une visio, vos photos préférées, vos films cultes. On cherche votre ton.</p></li>
      <li data-j="180" class="rv d1"><h3>Le scénario</h3><p>Moodboard partagé, repérages, plan lumière et liste des moments à ne pas manquer.</p></li>
      <li data-j="0" class="rv d2"><h3>Le tournage</h3><p>Deux opérateurs, du matériel léger, aucune lumière agressive. On se fait oublier.</p></li>
      <li data-j="+60" class="rv d3"><h3>La projection</h3><p>Montage, étalonnage, mixage. Puis une soirée pour découvrir votre film ensemble.</p></li>
    </ol>
  </div>
</section>

<section class="sec">
  <div class="wrap split rev">
    <figure class="rv"><img src="assets/img/color-window.jpg" alt="Couple contre une fenêtre, lumière naturelle" loading="lazy" style="aspect-ratio:4/5"></figure>
    <div>
      <span class="eyebrow rv">Le studio</span>
      <h2 class="h2 rv d1">Entre Séoul et <span class="script">Paris</span></h2>
      <p class="body rv d2">The Maedeup Studio est né d'une passion commune pour le cinéma coréen et la photographie argentique. Depuis 2019, nous filmons des mariages des deux côtés du monde, avec la même obsession : faire des images qui ressemblent à des souvenirs.</p>
      <p class="body rv d2">Notre nom vient du <em>maedeup</em>, l'art coréen du nœud décoratif. Chaque coffret que nous livrons est fermé par un ruban noué à la main.</p>
      <a href="histoires.html" class="link rv d3">Voir nos stories</a>
    </div>
  </div>
</section>

<section class="sec paper">
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow rv">L'équipe</span><h2 class="h2 rv d1">Trois regards</h2></div></div>
    <div class="team">
      <figure class="rv"><img src="assets/img/still-hanbok.jpg" alt="Portrait en noir et blanc" loading="lazy"><figcaption><b>Ha-eun Seo</b><span>Réalisatrice · Séoul</span></figcaption></figure>
      <figure class="rv d1"><img src="assets/img/still-white-suit.jpg" alt="Portrait en extérieur" loading="lazy"><figcaption><b>Louis Martel</b><span>Chef opérateur · Paris</span></figcaption></figure>
      <figure class="rv d2"><img src="assets/img/still-mirror.jpg" alt="Portrait au miroir" loading="lazy"><figcaption><b>Min-ji Park</b><span>Photographe · Séoul</span></figcaption></figure>
    </div>
  </div>
</section>

{final_cta('still-silhouette.jpg')}
''' + FOOT

# ───────────────────────────── CONTACT ─────────────────────────────
contact = head('Réserver · The Maedeup Studio', 'Vérifiez notre disponibilité pour votre date de mariage.', 'contact.html') + '''
<section class="phero" style="padding-bottom:2rem">
  <div class="wrap">
    <span class="eyebrow rv">Réserver</span>
    <h1 class="display rv d1">Racontez-nous<span class="script">votre</span>Jour J</h1>
  </div>
</section>

<section class="sec" style="padding-top:2rem">
  <div class="wrap contact-grid">
    <aside>
      <p class="lead rv">Quelques lignes suffisent. Nous répondons sous 48 h avec nos disponibilités et une proposition sur mesure.</p>
      <div class="countdown rv d1" aria-live="polite">
        <div class="j" id="jcount">J-<em>?</em></div>
        <p id="jlabel">Indiquez votre date</p>
      </div>
      <div class="coords rv d2">
        <div><span>Écrire</span><a href="mailto:hello@themaedeupstudio.com">hello@themaedeupstudio.com</a></div>
        <div><span>Studio Séoul</span><p>Seongsu-dong, Seongdong-gu</p></div>
        <div><span>Studio Paris</span><p>Rue de Charonne, 11ᵉ</p></div>
      </div>
    </aside>

    <div>
      <form id="booking" class="form rv d1" novalidate>
        <div class="field"><label for="prenoms">Vos prénoms</label><input id="prenoms" name="prenoms" required autocomplete="name" placeholder="Hana & Joon"></div>
        <div class="field"><label for="email">E-mail</label><input id="email" name="email" type="email" required autocomplete="email" placeholder="vous@exemple.com"></div>
        <div class="field"><label for="date">Date du mariage</label><input id="date" name="date" type="date" required></div>
        <div class="field"><label for="lieu">Lieu</label><input id="lieu" name="lieu" placeholder="Ville, domaine…"></div>
        <fieldset class="field full"><legend>Ce qui vous intéresse</legend>
          <div class="chips">
            <label><input type="checkbox" name="formule" value="teaser"><span>Le Teaser</span></label>
            <label><input type="checkbox" name="formule" value="cinema"><span>Le Cinéma</span></label>
            <label><input type="checkbox" name="formule" value="prewedding"><span>Pre-wedding</span></label>
            <label><input type="checkbox" name="formule" value="super8"><span>Super 8</span></label>
            <label><input type="checkbox" name="formule" value="album"><span>Album fine art</span></label>
          </div>
        </fieldset>
        <fieldset class="field full"><legend>Vous êtes</legend>
          <div class="chips">
            <label><input type="radio" name="profil" value="couple" checked><span>Les futurs mariés</span></label>
            <label><input type="radio" name="profil" value="planner"><span>Wedding planner</span></label>
            <label><input type="radio" name="profil" value="lieu"><span>Un lieu de réception</span></label>
          </div>
        </fieldset>
        <div class="field"><label for="invites">Nombre d'invités</label>
          <select id="invites" name="invites"><option>Moins de 30</option><option selected>30 à 80</option><option>80 à 150</option><option>Plus de 150</option></select></div>
        <div class="field"><label for="source">Comment nous avez-vous connus ?</label>
          <select id="source" name="source"><option>Instagram</option><option>Wedding planner</option><option>Bouche-à-oreille</option><option>Autre</option></select></div>
        <div class="field full"><label for="msg">Votre histoire</label><textarea id="msg" name="msg" placeholder="Comment vous êtes-vous rencontrés ? Quels films aimez-vous ?"></textarea></div>
        <div class="full" style="display:flex;justify-content:space-between;align-items:center;gap:1.5rem;flex-wrap:wrap">
          <p class="note">Formulaire de démonstration : aucune donnée n'est envoyée.</p>
          <button class="btn solid" type="submit">Envoyer <span class="arr">→</span></button>
        </div>
      </form>
      <div class="form-ok" tabindex="-1" role="status">
        <h2 class="h2">Merci, <span class="script" id="ok-name"></span></h2>
        <p class="body" style="margin:1rem auto 0">Votre message est bien noué. Nous revenons vers vous sous 48 h avec nos disponibilités.</p>
      </div>
    </div>
  </div>
</section>

<script>
/* pré-sélection depuis les liens des formules (?formule=… / ?profil=…) */
(() => { const q = new URLSearchParams(location.search);
  const f = q.get('formule'); if (f) { const i = document.querySelector(`input[name=formule][value="${CSS.escape(f)}"]`); if (i) i.checked = true; }
  const p = q.get('profil'); if (p) { const i = document.querySelector(`input[name=profil][value="${CSS.escape(p)}"]`); if (i) i.checked = true; }
})();
</script>
''' + FOOT

pages = {'index.html': index, 'histoires.html': histoires, 'mariage.html': mariage,
         'planners.html': planners, 'approche.html': approche, 'contact.html': contact}
import re as _re
from _i18n_core import walk
from _i18n_table import T

ACUR = ' aria-current="true"'
LANGS = [('fr', 'FR', 'Français'), ('ko', 'KO', '한국어'), ('en', 'EN', 'English')]
PAGE_RE = _re.compile(r'href="(index|histoires|mariage|planners|approche|contact)\.html([?#][^"]*)?"')
missing = set()

def fname(name, lang):
    return name if lang == 'fr' else name.replace('.html', f'.{lang}.html')

def switch(name, lang, cls):
    items = ''.join(
        f'<a href="{fname(name, l)}" hreflang="{l}" lang="{l}" title="{full}"'
        f'{ACUR if l == lang else ""}>{short}</a>'
        for l, short, full in LANGS)
    label = {'fr': 'Choisir la langue', 'en': 'Choose language', 'ko': '언어 선택'}[lang]
    return f'<div class="{cls}" role="group" aria-label="{label}">{items}</div>'

for name, html in pages.items():
    html = html.replace('__VER__', str(VER))
    for lang, _, _ in LANGS:
        out = html
        if lang != 'fr':
            idx = 0 if lang == 'en' else 1
            def tr(s):
                if s in T: return T[s][idx]
                missing.add(s); return s
            out = walk(out, tr)
            out = PAGE_RE.sub(lambda m: f'href="{fname(m.group(1) + ".html", lang)}{m.group(2) or ""}"', out)
        alt = '\n'.join(f'<link rel="alternate" hreflang="{l}" href="{fname(name, l)}">' for l, _, _ in LANGS)
        out = (out.replace('__HL__', lang).replace('__ALT__', alt)
                  .replace('__LANG__', switch(name, lang, 'lang'))
                  .replace('__LANGM__', switch(name, lang, 'lang lang-m')))
        (ROOT / fname(name, lang)).write_text(out, encoding='utf-8')
    print('✓', name, '+ en + ko')

import string
real_missing = sorted(m for m in missing if any(c.isalpha() for c in m) and m not in (
    'width=device-width, initial-scale=1',))
print('Segments non traduits :', len(real_missing))
for m in real_missing: print('  ·', m[:110])
