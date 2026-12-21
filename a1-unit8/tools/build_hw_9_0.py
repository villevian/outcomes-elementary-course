"""Outcomes A1 · Unit 9 opener — HOMEWORK: vocabulary of the opener + present perfect for experiences.
Usage: python3 build_hw_9_0.py OUT_ROOT [STUDENT_CODE]  -> OUT_ROOT/lessons/9-0/all/hw.html
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from oa_page import *
OUT = sys.argv[1] if len(sys.argv) > 1 else ".."
CODE = sys.argv[2] if len(sys.argv) > 2 else ""
def row(n, html): return '<div class="row"><span class="w">%s</span>%s</div>' % (n, html)
K = {}

# 1 words → meaning
M1 = [("a running race", "забіг"), ("an experience", "досвід, враження"), ("It hurts.", "Це боляче."), ("It depends.", "Залежить від обставин."),
      ("fail", "не впоратися, провалити"), ("do a lot of practice", "багато тренуватися"), ("travel round a country by bus", "подорожувати країною автобусом"), ("work on a farm", "працювати на фермі")]
opts = sorted(u for _, u in M1)
s1 = sh("Vocabulary", "words from our lesson") + ins(1, "Match the words with the Ukrainian meanings.", "З’єднай слова з перекладом. Натисни 🔊, щоб почути слово.")
for i, (w, u) in enumerate(M1, 1):
    K["v1_%d" % i] = [u]
    s1 += row(i, '<span style="display:inline-block;min-width:270px"><b>%s</b> %s</span>%s %s' % (w, say(w), sel("v1_%d" % i, opts, 280), fb("v1_%d" % i)))
s1 += ctl("v1")

# 2 words in sentences
B2 = ["race", "experience", "hurts", "depends", "fail", "practice", "bus", "farm"]
G2 = [("On Sunday I ran a Santa ___ in my city. It was fun!", "race"), ("Running 10 km was a great ___ for me.", "experience"),
      ("My leg ___ after the race.", "hurts"), ("Is running good for you? It ___. It's good if you don't run too much.", "depends"),
      ("I was nervous before my exam. I didn't want to ___ it.", "fail"), ("You have to do a lot of ___ before a long race.", "practice"),
      ("Travelling round a country by ___ is cheap, but it's slow.", "bus"), ("Working on a ___ is hard: you get up at 5 a.m.!", "farm")]
s2 = sh("Vocabulary") + ins(2, "Complete the sentences with the words in the box.", "Доповни речення словами з рамки. Кожне слово — один раз.") + wbox(B2)
for i, (q, a) in enumerate(G2, 1):
    K["v2_%d" % i] = [a]
    s2 += row(i, q.replace("___", inp("v2_%d" % i, 120)) + " " + fb("v2_%d" % i))
s2 += ctl("v2")

GBOX = ('<div class="gb"><b>Present perfect — досвід у житті (без точного часу)</b><br>'
        'I / you / we / they <b>have (’ve)</b> + V3 · he / she <b>has (’s)</b> + V3<br>'
        '<i>I’ve <b>been to</b> Italy. · I’ve <b>run</b> a race. · I’ve <b>never</b> worked on a farm.</i><br>'
        '❓ <b>Have you ever</b> run a race? — <b>Yes, I have.</b> / <b>No, I haven’t.</b><br>'
        '🕒 Коли кажемо <b>коли саме</b> (yesterday, on Sunday, in 2019) → <b>Past Simple</b>: <i>I’ve run a race. I <b>ran</b> it <b>on Sunday</b>.</i><br>'
        '🇺🇦 <b>been to</b> + місце (не <s>been in</s>).</div>')
# 3 past participles
P3 = [("go", "been|gone"), ("run", "run"), ("eat", "eaten"), ("see", "seen"), ("meet", "met"), ("win", "won"), ("work", "worked"), ("travel", "travelled|traveled"),
      ("try", "tried"), ("fail", "failed")]
s3 = sh("Grammar", "present perfect") + GBOX + ins(3, "Write the past participle (V3).", "Напиши третю форму дієслова (V3).") + '<div class="two">'
for i, (v, a) in enumerate(P3, 1):
    K["g3_%d" % i] = a.split("|")
    s3 += row(i, "%s → I’ve %s %s" % (v, inp("g3_%d" % i, 120), fb("g3_%d" % i)))
s3 += '</div>' + ctl("g3")

# 4 make present perfect
G4 = [("I ___ (never / run) a long race before.", "have never run|'ve never run|’ve never run"),
      ("___ you ever ___ (be) to Italy?", "Have been"),
      ("She ___ (work) on a farm.", "has worked|'s worked|’s worked"),
      ("We ___ (never / travel) round a country by bus.", "have never travelled|'ve never travelled|’ve never travelled|have never traveled"),
      ("___ you ever ___ (fail) an exam? — No, I haven’t.", "Have failed"),
      ("My friend ___ (eat) sushi in Japan.", "has eaten|'s eaten|’s eaten"),
      ("I ___ (be) to Miami twice.", "have been|'ve been|’ve been"),
      ("They ___ (never / see) snow.", "have never seen|'ve never seen|’ve never seen")]
s4 = sh("Grammar") + ins(4, "Complete with the present perfect. Write all the missing words.", "Постав дієслово в present perfect. У реченнях з двома пропусками впиши обидва слова через пробіл: <i>Have been</i>.")
for i, (q, a) in enumerate(G4, 1):
    K["g4_%d" % i] = a.split("|")
    s4 += row(i, q.replace(" ___ (", " (").replace("___", "…") + "<br>→ " + inp("g4_%d" % i, 260) + " " + fb("g4_%d" % i))
s4 += ctl("g4")

# 5 present perfect or past simple
G5 = [("I ___ a race. I ran it on Sunday.", ["'ve run", "ran"], "'ve run"), ("I’ve run a race. I ___ it last Sunday.", ["'ve run", "ran"], "ran"),
      ("___ you ever been to Paris?", ["Have", "Did"], "Have"), ("When ___ you go there?", ["have", "did"], "did"),
      ("She ___ to Spain in 2019.", ["has been", "went"], "went"), ("I ___ never worked on a farm.", ["have", "did"], "have")]
s5 = sh("Grammar") + ins(5, "Present perfect or past simple? Choose.", "Досвід без часу → present perfect. Є коли саме (Sunday, 2019, when?) → past simple.")
for i, (q, o, a) in enumerate(G5, 1):
    K["g5_%d" % i] = [a]
    s5 += row(i, q.replace("___", sel("g5_%d" % i, o, 120)) + " " + fb("g5_%d" % i))
s5 += ctl("g5")

# 6 word order
G6 = [("you / ever / Have / a race / run / ?", "Have you ever run a race?"), ("never / I've / been / to / Japan / .", "I've never been to Japan."),
      ("It / very hard / is / .", "It is very hard.|It's very hard."), ("on / has / a farm / worked / She / .", "She has worked on a farm."),
      ("depends / It / the weather / on / .", "It depends on the weather.")]
s6 = sh("Grammar", "word order") + ins(6, "Put the words in the right order. Write the sentence.", "Склади речення в правильному порядку. Не забудь <b>is / have</b>!")
for i, (q, a) in enumerate(G6, 1):
    K["g6_%d" % i] = a.split("|")
    s6 += row(i, "<i>%s</i><br>→ %s %s" % (q, inp("g6_%d" % i, 360), fb("g6_%d" % i)))
s6 += ctl("g6")

# 7 write
s7 = (sh("Writing &amp; speaking") + ins(7, "Write about your experiences.", "Напиши 6 речень про себе. Потім натисни 🔊 біля прикладу й скажи свої речення вголос.")
      + ex(["I’ve run a Santa race. I ran it on Sunday. It was fun, but my legs hurt!", "I’ve never worked on a farm, but I’d like to.", "I’ve been to … twice."])
      + row("A", "My race on Sunday (3 sentences: what, where, how was it?)<br>" + ta("w7a", "On Sunday I ran … It was … I felt …", 80))
      + row("B", "Two things you <b>have</b> done (I’ve …)<br>" + ta("w7b", "I’ve been to … / I’ve tried …", 60))
      + row("C", "Two things you have <b>never</b> done (I’ve never …, but I’d like to …)<br>" + ta("w7c", "I’ve never … , but I’d like to …", 60))
      + row("D", "Write 2 <b>Have you ever …?</b> questions for your teacher. We’ll talk about them in the next lesson!<br>" + ta("w7d", "Have you ever …?", 60))
      + SELF)
sections = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5), ("6", s6), ("7", s7)]
html = page("9", "Experiences", "Homework", ["remember the words from our lesson", "use the present perfect: I've … / I've never … / Have you ever …?",
            "know when to use the past simple (on Sunday, in 2019)", "write and say sentences about your experiences"],
            "oa1-9-0-hw", CODE, sections, K,
            vocab=[("Talking about experiences", ["a running race", "experience", "It hurts.", "It depends.", "fail", "do a lot of practice"]),
                   ("Experiences", ["travelling round a country by bus", "working on a farm"]),
                   ("Grammar", ["Have you ever …?", "Yes, I have. / No, I haven't.", "I've been to …", "I've never …"])])
html = html.replace("</style>", ".gb{background:#fff8e6;border-left:5px solid #f2b631;border-radius:0 6px 6px 0;padding:10px 14px;margin:8px 0 12px;line-height:1.8}.two{display:grid;grid-template-columns:1fr 1fr;gap:0 24px}@media(max-width:760px){.two{grid-template-columns:1fr}}</style>", 1)
p = os.path.join(OUT, "lessons", "9-0", "all", "hw.html"); os.makedirs(os.path.dirname(p), exist_ok=True)
open(p, "w", encoding="utf-8").write(html); print("wrote", p)
