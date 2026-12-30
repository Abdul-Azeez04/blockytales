"""Builds the Blocky Tales Studio static site: python3 build.py"""
from html import escape as e

YT = 'https://www.youtube.com/@blockytalesstudioofficial'
CH = YT + '/shorts'
RING = 'https://youtube.com/shorts/mZk3I_WUCSo'
FLOOR = 'https://youtube.com/shorts/H3_t9eLvIS8'
TT = 'https://www.tiktok.com/@blockytalesstudio'
IG = 'https://www.instagram.com/blockytalesstudio'
FB = 'https://www.facebook.com/profile.php?id=61597909164616'
SITE = 'https://blockytales.vercel.app'
LAMP = 'https://youtube.com/shorts/16hpGzAX8mc'
MSG = 'https://m.me/61597909164616'
SUB = YT + '?sub_confirmation=1'
MAIL = 'azeezadeyinka56@gmail.com'

EPISODES = [
    dict(num='37', standalone=True, title='The Town Where Puddles Were Doors', rule='Every puddle is a door. When a puddle dries up, its door closes for good.', len='1:32', kind='new', img='https://i.ytimg.com/vi/hvVRjLF5CSU/oardefault.jpg', alt='A boy jumping into a glowing puddle in a town square', yt='hvVRjLF5CSU', href='https://youtube.com/shorts/hvVRjLF5CSU', cta='Watch now ▶'),
    dict(num='36', standalone=True, title='The Town Where Snowmen Walked Until Spring', rule='The first snowfall brings every snowman to life. One minute of sun, and they melt.', len='1:32', kind='feels', img='https://i.ytimg.com/vi/ujmsyVfYWsY/oardefault.jpg', alt='A tiny snowman walking under a row of umbrellas across a sunny square', yt='ujmsyVfYWsY', href='https://youtube.com/shorts/ujmsyVfYWsY', cta='Watch now ▶'),
    dict(num='35', standalone=True, title='The Town Where the Houses Walked at Night', rule='At midnight every house stands up on chicken legs and goes for a walk.', len='1:33', kind='feels', img='https://i.ytimg.com/vi/zWttkQkfcgY/oardefault.jpg', alt='A house on two giant chicken legs walking down a foggy street at night', yt='zWttkQkfcgY', href='https://youtube.com/shorts/zWttkQkfcgY', cta='Watch now ▶'),
    dict(num='34', standalone=True, title='The Town With a Zipper Down Main Street', rule='Every street is two floating halves, zipped shut every night.', len='1:32', kind='mystery', img='https://i.ytimg.com/vi/cWo-IKmP0-4/oardefault.jpg', alt='A giant brass zipper running down the middle of a floating canal street', yt='cWo-IKmP0-4', href='https://youtube.com/shorts/cWo-IKmP0-4', cta='Watch now ▶'),
    dict(num='33', standalone=True, title='The Town Where Rain Fell Up', rule='At noon, every uncovered puddle rains straight up for one minute.', len='1:40', kind='feels', img='https://i.ytimg.com/vi/fyHF_Xf9dks/oardefault.jpg', alt='A boy holding his umbrella upside down over a puddle as the water rises up', yt='fyHF_Xf9dks', href='https://youtube.com/shorts/fyHF_Xf9dks', cta='Watch now ▶'),
    dict(num='32', standalone=True, title='The Town on the Sleeping Turtle', rule='The hill is a sleeping turtle. Never dig deeper than your knee.', len='1:35', kind='mystery', img='https://i.ytimg.com/vi/Lc8_3sY_mC8/oardefault.jpg', alt='A colourful blocky town sitting on the shell of a giant sleeping turtle', yt='Lc8_3sY_mC8', href='https://youtube.com/shorts/Lc8_3sY_mC8', cta='Watch now ▶'),
    dict(num='31', standalone=True, title='The Town Where Paintings Came Alive at Midnight', rule='Whatever you paint on your door comes alive at midnight to guard your house.', len='1:39', kind='feels', img='https://i.ytimg.com/vi/8_QfnCJw3nc/oardefault.jpg', alt='Lily beside her front door painted with nine little cats at night', yt='8_QfnCJw3nc', href='https://youtube.com/shorts/8_QfnCJw3nc', cta='Watch now ▶'),
    dict(num='30', title='The Rabbit Who Fell Off the Moon', rule='A rabbit on the moon pounds rice cakes every night. Tonight he fell.', len='1:19', kind='feels', img='https://i.ytimg.com/vi/BgTg9RG2mJs/oardefault.jpg', alt='A girl looking up at a full moon with an empty rabbit shape on it', yt='BgTg9RG2mJs', href='https://youtube.com/shorts/BgTg9RG2mJs', cta='Watch now ▶'),
    dict(num='29', title="In This Town: Don't Let Go", rule='Nobody lets go of their balloon. Let go, and you\'re gone.', len='1:53', kind='mystery', img='https://i.ytimg.com/vi/1rN2kP_djms/oardefault.jpg', alt='A girl in a patterned jacket holding a yellow balloon on a busy town street', yt='1rN2kP_djms', href='https://youtube.com/shorts/1rN2kP_djms', cta='Watch now ▶'),
    dict(num='28', title='The Hundred-Year Umbrella', rule='The things nobody wanted anymore wake up on their own legs.', len='1:23', kind='mystery', img='https://i.ytimg.com/vi/sxjo8dJ059o/oardefault.jpg', alt='A small umbrella walking down the street by itself at night', yt='sxjo8dJ059o', href='https://youtube.com/shorts/sxjo8dJ059o', cta='Watch now ▶'),
    dict(num='27', title='The Midnight Helper', rule='Leave a bowl of cream by the door, and your chores are done by morning.', len='1:41', kind='mystery', img='https://i.ytimg.com/vi/yGU7gtnN-h4/oardefault.jpg', alt='A bowl of cream left by the front door at midnight', yt='yGU7gtnN-h4', href='https://youtube.com/shorts/yGU7gtnN-h4', cta='Watch now ▶'),
    dict(num='26', title='The Bells Under the Lake', rule='A town lies under the lake, and its bell only rings when somebody needs help.', len='1:40', kind='feels', img='https://i.ytimg.com/vi/CKDepxsqxsk/oardefault.jpg', alt='Lanterns glowing over the dark lake at night', yt='CKDepxsqxsk', href='https://youtube.com/shorts/CKDepxsqxsk', cta='Watch now ▶'),
    dict(num='25', title='The Orange Moon Fair', rule='A fair only appears when the moon turns orange, and some kids who go in stay forever.', len='1:27', kind='mystery', img='https://i.ytimg.com/vi/knRFzjlCuxg/oardefault.jpg', alt='Glowing lanterns at the Orange Moon Fair', yt='knRFzjlCuxg', href='https://youtube.com/shorts/knRFzjlCuxg', cta='Watch now ▶'),
    dict(num='24', title='The Thirteenth Bell', rule='The tower bell rings twelve times every midnight. One night it rang thirteen.', len='1:25', kind='mystery', img='https://i.ytimg.com/vi/hiFD3gPRG4U/oardefault.jpg', alt='The town clock tower at midnight', yt='hiFD3gPRG4U', href='https://youtube.com/shorts/hiFD3gPRG4U', cta='Watch now ▶'),
    dict(num='23', title='The Framed Friend (Part 2)', rule='Every clue pointed to Lily… so who REALLY stole the trophy?', len='1:36', kind='mystery', img='https://i.ytimg.com/vi/zr8iCCTLKCk/oardefault.jpg', alt='The class detective holding a suspicious receipt', yt='zr8iCCTLKCk', href='https://youtube.com/shorts/zr8iCCTLKCk', cta='Watch now ▶'),
    dict(num='22', title='The Framed Friend (Part 1)', rule='Someone stole the class trophy, and every clue points to my best friend.', len='1:25', kind='mystery', img='https://i.ytimg.com/vi/N3Wkh_De11A/oardefault.jpg', alt='The class trophy on the classroom shelf', yt='N3Wkh_De11A', href='https://youtube.com/shorts/N3Wkh_De11A', cta='Watch now ▶'),
    dict(num='21', title='The Kindness Number', rule='Everyone has a number that counts every kind thing they did today.', len='1:29', kind='feels', img='https://i.ytimg.com/vi/L5dj6a-Jdrs/oardefault.jpg', alt='A kid with a kindness number floating over his head', yt='L5dj6a-Jdrs', href='https://youtube.com/shorts/L5dj6a-Jdrs', cta='Watch now ▶'),
    dict(num='20', title='The Backwards Fountain', rule='The fountain grants wishes… backwards.', len='1:25', kind='mystery', img='https://i.ytimg.com/vi/JhFunqUo1Dw/oardefault.jpg', alt='The wishing fountain in the town park', yt='JhFunqUo1Dw', href='https://youtube.com/shorts/JhFunqUo1Dw', cta='Watch now ▶'),
    dict(num='19', title='The Mood Cloud', rule='Everyone has a little cloud that shows exactly how they feel.', len='1:33', kind='feels', img='https://i.ytimg.com/vi/iYR_wRGrtwU/oardefault.jpg', alt='A kid with a storm cloud over her head', yt='iYR_wRGrtwU', href='https://youtube.com/shorts/iYR_wRGrtwU', cta='Watch now ▶'),
    dict(num='18', title='The Laugh Lift', rule='When you laugh, you float. The harder you laugh, the higher you go.', len='1:36', kind='feels', img='https://i.ytimg.com/vi/0jvaMyzzm4g/oardefault.jpg', alt='A kid floating over town from laughing', yt='0jvaMyzzm4g', href='https://youtube.com/shorts/0jvaMyzzm4g', cta='Watch now ▶'),
    dict(num='17', title='The Secret Bubbles', rule='Every secret floats out of you in a bubble.', len='1:33', kind='feels', img='https://i.ytimg.com/vi/fXBfqRPC4KE/oardefault.jpg', alt='A secret bubble floating over the street', yt='fXBfqRPC4KE', href='https://youtube.com/shorts/fXBfqRPC4KE', cta='Watch now ▶'),
    dict(num='16', title='The Sorry Garden', rule='Every time you say sorry, a flower grows where you stand.', len='1:47', kind='feels', img='https://i.ytimg.com/vi/j7ZUDAMTsCk/oardefault.jpg', alt='Kids in a street of front gardens', yt='j7ZUDAMTsCk', href='https://youtube.com/shorts/j7ZUDAMTsCk', cta='Watch now ▶'),
    dict(num='15', title='The Edge Coin', rule='Everybody flips a lucky coin for every decision.', len='1:45', kind='mystery', img='https://i.ytimg.com/vi/e2qqwgpNJhk/oardefault.jpg', alt='A kid holding a coin that landed on its edge', yt='e2qqwgpNJhk', href='https://youtube.com/shorts/e2qqwgpNJhk', cta='Watch now ▶'),
    dict(num='14', title='The Lie Inch', rule='Every lie you tell makes you one inch shorter.', len='1:38', kind='feels', img='https://i.ytimg.com/vi/9F_1b0bC13w/oardefault.jpg', alt='Kids being measured at the door', yt='9F_1b0bC13w', href='https://youtube.com/shorts/9F_1b0bC13w', cta='Watch now ▶'),
    dict(num='13', title='The Echo Hour', rule='Everything you say comes back one hour later, out loud.', len='1:42', kind='mystery', img='echo-hour.jpg', alt='The clock tower in the town square', yt='KhiN-a3ELhE', href='https://youtube.com/shorts/KhiN-a3ELhE', cta='Watch now ▶'),
    dict(num='12', title='The Weather Jar', rule='Every family gets one jar of weather a year.', len='1:53', kind='feels', img='weather-jar.jpg', alt='A boy holding his family’s empty weather jar', yt='aeJ6lCiT5kU', href='https://youtube.com/shorts/aeJ6lCiT5kU', cta='Watch now ▶'),
    dict(num='11', title='Lost and Found', rule='Anything you lose turns up at the Lost and Found by morning.', len='2:03', kind='feels', img='lost-and-found.jpg', alt='A teddy bear waiting on a Lost and Found shelf', yt='4GPpOiQJc_c', href='https://youtube.com/shorts/4GPpOiQJc_c', cta='Watch now ▶'),
    dict(num='10', title='The Blank Stone', rule='At twelve, you pull a stone that says your job forever.', len='1:50', kind='feels', img='blank-stone.jpg', alt='Kids gathered around the stone well in the town square', yt='ahq-6j265C8', href='https://youtube.com/shorts/ahq-6j265C8', cta='Watch now ▶'),
    dict(num='9', title='The Lamplighter', rule='You only walk where the streetlights are on.', len='1:45', kind='mystery', img='lamplighter.jpg', alt='The Lamplighter on a rooftop at night', yt='16hpGzAX8mc', href=LAMP, cta='Watch now ▶'),
    dict(num='8', title='Floor Zero', rule='In my building, nobody ever presses floor zero.', len='1:49', kind='mystery', img='floor-zero.jpg', alt='The Pell Tower lobby and its elevator', yt='H3_t9eLvIS8', href=FLOOR, cta='Watch now ▶'),
    dict(num='7', title='The Third Ring', rule='Never answer the door on the third ring.', len='1:39', kind='mystery', img='ring-street.jpg', alt='Theo’s street at dusk with the mail van', yt='mZk3I_WUCSo', href=RING, cta='Watch now ▶'),
    dict(num='6', title='Tomorrow’s Footprints', rule='You can see tomorrow’s footprints the night before.', len='1:26', kind='mystery', img='footprints.jpg', alt='Kai in his orange hoodie on the street where the footprints appear', yt='oMu0qu9i90E', href='https://youtube.com/shorts/oMu0qu9i90E', cta='Watch now ▶'),
    dict(num='5', title='The Girl With No Shadow', rule='Everyone has a shadow. Everyone except Luna.', len='2:32', kind='mystery', img='no-shadow.jpg', alt='Luna with her friend in town, with no shadow', yt='LMwswuGDAUs', href='https://youtube.com/shorts/LMwswuGDAUs', cta='Watch now ▶'),
    dict(num='4', title='The Frozen Minute', rule='Every night at 9:00, the whole town freezes.', len='2:49', kind='mystery', img='frozen-minute.jpg', alt='The frozen-minute counter over a smiling kid in the square', yt='T1vZsLYr9dM', href='https://youtube.com/shorts/T1vZsLYr9dM', cta='Watch now ▶'),
    dict(num='3', title='The Last Color', rule='Every broken promise steals a color forever.', len='1:19', kind='feels', img='last-color.jpg', alt='A worried boy in a town that has turned grey', yt='XS05BYvSNzU', href='https://youtube.com/shorts/XS05BYvSNzU', cta='Watch now ▶'),
    dict(num='2', title='The Cloud', rule='When you’re sad, a rain cloud follows you.', len='1:42', kind='feels', img='cloud.jpg', alt='Kai standing under his own rain cloud', yt='UTIR7zfERzY', href='https://youtube.com/shorts/UTIR7zfERzY', cta='Watch now ▶'),
    dict(num='1', title='The Number', rule='Everyone can see how liked you are.', len='1:51', kind='feels', img='number.jpg', alt='A crowd with like-counts floating over their heads', yt='kproA3Ba0qo', href='https://youtube.com/shorts/kproA3Ba0qo', cta='Watch now ▶'),
]
TAGS = {'new': ('NEW', '#FFD23F'), 'soon': ('COMING SOON', '#B9A3FF'), 'mystery': ('MYSTERY', '#7FD3FF'), 'feels': ('FEELS', '#FF9EC7')}

def head(title, desc, path):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}/og-image.jpg">
<meta property="og:url" content="{SITE}{path}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#160832">
<link rel="icon" type="image/png" href="/favicon.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Organization","name":"Blocky Tales Studio","url":"{SITE}","logo":"{SITE}/logo.png","sameAs":["{YT}","{TT}","{IG}","{FB}"]}}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>'''

def nav(cur):
    def l(href, name):
        c = ' aria-current="page"' if name == cur else ''
        return f'<a href="{href}"{c}>{name}</a>'
    return f'''<header class="site-header"><nav class="wrap nav" aria-label="Main">
<a class="brand display" href="/"><img src="/logo.png" alt="" width="48" height="48">BLOCKY TALES</a>
<div class="links">{l('/', 'Home')}{l('/episodes', 'Episodes')}{l('/about', 'About')}
<a class="btn btn-sm yellow" href="{YT}">Watch on YouTube</a></div>
</nav></header>'''

def socials():
    items = [('yt', 'YouTube', '@blockytalesstudioofficial', YT), ('tt', 'TikTok', '@blockytalesstudio', TT), ('ig', 'Instagram', '@blockytalesstudio', IG), ('fb', 'Facebook', 'Blocky Tales Studio', FB)]
    return '<div class="socials">' + ''.join(f'<a class="social {c}" href="{h}"><b>{n}</b><span>{e(t)}</span></a>' for c, n, t, h in items) + '</div>'

FOOT = f'''<footer><div class="wrap foot"><span>© 2026 Blocky Tales Studio. Original animated stories.</span>
<span>Fan-made content. Not affiliated with or endorsed by Roblox Corporation.</span>
<span>Business &amp; collabs: <a href="/about#contact">send us a message</a> or <a href="{MSG}">chat on Messenger</a></span></div></footer>
<a class="chat-fab" href="{MSG}" aria-label="Chat with us on Messenger"><svg aria-hidden="true" width="26" height="26" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2C6.4 2 2 6.1 2 11.3c0 2.9 1.4 5.5 3.7 7.2V22l3.4-1.9c.9.3 1.9.4 2.9.4 5.6 0 10-4.1 10-9.3S17.6 2 12 2zm1 12.5-2.6-2.7-5 2.7 5.5-5.8 2.6 2.7 4.9-2.7-5.4 5.8z"/></svg><span>Chat</span></a>
<dialog class="player" aria-label="Episode player"><div class="player-box"><div class="player-head"><b class="display" data-ptitle></b><button type="button" class="player-x" aria-label="Close">✕</button></div>
<div class="player-frame"></div><a class="player-yt" href="#" data-plink>Open on YouTube to like &amp; subscribe →</a></div></dialog>
<script src="/main.js" defer></script>
</body></html>'''

def card(ep, wide=False):
    tag, bg = TAGS[ep['kind']]
    play = '<span class="play" aria-hidden="true"><svg width="26" height="26" viewBox="0 0 24 24" fill="currentColor"><path d="M8 5l12 7-12 7z"/></svg></span>' if ep.get('yt') else ''
    media = f'<div class="card-media"><img src="{ep["img"] if ep["img"].startswith("http") else "/"+ep["img"]}" alt="{e(ep["alt"])}" width="600" height="800" loading="lazy"><span class="tag" style="background:{bg}">{tag}</span>{play}</div>'
    meta = f'<div><span class="tag" style="background:{bg}">{tag}</span> <span class="meta">{(ep["len"] if ep.get("standalone") else "Episode " + ep["num"] + " · " + ep["len"])}</span></div>' if wide else ''
    yt = f' data-yt="{ep["yt"]}" data-title="{e(ep["title"])}"' if ep.get('yt') else ''
    return f'''<a class="card{' wide' if wide else ''}" href="{ep['href']}" data-kind="{ep['kind']}"{yt}>{media}<div class="card-body">{meta}
<h3 class="card-title display">{e(ep['title'])}</h3><p class="rule"><strong>The rule:</strong> {e(ep['rule'])}</p><span class="cta">{e(ep['cta'])}</span></div></a>'''

def home():
    latest = [EPISODES[0], EPISODES[1], EPISODES[2]]
    older = EPISODES[3:]
    return head('Blocky Tales Studio – Weird-town Roblox stories', 'Every town has one rule. Someone always breaks it. Short weird-town Roblox stories and multi-part mysteries, new almost every day.', '/') + nav('Home') + f'''
<main id="main">
<section class="checker bb"><div class="wrap hero">
<div class="hero-copy">
<span class="pill">NEW EPISODE EVERY WEEK</span>
<h1 class="h1 display">Every town has <span style="color:#FFD23F">one rule.</span> Someone always breaks it.</h1>
<p class="lead">Weird-town Roblox stories in 90 seconds. Never answer the third ring. Never press floor zero. Never step out of the light. Then watch what happens when someone does.</p>
<div style="display:flex;flex-wrap:wrap;gap:16px;padding-top:8px">
<a class="btn yellow" href="https://youtube.com/shorts/hvVRjLF5CSU" data-yt="hvVRjLF5CSU" data-title="The Town Where Puddles Were Doors"><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="currentColor"><path d="M7 4l13 8-13 8z"/></svg>Watch the latest</a>
<a class="btn red" href="{SUB}">Subscribe on YouTube</a></div>
</div>
<div class="hero-art"><a class="phone" href="{RING}" data-yt="mZk3I_WUCSo" data-title="The Third Ring" aria-label="Play The Third Ring">
<video src="/teaser.mp4" poster="/teaser.jpg" autoplay muted loop playsinline preload="metadata" width="432" height="768" aria-hidden="true"></video>
<span class="phone-cta"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M8 5l12 7-12 7z"/></svg>Watch The Third Ring</span></a>
<img class="sticker" src="/theo.jpg" alt="" width="600" height="800"></div>
</div></section>

<section class="section" style="padding-bottom:40px"><div class="wrap">
<div class="row-head"><div><p class="eyebrow">Latest towns</p><h2 class="h2 display">Pick a town. Learn its rule.</h2></div><a href="/episodes" style="font-weight:700;font-size:17px">See every episode →</a></div>
<div class="grid">{''.join(card(x) for x in latest)}</div>
</div></section>

<section style="padding:40px 0 96px"><div class="wrap">
<h3 class="display" style="font-size:24px;color:#fff;margin-bottom:20px">More towns</h3>
<div class="minis">{''.join(f'<a class="mini" href="{x["href"]}" data-yt="{x["yt"]}" data-title="{e(x["title"])}"><img src="{x["img"] if x["img"].startswith("http") else "/"+x["img"]}" alt="" width="600" height="800" loading="lazy"><div><b>{e(x["title"])}</b><span>{e(x["rule"])}</span></div></a>' for x in older)}</div>
</div></section>

<section class="checker bt bb"><div class="wrap section split">
<div><img class="shot" src="/cutaway.jpg" alt="Cross-section showing the Floor Zero tower built underground" width="600" height="800"></div>
<div class="wide-col"><p class="eyebrow">How every episode works</p><h2 class="h2 display">Three steps. One twist.</h2>
<div class="steps">
<div class="step"><span class="badge display">1</span><div><h3>A new town</h3><p>Every episode drops you into a different place: a street, a tower, a market lit by lamps.</p></div></div>
<div class="step"><span class="badge display">2</span><div><h3>One strange rule</h3><p>Everyone follows it. Nobody asks why. Kids practise it in gym class.</p></div></div>
<div class="step"><span class="badge display">3</span><div><h3>Someone breaks it</h3><p>A brother, a cousin, a best friend. Then the twist shows what the rule was really hiding.</p></div></div>
</div></div>
</div></section>

<section class="section"><div class="wrap"><div class="panel" data-poll>
<h2 class="display" style="font-size:clamp(28px,3.6vw,44px);color:#fff;text-shadow:4px 4px 0 #000">Would YOU break the rule?</h2>
<p style="margin:0;font-size:18px;color:#F1E9FF">Pick one. Then tell us why in the comments of the episode.</p>
<div class="choices">
<button class="choice" type="button" aria-pressed="false" data-line="You opened the door. Through the peephole you see your own face, crying." data-href="{RING}">Answer the third ring</button>
<button class="choice" type="button" aria-pressed="false" data-line="The doors close. The voice says your name, very calmly." data-href="{FLOOR}">Press floor zero</button>
<button class="choice" type="button" aria-pressed="false" data-line="Click. The lamp goes dark behind you. Somewhere, a friend whispers: run left." data-href="{LAMP}">Step out of the light</button>
</div>
<div class="answer" hidden aria-live="polite"><p></p><a class="btn btn-sm yellow" href="{LAMP}">Watch what happens</a></div>
</div></div></section>

<section class="bt" style="background:#1d0b45"><div class="wrap section center">
<img src="/logo.png" alt="" width="120" height="120" style="border-radius:24px;border:4px solid #000;box-shadow:6px 6px 0 #000" loading="lazy">
<h2 class="h2 display">Follow for the next town</h2>
<p class="lead" style="margin:0">New episodes almost every day. YouTube gets every episode first, so subscribe there.</p>
{socials()}
</div></section>
</main>''' + FOOT

def episodes():
    filters = ''.join(f'<button class="filter" type="button" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{n}</button>' for k, n in [('all', 'All towns'), ('new', 'New'), ('mystery', 'Mystery'), ('feels', 'Feels')])
    return head('Episodes – Blocky Tales Studio', 'Every Blocky Tales town and its strange rule, from The Number to The Framed Friend.', '/episodes') + nav('Episodes') + f'''
<main id="main">
<section class="checker bb"><div class="wrap" style="padding-top:72px;padding-bottom:64px;display:flex;flex-direction:column;gap:20px">
<p class="eyebrow" style="margin:0">The town map</p>
<h1 class="h1 display" style="font-size:clamp(40px,5.5vw,72px)">Every town. Every rule.</h1>
<p class="lead">Thirty-seven stories so far, each one under 3 minutes. Start anywhere: every story stands on its own, and every one ends with a question for you.</p>
<div class="filters" role="group" aria-label="Filter episodes">{filters}</div>
</div></section>
<section style="padding:64px 0 96px"><div class="wrap">
<p style="margin:0 0 28px;color:#B9A8E8" aria-live="polite">Showing <span data-count>{len(EPISODES)}</span> towns</p>
<div class="grid" data-episodes>{''.join(card(x, True) for x in EPISODES)}</div>
</div></section>
<section class="bt" style="background:#1d0b45"><div class="wrap" style="padding-top:72px;padding-bottom:72px;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:28px">
<div style="flex:1 1 420px"><h2 class="display" style="font-size:clamp(28px,3.4vw,40px);color:#fff">Got a town rule for us?</h2>
<p style="margin:10px 0 0;font-size:17px;color:#D2C4FA">Comment your strangest rule on any episode. The best ones become real episodes.</p></div>
<a class="btn yellow" href="{YT}">Comment on YouTube</a></div></section>
</main>''' + FOOT

def about():
    facts = [('28', 'stories so far', '#FFD23F'), ('5', 'platforms, one story', '#B9A3FF'), ('&lt;3 min', 'per episode', '#7FD3FF'), ('Daily', 'new episodes', '#FF9EC7')]
    steps = [('Find the rule', 'A normal thing, twisted: doorbells, elevators, streetlights. The rule has to be strange enough to stop your scroll.'),
             ('Write the town', 'Funny details, a family to care about, a countdown, and a twist that answers the very first line.'),
             ('Build it in 3D', 'Every street, character and outfit is built and lit by hand, then filmed shot by shot.'),
             ('Voice, sound, captions', 'Narration, music and sound effects are mixed, and big one-word captions make it easy to follow on a phone.')]
    return head('About – Blocky Tales Studio', 'Blocky Tales Studio makes short animated stories about towns with one strange rule.', '/about') + nav('About') + f'''
<main id="main">
<section class="checker bb"><div class="wrap hero" style="padding-bottom:80px">
<div class="hero-copy"><p class="eyebrow" style="margin:0">About the studio</p>
<h1 class="h1 display" style="font-size:clamp(40px,5.2vw,68px)">We build towns with one strange rule.</h1>
<p class="lead">Blocky Tales Studio makes short animated stories in a blocky, Roblox-inspired style. Each one is a new town, a rule everyone obeys, and the day someone finally breaks it. Funny on the surface, a little creepy underneath, with a twist you'll want to argue about in the comments.</p></div>
<div style="flex:1 1 320px;display:flex;justify-content:center"><img src="/logo.png" alt="Blocky Tales Studio logo" width="340" height="340" style="border:4px solid #000;border-radius:28px;box-shadow:12px 12px 0 #000;transform:rotate(2deg)"></div>
</div></section>
<section style="padding:88px 0 40px"><div class="wrap facts">{''.join(f'<div class="fact" style="background:{c}"><b>{b}</b><span>{l}</span></div>' for b, l, c in facts)}</div></section>
<section style="padding:56px 0 88px"><div class="wrap">
<p class="eyebrow">How an episode gets made</p><h2 class="h2 display" style="margin-bottom:36px">From one weird rule to your feed</h2>
<div class="facts">{''.join(f'<div class="box" style="background:#241052;flex:none;padding:26px 24px;border-width:3px;box-shadow:7px 7px 0 #000;gap:12px"><span class="badge display">{i + 1}</span><h3 style="font-size:21px;color:#fff">{t}</h3><p style="color:#D2C4FA">{d}</p></div>' for i, (t, d) in enumerate(steps))}</div>
</div></section>
<section class="checker bt bb"><div class="wrap section boxes">
<div class="box" style="background:#7B3FE4"><h2 class="display" style="font-size:34px;color:#fff;text-shadow:3px 3px 0 #000">Work with us</h2>
<p style="color:#F1E9FF">Brand stories, sponsored towns and creator collabs. If your idea fits a world with one strange rule, we'd love to hear it.</p>
<div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:8px"><a class="btn yellow" href="#contact">Send a message</a><a class="btn white" href="{MSG}">Chat on Messenger</a></div></div>
<div class="box" style="background:#241052"><h2 class="display" style="font-size:34px;color:#fff">The small print</h2>
<p style="color:#D2C4FA">Every story, character and town is original to Blocky Tales Studio. Our animation is made in a blocky style inspired by Roblox.</p>
<p style="color:#D2C4FA">Blocky Tales Studio is fan-made and is not affiliated with, sponsored or endorsed by Roblox Corporation.</p></div>
</div></section>
<section id="contact" class="section"><div class="wrap contact">
<div class="contact-copy"><p class="eyebrow">Contact</p><h2 class="h2 display">Send us a message</h2>
<p class="lead" style="margin:0">Collabs, sponsored towns, a rule you want to see, or just hello. It comes straight to the studio inbox, and we reply by email.</p>
<a class="btn white" href="{MSG}" style="align-self:flex-start">Or chat on Messenger</a></div>
<form class="form" action="https://formsubmit.co/{MAIL}" method="POST" data-ajax="https://formsubmit.co/ajax/{MAIL}">
<input type="hidden" name="_subject" value="New message from blockytales.vercel.app">
<input type="hidden" name="_next" value="{SITE}/thanks">
<input type="hidden" name="_template" value="box">
<input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
<label>Your name<input name="name" required maxlength="80" autocomplete="name"></label>
<label>Your email<input type="email" name="email" required maxlength="120" autocomplete="email"></label>
<label>What's it about?<select name="topic"><option>Collab or sponsorship</option><option>A town rule idea</option><option>Feedback on an episode</option><option>Something else</option></select></label>
<label>Message<textarea name="message" required rows="5" maxlength="2000"></textarea></label>
<button class="btn yellow" type="submit">Send message</button>
<p class="form-status" role="status" aria-live="polite" hidden></p>
<p class="fine">We only use your email to reply.</p>
</form></div></section>
<section><div class="wrap section center"><h2 class="h2 display">Follow for the next town</h2>{socials()}</div></section>
</main>''' + FOOT

NOTFOUND = head('Lost in town – Blocky Tales Studio', 'This street does not exist.', '/404') + nav('') + '''
<main id="main"><section class="checker" style="min-height:70vh;display:flex;align-items:center"><div class="wrap center">
<h1 class="h1 display">This street isn't on the map.</h1><p class="lead" style="margin:0">Maybe the lamp went out. Head back before it gets dark.</p>
<a class="btn yellow" href="/">Back to town</a></div></section></main>''' + FOOT

THANKS = head('Message sent – Blocky Tales Studio', 'Thanks for your message.', '/thanks') + nav('') + f'''
<main id="main"><section class="checker" style="min-height:70vh;display:flex;align-items:center"><div class="wrap center">
<h1 class="h1 display">Message delivered. 📬</h1><p class="lead" style="margin:0">Thanks! The studio will reply by email. While you wait, catch the newest town.</p>
<div style="display:flex;flex-wrap:wrap;gap:16px;justify-content:center"><a class="btn yellow" href="https://youtube.com/shorts/hvVRjLF5CSU" data-yt="hvVRjLF5CSU" data-title="The Town Where Puddles Were Doors">Watch The Town Where Puddles Were Doors</a><a class="btn red" href="{SUB}">Subscribe on YouTube</a></div></div></section></main>''' + FOOT

for name, html in {'index.html': home(), 'episodes.html': episodes(), 'about.html': about(), '404.html': NOTFOUND, 'thanks.html': THANKS}.items():
    open(name, 'w').write(html)
print('built')
