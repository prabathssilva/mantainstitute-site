#!/usr/bin/env python3
"""Builds the Manta Institute static site into ./site"""
import datetime, hashlib, json, os
import html as html_lib
OUT = os.path.dirname(os.path.abspath(__file__))
APPLY = "https://forms.gle/bUK9oC2Zib9sQvzj8"
EMAIL = "info@mantainstitute.org"
YOUTUBE = "https://www.youtube.com/@MantaInstituteforMathematics"
YT_ICON = '<svg class="yt-icon" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.6 12 3.6 12 3.6s-7.5 0-9.4.5A3 3 0 0 0 .5 6.2 31 31 0 0 0 0 12a31 31 0 0 0 .5 5.8 3 3 0 0 0 2.1 2.1c1.9.5 9.4.5 9.4.5s7.5 0 9.4-.5a3 3 0 0 0 2.1-2.1A31 31 0 0 0 24 12a31 31 0 0 0-.5-5.8zM9.6 15.6V8.4l6.3 3.6-6.3 3.6z"/></svg>'

NAV = [("index.html", "Home"), ("about.html", "About"), ("index.html#alumni", "Alumni"),
       ("journey.html", "The Journey"), ("mantaai.html", "MantaAI"), ("forum.html", "Forum")]

def page(fname, title, desc, body, head_extra=""):
    menu = "".join(
        f'<li><a href="/{"" if f=="index.html" else ("#"+f.split("#")[1] if "#" in f else f[:-5])}"{" aria-current=page" if f==fname else ""}>{n}</a></li>'
        for f, n in NAV)
    # The menu button is for the maths Prep Program, so leave it off the MantaAI and forum pages.
    cta = "" if fname in ("mantaai.html", "forum.html") else f'<li><a class="cta" href="{APPLY}">Apply</a></li>'
    canon = "https://www.mantainstitute.org/" + ("" if fname == "index.html" else fname[:-5])
    ld = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"EducationalOrganization",'
          '"name":"Manta Institute for Mathematics","url":"https://www.mantainstitute.org/",'
          '"logo":"https://www.mantainstitute.org/img/manta-mark.png","email":"' + EMAIL + '",'
          '"founder":{"@type":"Person","name":"Prabath Silva"},'
          '"description":"Mentorship and rigorous training in pure mathematics for students from Sri Lanka; affiliated organization of Math in Moscow.",'
          '"sameAs":["' + YOUTUBE + '"]}</script>') if fname == "index.html" else ""
    full_title = "Manta Institute for Mathematics" if fname == "index.html" else f"{title} — Manta Institute for Mathematics"
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://www.mantainstitute.org/img/og.jpg?v=2">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<link rel="canonical" href="{canon}">
{ld}
<link rel="icon" href="/favicon.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Libre+Baskerville:ital,wght@0,400;0,700;1,400&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css">
{head_extra}
</head>
<body>
<header class="site-header">
  <nav class="nav" aria-label="Main">
    <a class="brand" href="/">
      <img src="/img/manta-mark.png" alt="" width="52" height="52">
      <span><b>Manta Institute for Mathematics</b><small>Prove. Connect. Protect.</small></span>
    </a>
    <button class="menu-toggle" aria-expanded="false" aria-controls="menu">Menu</button>
    <ul class="menu" id="menu">{menu}<li><a class="yt-nav" href="{YOUTUBE}" target="_blank" rel="noopener">{YT_ICON}<span>YouTube</span></a></li>{cta}</ul>
  </nav>
</header>
<main>
{body}
</main>
<footer class="site-footer">
  <div class="cols">
    <div>
      <p class="brandline">Manta Institute for Mathematics</p>
      <p>Prove. Connect. Protect. Beginning in Sri Lanka and extending globally. Free of charge to students.</p>
    </div>
    <div>
      <h4>Explore</h4>
      <ul>
        <li><a href="/about">About</a></li>
        <li><a href="/#alumni">Alumni</a></li>
        <li><a href="/journey">The Journey</a></li>
        <li><a href="/mantaai">MantaAI</a></li>
        <li><a href="/forum">Forum</a></li>
      </ul>
    </div>
    <div>
      <h4>Contact</h4>
      <ul>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><a href="{APPLY}">Apply to the Prep Program</a></li>
        <li><a class="yt-foot" href="{YOUTUBE}" target="_blank" rel="noopener">{YT_ICON} YouTube: lectures &amp; videos</a></li>
      </ul>
    </div>
  </div>
  <p class="fine">© 2026 Manta Institute for Mathematics</p>
</footer>
<script>
const t=document.querySelector('.menu-toggle'),m=document.getElementById('menu');
t.addEventListener('click',()=>{{const o=m.classList.toggle('open');t.setAttribute('aria-expanded',o)}});
</script>
</body>
</html>
"""
    with open(os.path.join(OUT, fname), "w") as f:
        f.write(html)


# Math in Moscow alumni from Manta (source: https://mathinmoscow.org/alumni-list/, verified 2026-10-01)
MIM_ALUMNI = "https://mathinmoscow.org/alumni-list/"
MIM_AFFIL = "https://mathinmoscow.org/affiliated-organizations/"
ALUMNI = [  # (given names, surname, university, semesters at Math in Moscow)
    ("Tharindu Dhilhan", "Abeykoon", "University of Colombo", ["Fall 2025"]),
    ("Charitha Jayamala", "Abeysekara", "University of Peradeniya", ["Spring 2026"]),
    ("Arachchige Don Isitha Dinujaya", "Arachchi", "University of Moratuwa", ["Fall 2025", "Spring 2026"]),
    ("Rathnayaka Mudiyanselage Kasun Sineth", "Bandara", "University of Colombo", ["Fall 2025"]),
    ("Sukhithi", "Chamali", "University of Colombo", ["Spring 2024", "Spring 2025", "Fall 2025"]),
    ("Nithika Samadith", "Gunasekara", "University of Colombo", ["Fall 2025"]),
    ("Shavindhya Indumini", "Jayatilake", "University of Peradeniya", ["Spring 2026"]),
    ("Senith Danushka", "Kumara", "University of Peradeniya", ["Spring 2026"]),
    ("Dilmini Deshani", "Mannaperuma", "University of Colombo", ["Fall 2025"]),
    ("Sarangi Madubhashani Jayathilaka Badana", "Mudiyanselage", "University of Sri Jayewardenepura", ["Spring 2026"]),
    ("Viduth Thathsara", "Palliyaguru", "University of Sri Jayewardenepura", ["Fall 2025"]),
    ("Janindu Nethmal", "Peiris", "University of Sri Jayewardenepura", ["Fall 2025"]),
    ("Gonaduwage Maneth Banula", "Perera", "University of Moratuwa", ["Fall 2025"]),
    ("Asiri Indusara Sadaham", "Ranasinghe", "University of Colombo", ["Fall 2025"]),
    ("Sandaru Dilsara", "Rubasinghe", "University of Sri Jayewardenepura", ["Fall 2025"]),
    ("Vinuge Dinusith", "Rupasinghe", "University of Colombo", ["Fall 2025", "Spring 2026"]),
    ("Sasiru Seminda", "Sankhajaya", "University of Colombo", ["Fall 2025"]),
]
n_alumni = len(ALUMNI)
n_unis = len({a[2] for a in ALUMNI})
alumni_cards = "".join(
    f'<li class="alum"><b>{g} <span class="sur">{sn}</span></b><span class="uni">{u}</span>'
    f'<span class="sems">{" · ".join(sm)}</span></li>' for g, sn, u, sm in ALUMNI)

# ---------------------------------------------------------------- HOME
home = f"""
<section class="hero" style="background-image:url('/img/notes-1.jpg')">
  <div class="inner">
    <h1>Prove. Connect. Protect.</h1>
    <p>The Manta Institute for Mathematics is dedicated to nurturing the next generation of pure mathematicians — beginning in Sri Lanka and extending globally. We offer deep mentorship, rigorous training, and a life-long intellectual community.</p>
    <p><a class="btn" href="/about">Our Mission</a> <a class="btn ghost" href="#alumni">Meet Our Alumni</a></p>
  </div>
</section>

<section class="alumni" id="alumni">
  <div class="wrap">
    <p class="kicker">Our Alumni</p>
    <h2>Our First Generation is Rising</h2>
    <p class="lede">Manta students from Sri Lanka have gone on to study at <a href="https://mathinmoscow.org/">Math in Moscow</a> — the internationally recognised semester program in advanced mathematics, where they learn alongside students from leading universities worldwide. The Manta Institute is an <a href="{MIM_AFFIL}">affiliated organization of Math in Moscow</a>.</p>
    <div class="stats">
      <div><strong>{n_alumni}</strong><span>Math in Moscow alumni</span></div>
      <div><strong>{n_unis}</strong><span>Sri Lankan universities</span></div>
      <div><strong>2025–26</strong><span>Fall 2025 &amp; Spring 2026 cohorts</span></div>
    </div>
    <ul class="alumni-grid">{alumni_cards}</ul>
    <p class="source">Source: <a href="{MIM_ALUMNI}">Math in Moscow alumni list</a>, where each student is listed with their university &amp; the Manta Institute for Mathematics.</p>
  </div>
</section>

<section class="band" style="background-image:url('/img/notes-2.jpg')">
  <div class="inner">
    <h2>The Prep Program is Open</h2>
    <p>For students with discipline, hunger, and heart — the Manta Prep Program offers an intensive path into modern mathematics. No tuition. No fluff. Just you, your ideas, and the mentors who will help sharpen them.</p>
    <p><a class="btn" href="{APPLY}">Apply Now</a></p>
  </div>
</section>

<section class="band yt-band">
  <div class="inner">
    <h2>Watch the Lectures on YouTube</h2>
    <p>Full course lectures — Foundations of Mathematics, Linear Algebra, Statistics and more — are free on the Manta Institute YouTube channel. Start watching today, no application needed.</p>
    <div class="video"><iframe src="https://www.youtube-nocookie.com/embed/HKouQj8MpVQ" title="Join Manta Institute for Mathematics After A/L" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div>
    <p><a class="btn yt" href="{YOUTUBE}" target="_blank" rel="noopener">{YT_ICON} Visit our YouTube Channel</a></p>
  </div>
</section>



<section class="band" style="background-image:url('/img/notes-4.jpg')">
  <div class="inner">
    <h2>100 is the Goal</h2>
    <p class="squares">1 · 4 · 9 <span>· 16 · 25 · 36 · 49 · 64 · 81 · 100</span></p>
    <p>We’ve taken the first three steps — seven to go.</p>
    <p>Our long-term target is <strong>100 deeply mentored students per year</strong>. That is enough to match the per-capita output of countries like Hungary, Israel, and France, to create a dense network of future researchers, mentors, and teachers — and to change the mathematical landscape of a country in a single generation.</p>
    <p>Whether you mentor, donate, or simply believe in minds worth cultivating, your support helps uncover and elevate mathematical talent where it’s most needed. Manta is a movement, and you are invited.</p>
    <p><a class="btn ghost" href="/about#why-100">Why 100?</a></p>
  </div>
</section>

<section class="band" style="background-image:url('/img/notes-5.jpg')">
  <div class="inner">
    <h2>The Founder’s Journey</h2>
    <p>Dr. Prabath Silva rose from Sri Lanka to the top of global mathematics — earning his place at elite academic institutions abroad.</p>
    <p>He returned home not in triumph, but in service. He chose to leave the university system — disillusioned by its inertia — and began again, from scratch: mentoring a few kids in a beach house, teaching mathematics, dreaming freely, and building the habits that change lives.</p>
    <p>One brick at a time, he laid the foundation for a legacy of mentorship. Now, with a generation rising and a path mapped clearly, the mission needs a team. Not thousands. Just the right few.</p>
    <p><a class="btn" href="/journey">The Long Journey Ahead</a> <a class="btn ghost" href="/about#founder">About the Founder</a></p>
  </div>
</section>
"""
page("index.html", "Home", "Manta Institute for Mathematics: free mentorship and rigorous training for Sri Lanka’s next generation of pure mathematicians. 17 Manta students have studied at Math in Moscow.", home)

# ---------------------------------------------------------------- ABOUT
about = f"""
<div class="read">
<header class="page-head">
  <p class="kicker">About</p>
  <h1>Founder’s Vision</h1>
  <p class="lede">We are building this for Sri Lanka’s future in pure mathematics — and for those of you who still believe, like I do, that one day a Sri Lankan will win the Abel Prize.</p>
</header>

<p>The <strong>Manta Institute for Mathematics</strong> is dedicated to training the next generation of theorem-proving mathematicians. We offer deep mentorship, advanced seminars, and global research access — <strong>free of charge to students</strong>, just like the free education system in Sri Lanka.</p>
<p>Not a school, not a prep center, and definitely not an easy path to immigration. This is a launchpad for those rare minds who want to prove a new theorem.</p>
<p>Mathematics is more than exams or jobs. It’s the art of discovering new structures — and proving theorems about those structures. Some of those structures appear in nature and can be used as a language to describe nature; some exist only in our imaginations. Both are equally important.</p>
<p>The world’s great research mathematicians are not born with titles. They train for decades, often with a mentor alongside them, working toward breakthroughs that can take 20–30 years to complete. This is the quiet path of greatness.</p>
<p>I walked that path myself — from a Sri Lankan school to Caltech, a PhD in Harmonic Analysis, a postdoc in Spectral Function Theory, and years of research in the U.S. At every stage I saw how invisible this path is to students back home — and how many give up, not because they aren’t good enough, but because they were never shown the way.</p>
<p>Our aim is to cultivate researchers: people who want to prove something original. We also recognize that some Fellows will move into high-demand quantitative industries — AI, finance, and more — and we create exit paths for those too.</p>

<h2>Our Mission</h2>
<ol class="steps">
  <li><b>Preparation Program</b>We begin with ~200 high school and early university students in the <strong>Manta Fellowship Preparation Program</strong>, taught the first semester of university mathematics — the material Caltech math majors study.</li>
  <li><b>Manta Fellows</b>After one semester, ~100 students are selected as <strong>Manta Fellows</strong> and taught three more semesters alongside their university studies in Sri Lanka.</li>
  <li><b>Global programs</b>Fellows are sent to programs like <em>Math in Moscow</em> to study graduate-level mathematics. Thirteen students — most of whom I mentored in Sri Lanka — are going this fall.</li>
  <li><b>Research careers</b>The goal: launch at least 50 into top PhD programs in mathematics or adjacent fields — theoretical physics, mathematical finance, AI, computational biology.</li>
</ol>
<p>This will always be free for students. It supports long-term research, not short-term exams, and it will build a new generation of mentors and thinkers.</p>

<h3>Future plans: reaching younger students</h3>
<p>The Grade 5 scholarship exam gathers talented children from every corner of the country. I plan to keep them mathematically occupied — especially children in hostels — with a time-tested fast track for talented students from grade 6 up, using the classic British texts and taking time to dive deep.</p>

<h2 id="why-100">Why 100 Is Enough</h2>
<p>We are building toward <strong>100 deeply mentored students per year</strong> with the curiosity and discipline to explore serious mathematics — not just test performance, but proof, structure, and original thought. 100 per year is enough to:</p>
<ul>
  <li>Match or exceed the per-capita output of world-leading countries like Hungary, Israel, and France.</li>
  <li>Create a dense network of future researchers, mentors, and teachers.</li>
  <li>Change the mathematical landscape of a country over a single generation.</li>
</ul>
<p>We are not trying to scale endlessly. We are trying to build depth, continuity, and legacy.</p>
<p><strong>Some will drift — as they should.</strong> Some will go on to theoretical physics, AI, quantitative social science, or philosophy. Some will become educators, collaborators, or seminar organizers. Some will become true mathematicians — climbing the mountain and guiding others upward.</p>
<p><strong>Mathematics is an individual sport.</strong> Just like cricket, Sri Lanka has made a global impact through a few dedicated individuals. It takes one genius with structure, one mentor with time, one program with faith. You don’t need a million players — you need the right pipeline, ethos, and early-stage care.</p>
<div class="note"><strong>Ten years of 100 students.</strong> Even if 30 shift fields, 30 become researchers, 30 return to teach and mentor, and 10 push into the frontier — you will have built <strong>Sri Lanka’s first complete mathematical generation</strong>, capable of sustaining itself and joining the global community on equal terms.</div>

<h2 id="founder">About the Founder</h2>
<p>Dr. Prabath Silva is a mathematician, mentor, and founder of the Manta Institute for Mathematics. Born and raised in Sri Lanka, he followed a long and winding path — from a small island to some of the most prestigious institutions in the United States — only to return home and begin again.</p>
<p>After establishing himself among world-class mathematicians, he came home with a clear intention: to give back. He joined the university system, but soon found that a small beach house by the sea offered a better environment for the kind of mentorship he valued most. There, outside the formal system, a handful of students became many. Some now walk the halls of elite PhD programs in the U.S.; others are preparing to follow.</p>
<p>Today Dr. Silva lives in the U.S. again, but the mission has only grown. The Manta Institute is his legacy project — a place for long-term mentorship, cultural transformation, and rigorous training in pure mathematics. Not an institution in the traditional sense, but a <strong>home for minds worth building</strong>.</p>
<blockquote>“When you come home and choose to leave again, it’s no longer about guiding a few — it’s about building for many, across generations.”</blockquote>
<p>At the heart of the Institute is a belief: that <strong>one good teacher</strong>, over time, can change the fate of a student — and that <strong>a culture of thinkers</strong>, given space and support, can begin to shape the world. Like its namesake, the manta ray — silent, graceful, and powerful — the Institute carries its students forward, steadily, across oceans of thought.</p>
<blockquote>“To those who feel called to think deeply: you don’t have to go it alone. You don’t have to chase prestige. If you have the discipline, the hunger, and the heart — there is a place for you here. I built the Manta Institute for you.”<cite>— Dr. Prabath Silva</cite></blockquote>
<p><a class="btn" href="/journey">Read: The Long Journey Ahead</a></p>
</div>
"""
page("about.html", "About", "The vision and mission of the Manta Institute for Mathematics, and its founder Dr. Prabath Silva.", about)

# ---------------------------------------------------------------- JOURNEY
def stage(n, title, body, exits=""):
    return f'<li><b>{title}</b>{body}{exits}</li>'
def ex(label, text):
    return f'<div class="exit"><strong>{label}</strong> {text}</div>'
journey = f"""
<div class="read">
<header class="page-head">
  <p class="kicker">The Journey</p>
  <h1>The Long Journey Ahead</h1>
  <p class="lede">What I have in my mind, written down now that I’m away from Sri Lanka. My older students have heard these things many times.</p>
</header>

<p>I want one of the Manta Fellows to win the Fields Medal in my lifetime — and most of you to earn a research mathematics position at an R1 institution. No one from Sri Lanka who stayed after A/Ls has done this yet. I truly believe it is possible. Mathematics is an individual sport, like cricket.</p>
<p>India already has an Abel Prize winner who did his PhD at home: S. R. Srinivasa Varadhan received his doctorate from the <a href="https://en.wikipedia.org/wiki/Indian_Statistical_Institute">Indian Statistical Institute</a> in 1963 under <a href="https://en.wikipedia.org/wiki/C_R_Rao">C. R. Rao</a>, who arranged for <a href="https://en.wikipedia.org/wiki/Andrey_Kolmogorov">Andrey Kolmogorov</a> to be present at his thesis defence.</p>

<h2>The goal: a research position at an R1 institution</h2>
<p>These are professional mathematicians — people who get paid to prove new theorems. Here are the stages, starting from admission to a PhD program.</p>

<ol class="steps">
{stage(1,"Go to a good PhD program and pass qualifying exams.",
 "<p>Your goal is to prove a theorem. Don’t rule out applied mathematics — there are theorems in applied mathematics, statistics, theoretical physics, even biology. Mathematics is the study of structures: when new structures appear in any area, they must be written properly, and if they don’t yet exist in mathematics, new structures must be built and theorems proved about them.</p>",
 ex("Exit →","If you fail — typically after two years — you leave with an M.Sc. and can start again at another program. Some instead pursue a PhD simply to climb university ranks at home. These are <em>not</em> the mentors you want if you want to prove a theorem: people who build simple models with basic undergraduate mathematics, who “prove” big theorems with simple methods in non-peer-reviewed journals, or who write essays about mathematics for a Math Ed PhD. Many people won’t notice the difference. You should learn to spot it."))}
{stage(2,"Pick an area and an advisor, and solve a problem.",
 "<p>Work under your advisor for 3–4 years and solve an actual problem.</p>",
 ex("Exit →","It’s rare to leave without a PhD after passing qualifying exams. Some write a thesis on a problem the advisor solved long ago, or graduate on the “promise” of returning home."))}
{stage(3,"Show you can move forward — and get a postdoc.",
 "<p>If you solve a real problem and show the ability to keep going, your advisor will typically work with colleagues to find you a postdoc position.</p>",
 ex("Exit A →","Industry. Expect about six months of learning, but there are high-end industries that welcome mathematics PhDs.") +
 ex("Exit B (old) →","Return to Sri Lanka and join a university, often without even publishing the thesis.") +
 ex("Exit B (new) →","Return to Sri Lanka and join the Manta Institute: train the next generation, continue your research, publish, and be paid through research funding — without working under people who have never proved a theorem."))}
{stage(4,"Finish the postdoc — sometimes more than one.",
 "<p>You work under a professor who hired you for your PhD expertise; you learn theirs quickly, adding a new dimension to your own. My PhD was in Harmonic Analysis and my postdoc in Spectral Function Theory. My advisor, Prof. Ciprian Demeter, did his PhD in Ergodic Theory and learned Harmonic Analysis working with C. Thiele and T. Tao at UCLA.</p>",
 ex("Exit →","I took this path: I burned out at Caltech and left. Building the Manta Institute for future Sri Lankan students following the path I took feels like my call to a second adventure."))}
{stage(5,"Get a tenure-track position (Assistant Professor).",
 "<p>You have six years, evaluated annually. This is the toughest part: you lead your own research with a unique combination of expertise and form a new small sub-area. Prof. Demeter used Harmonic Analysis to solve problems in Restriction Theory with applications to Number Theory — “decoupling.” Some people don’t get tenure after six years.</p>",
 ex("Exit →","Tenure (Associate Professor) at a lower-ranked university. Prof. Michael Lacey, a giant of Harmonic Analysis, moved from IU to Georgia Tech — and spoke at the ICM the year after proving the boundedness of the bilinear Hilbert transform."))}
{stage(6,"Tenure at an R1 university — the goal.",
 "<p>No one from Sri Lanka who stayed after A/Ls has reached this level. You now have a permanent research position, likely near age 40. These positions exist to carry out very long projects — even 20–30 years — without fear of losing your job. Your salary still depends on grants, which depend on what you publish. A breakthrough at this stage, before 40, brings a Fields Medal.</p>",
 ex("Exit →","Some relax and stop researching once permanent. Don’t pick them as advisors — choose an energetic Assistant Professor or a Professor with a strong track record."))}
{stage(7,"Full Professor.",
 "<p>Keep working and you become a Professor of Mathematics, running your own research program with students and postdocs.</p>")}
{stage(8,"Emeritus Professor.",
 "<p>Some stay on after retirement, writing monographs and textbooks. There are exceptions: Prof. Ciprian Foias was doing pull-ups and proving theorems in his 80s; Prof. Jean Bourgain was at the front of the most technical parts of analysis his whole career.</p>")}
</ol>

<div class="note">The Abel Prize has no age limit — and sometimes it takes the mathematical community 40 years to realise what you did was important. Srinivasa Varadhan won it. Our own Muralitharan is the greatest bowler in cricket history. <em>[Your name]</em> will be the first Sri Lankan mathematician to win the Abel Prize — and I, Dr. Prabath Silva, absolutely believe one of you will get there.</div>
<p><a class="btn" href="{APPLY}">Start with the Prep Program</a></p>
</div>
"""
page("journey.html", "The Journey", "The stages of a research mathematician's career, from PhD to tenure — and why the Manta Institute believes a Sri Lankan will win the Abel Prize.", journey)

# ---------------------------------------------------------------- MANTAAI
# Everything that changes on this page lives in mantaai.json.
with open(os.path.join(OUT, "mantaai.json"), encoding="utf-8") as f:
    FC = json.load(f)
esc = html_lib.escape

def day(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} {d:%B %Y}"

def ledger(heads, rows):
    if not rows:
        return '<p class="none">Nothing recorded yet.</p>'
    return ('<table class="ledger"><thead><tr>' + "".join(f"<th>{h}</th>" for h in heads) + "</tr></thead><tbody>" +
            "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table>")

fc_given, fc_pledged = len(FC["courses_given"]), FC["pledged_courses"]
fc_paid = FC["paid_courses"]
assert fc_given <= fc_paid, "mantaai.json: more courses given than paid for"
fc_status = {
    "soon": ("Applications are not open yet", "When they open, the link will be on this page first."),
    "open": ("Applications are open", "Apply using the button on this page. There is no other application link."),
    "paused": ("New applications are paused", "If you have already started, you can continue. News will be on this page."),
    "closed": ("Applications are closed", "If they open again, we will say so on this page."),
}[FC["applications"]]
fc_apply = (f'<p><a class="btn" href="{esc(FC["apply_url"])}">Apply for the free course</a></p>'
            f'<p class="fc-terms">The application opens at {esc(FC["apply_url"].split("/")[2])}. '
            'The course is open to anyone in Sri Lanka who is interested and completes the application, one per person. '
            'You don’t need a minimum number of passes. We ask for your O/L or A/L results under Education, '
            'and we may check them, with your agreement, to make sure applications are genuine.</p>'
            '<p class="fc-terms">The number of courses depends on donations, so we can’t promise a place. '
            'We have 100 places for now. They go to the first 100 people who complete every step and meet the requirements, '
            'in the order they finish. There is no draw.</p>'
            '<p class="fc-terms"><strong>Before you start:</strong> every applicant needs a full AWS account (Amazon Web Services), '
            'and AWS asks for a credit or debit card. <a href="#aws">Read about the AWS account</a>.</p>'
            if FC["applications"] == "open" else "")
fc_give = (f'<p><a class="btn" href="{esc(FC["give_url"])}">Give to the course fund</a></p>'
           if FC["give_url"] else "<p>We are not collecting money from the public yet. When we are, the link will be here.</p>")
# A video file kept in this repository wins over a YouTube video. The still has the same name, ending in .jpg.
if FC["video_file"]:
    fc_player = (f'<video controls preload="none" playsinline poster="/{esc(FC["video_file"].rsplit(".", 1)[0])}.jpg" '
                 f'src="/{esc(FC["video_file"])}" aria-label="Dr. Prabath Silva explains MantaAI"></video>')
else:
    fc_player = (f'<iframe src="https://www.youtube-nocookie.com/embed/{esc(FC["video_id"])}" '
                 'title="Dr. Prabath Silva explains MantaAI" loading="lazy" '
                 'allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>')
fc_video = (f'<figure><div class="video">{fc_player}</div>'
            '<figcaption><strong>Dr. Prabath Silva explains MantaAI and how to apply</strong> '
            'Plans can change after a video is made. This page has the latest details on who can apply and how.</figcaption></figure>'
            if FC["video_file"] or FC["video_id"] else "")
fc_squares = ('<i class="on"></i>' * fc_given + '<i class="paid"></i>' * (fc_paid - fc_given) + "<i></i>" * fc_pledged)
fc_news = "".join(f'<li><time datetime="{n["date"]}">{day(n["date"])}</time><span>{esc(n["text"])}</span></li>'
                  for n in sorted(FC["news"], key=lambda n: n["date"], reverse=True))

free_course = f"""
<div class="wrap fc">
<header class="page-head">
  <p class="kicker">Free course for anyone in Sri Lanka</p>
  <h1>MantaAI</h1>
  <p class="lede"><strong>How does AI really work?</strong> How does a model that only predicts the next token, a small piece of text, become the AI we use? MantaAI starts with the basics of large language models (LLMs) and builds up from there, with hands-on coding practice.</p>
  <p class="lede">It is a free online course for people in Sri Lanka who want to learn. Manta Institute is preparing to pay for it, so it will cost you nothing.</p>
</header>

<div class="fc-top">
  {fc_video}
  <div>
    <div class="note"><strong>{fc_status[0]}.</strong> {fc_status[1]}</div>
    {fc_apply}
    <h2>Latest news</h2>
    <ul class="news">{fc_news}</ul>
  </div>
</div>

<h2>For applicants</h2>
<div class="grid">
  <div class="card"><h3>Who it is for</h3><p>Anyone in Sri Lanka who is interested and completes the application, one per person. You don’t need a minimum number of passes, and you don’t have to be waiting for university.</p></div>
  <div class="card"><h3>What you need</h3><p>A computer you can use regularly, an internet connection, enough English to follow the lessons, and a credit or debit card for the AWS account. We plan for about three months of study.</p></div>
</div>
<h3 id="apply">How to apply</h3>
<div class="fc-read">
<p>You fill in an online form, one step at a time. Claude, an AI assistant, can help you as you go.</p>
<ol class="steps">
  <li><b>About you</b>Tell us who you are and why you want to take the course.</li>
  <li><b>Accounts and first messages</b>Create free accounts on the services used for the course, including Discord, and post a short message there and in <a href="/forum">our own forum</a>.</li>
  <li id="aws"><b>Your AWS account</b>Every applicant needs a full AWS account (Amazon Web Services). An AWS Builder ID is not enough.
    <ul>
      <li><strong>You need a credit or debit card.</strong> It can belong to someone else if they agree. AWS may take about one US dollar to check the card and return it within a few days.</li>
      <li><strong>Choose the free plan.</strong> It makes no charges. The paid plan can charge the card.</li>
      <li><strong>If you are under 18,</strong> AWS does not accept you as the account holder. A parent or guardian opens the account in their own name, with their own card, and you use it together with them.</li>
    </ul></li>
  <li><b>People who know you</b>Ask two people to confirm who you are. The first is a teacher or principal from your school. If you are 18 or older, it can instead be an employer, a supervisor or another professional who knows you. The second is one other adult from outside your family.</li>
  <li><b>Education</b>Show us your O/L or A/L results. There is no minimum. We may check them, with your agreement, to make sure applications are genuine.</li>
  <li><b>Your goals on GitHub</b>Write down your own goals for the course in a small public project on GitHub. The account is free, and you must be 13 or older to have one. Anyone can see the project, so don’t put private details in it.</li>
  <li><b>Interview with Claude</b>Claude asks five questions, one at a time. You can record short video answers or type them.</li>
</ol>
<p>The interview opens once your first six steps are passed. If you had already sent steps 1 to 5 before the GitHub step was added on 2 January 2027, you don’t need to do it. Claude does not accept or refuse anyone: a person at Manta Institute looks at the answers and decides. We delete interview recordings within six months.</p>
</div>
<div class="note"><strong>Protect yourself from scams.</strong> We will never ask you for a fee, a card number or a password. If a message or post says something different from this page, trust this page and tell us at <a href="mailto:{EMAIL}">{EMAIL}</a>.</div>

<h2 id="courses">Courses so far</h2>
<p class="fc-read">We count courses here, not amounts of money. Every course given will be listed by student number, to protect the student’s privacy.</p>
<div class="stats">
  <div><strong>{fc_pledged}</strong><span>Pledged, not paid for yet</span></div>
  <div><strong>{fc_paid}</strong><span>Paid for</span></div>
  <div><strong>{fc_given}</strong><span>Given to students</span></div>
</div>
<figure class="fc-squares">
  <div class="squares-grid" role="img" aria-label="{fc_pledged} courses pledged, {fc_paid} paid for, {fc_given} given">{fc_squares}</div>
  <figcaption><strong>{fc_pledged} courses pledged, {fc_given} given.</strong> Each square is one student’s course. It is shaded when the course is paid for, and solid when it is given.</figcaption>
</figure>
<h3>Courses given</h3>
<div class="fc-read">{ledger(["Date", "Student"], [(day(c["date"]), c["student"]) for c in FC["courses_given"]])}</div>

<h2>For supporters</h2>
<div class="fc-read">
{fc_give}
<p>The course fund is run by Manta Institute, a limited liability company in Arizona, USA. It is not a charity, and gifts are not tax-deductible. Donors cannot choose which student gets a course.</p>
<p>Everyone who gives will get a thank-you email with the exact number of courses their gift paid for. We name donors only if they agree.</p>
<p>A pledge is a promise to pay for courses. We count those courses as paid for only when the money arrives.</p>
</div>
<p class="source">Last updated {day(FC["updated"])}. Questions: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div>
"""
# The chat box. "chat": "off" in mantaai.json removes it here and also switches the chatbot itself off.
# Its code lives in the private repository mantaai-apps, in chatbot/web/manta-chat.js: change it there and copy it here.
CHAT_SERVER = "https://mantaai-chat.icy-queen-0fc1.workers.dev"
if FC.get("chat") != "off":
    with open(os.path.join(OUT, "manta-chat.js"), "rb") as f:
        fc_chat_v = hashlib.sha256(f.read()).hexdigest()[:8]
    free_course += f'<script src="/manta-chat.js?v={fc_chat_v}" data-endpoint="{CHAT_SERVER}" defer></script>\n'
# When someone comes from one of our Facebook ads, pass the click on to the application, which uses it only if an adult agrees there.
# This page itself tells Meta nothing.
free_course += """<script>
const ad=new URLSearchParams(location.search).get('fbclid');
if(ad)document.querySelectorAll('a[href^="%s"]').forEach(a=>{a.hash='ad='+encodeURIComponent(ad)});
</script>
""" % FC["apply_url"]
page("mantaai.html", "MantaAI", "How does AI really work? MantaAI is a free online course that starts with the basics of LLMs, with hands-on coding practice. Open to anyone in Sri Lanka. News and how to apply.", free_course)

# ---------------------------------------------------------------- forum
# The page only. Its server is in the private repository mantaai-apps, aws/forum, and answers at /api/forum/. katex.min.js (MIT licence) draws formulas.
def versioned(name):
    with open(os.path.join(OUT, name), "rb") as f:
        return f"/{name}?v={hashlib.sha256(f.read()).hexdigest()[:8]}"
page("forum.html", "Forum", "The Manta forum: a place for MantaAI students to introduce themselves, ask questions and help each other.", f"""
<div class="f-wrap"><header class="page-head"><p class="kicker">MantaAI</p><h1>Forum</h1>
<p class="lede">Introduce yourself, ask questions, and help each other.</p></header>
<div id="forum" data-signin="{FC["apply_url"]}" aria-live="polite"><p>Opening the forum…</p></div>
<noscript><p>The forum needs JavaScript.</p></noscript></div>
<script src="{versioned("forum.js")}" defer></script>""", f'<link rel="stylesheet" href="{versioned("forum.css")}">\n<meta name="referrer" content="no-referrer">')

# ---------------------------------------------------------------- 404 + redirects
page("404.html", "Page not found", "Page not found.", """
<div class="read"><header class="page-head"><p class="kicker">404</p><h1>This page has moved</h1>
<p class="lede">The Manta Institute website has been rebuilt, and some older pages were retired.</p></header>
<p><a class="btn" href="/">Go to the home page</a> <a class="btn ghost" href="/#alumni">Our Alumni</a></p></div>
<script>
// Addresses are case-sensitive on GitHub Pages: send /MantaAI to /mantaai.
const low=location.pathname.toLowerCase();
if(low!==location.pathname)location.replace(low+location.hash);
</script>""")

redirects = {
    "home": "/", "about-the-founder": "/about#founder", "why-100-is-enough": "/about#why-100",
    "about-page": "/about", "about-page-for-math-people": "/about", "courses": "/", "courses-fall-2025": "/",
    "foundations-of-mathematics": "/", "curriculum": "/", "detailed-curriculum": "/",
    "manta-protect": "/", "manta-protect-roadmap": "/", "phd-verification-project": "/", "facebook-landing-page": "/", "mentorship": "/about",
    "mentorship-1": "/about", "funding-page": "/about", "manta-blog": "/",
    "free-course": "/mantaai", "manta-ai": "/mantaai",
}
for slug, target in redirects.items():
    with open(os.path.join(OUT, slug + ".html"), "w") as f:
        f.write(f'<!doctype html><meta charset="utf-8"><title>Redirecting…</title>'
                f'<link rel="canonical" href="https://www.mantainstitute.org{target}">'
                f'<meta http-equiv="refresh" content="0; url={target}"><a href="{target}">Continue</a>')

with open(os.path.join(OUT, "CNAME"), "w") as f:
    f.write("www.mantainstitute.org\n")
with open(os.path.join(OUT, "robots.txt"), "w") as f:
    f.write("User-agent: *\nAllow: /\nSitemap: https://www.mantainstitute.org/sitemap.xml\n")
urls = ["", "about", "journey", "mantaai"]
with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
            "".join(f"  <url><loc>https://www.mantainstitute.org/{u}</loc></url>\n" for u in urls) + "</urlset>\n")
print("built")
