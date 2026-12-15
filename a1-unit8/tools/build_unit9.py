"""Outcomes A1 · Unit 9 Experiences — opener + 9A lesson pages.
Usage: python3 build_unit9.py OUT_ROOT [STUDENT_CODE]
"""
import os, sys, json, shutil
sys.path.insert(0, os.path.dirname(__file__))
from oa_page import *

OUT = sys.argv[1] if len(sys.argv) > 1 else ".."
CODE = sys.argv[2] if len(sys.argv) > 2 else ""
AUDIO_SRC = os.path.join(os.path.dirname(__file__), "..", "..", "audio", "unit09")

def write(rel, html):
    p = os.path.join(OUT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(html); print("wrote", p)

def copy_audio(lesson, names):
    d = os.path.join(OUT, "lessons", lesson, "audio"); os.makedirs(d, exist_ok=True)
    for src, dst in names:
        s = os.path.join(AUDIO_SRC, src)
        if os.path.exists(s): shutil.copyfile(s, os.path.join(d, dst))
        else: print("!! missing audio", s)

def row(n, html): return '<div class="row"><span class="w">%s</span>%s</div>' % (n, html)

# =====================================================================
# UNIT OPENER (p.86–87)
# =====================================================================
def opener():
    K = {}
    ideas = ["It's very hard.", "You meet lots of people.", "It's nice to share the experience with other people.", "It hurts to do it.",
             "It depends if you complete it.", "You feel bad if you fail.", "People watch you.", "You travel and see a beautiful place.",
             "You have to do a lot of practice before it."]
    s1 = (sh("Speaking") + ins(1, "Work in pairs. Discuss the questions.", "Обговоріть питання. Напиши коротко свої відповіді — на уроці говоримо усно.")
          + '<div class="pc" style="max-width:520px;margin:10px 0"><div class="pe">🏃🏽‍♀️🏃🏻‍♂️🏅</div><p style="min-height:0"><i>People running a long race in a big city.</i> (photo in the book, p.86–87)</p></div>')
    s1 += row(1, "Look at the photo. Are there any running races where you live? Are they popular? %s<br>%s" % (
        say("Look at the photo. Are there any running races where you live? Are they popular?"), ta("o1_1", "Yes, there are… / No, there aren't…", 50)))
    s1 += row(2, "Do you think running a long race would be a good or bad experience? Explain why, using some of these ideas. %s" % say(
        "Do you think running a long race would be a good or bad experience? Explain why."))
    s1 += '<div class="wbox" style="display:block">%s</div>' % "".join('<div style="padding:3px 0"><i>%s</i> %s</div>' % (t, say(t)) for t in ideas)
    s1 += ('<p>It would be a … experience: %s</p>' % sel("o1_2v", ["good 🙂", "bad 🙁", "it depends 🤔"], 180)
           + ta("o1_2", "I think it would be a good experience because you meet lots of people. But it hurts to do it!", 70))

    exps = ["travelling round a country by bus", "being in a show in a big theatre", "going to university away from home", "working on a farm for a year", "having a baby"]
    s2 = (sh("Speaking") + ins(2, "Work with a new partner. What might be good or bad about these experiences?",
                               "Що може бути добре 🙂 і погано 🙁 в кожному з цих досвідів? Напиши по одній ідеї.")
          + '<div class="row hint"><span class="w"></span><b style="display:inline-block;width:300px">experience</b><b style="display:inline-block;width:250px">🙂 good</b><b>🙁 bad</b></div>')
    for i, e in enumerate(exps, 1):
        s2 += row(i, '<span style="display:inline-block;width:300px">%s %s</span>%s %s' % (e, say(e), inp("o2_%dg" % i, 240, "You see …"), inp("o2_%db" % i, 240, "It's …")))
    s2 += ex(["Travelling round a country by bus is cheap and you see a lot. But it's slow and you get tired.",
              "Having a baby is amazing! But you don't sleep much."]) + SELF
    sections = [("1", s1), ("2", s2)]
    return page("9", "Experiences", "Unit opener", ["roleplay a conversation with a tourist about their visit", "compare experiences you've had or would like to have",
                "share experiences of when you got help"], "oa1-9-0-lesson", CODE, sections, K,
                vocab=[("Talking about experiences", ["a running race", "experience", "It hurts.", "It depends.", "fail", "do a lot of practice"]),
                       ("Experiences", ["travelling round a country by bus", "working on a farm"])])

# =====================================================================
# 9A Have you ever been there? (p.88–89)
# =====================================================================
HW9A = {}

def lesson_9a():
    K = {}
    D1 = [("A", "Have you been here before?"), ("B", "Yeah. Once, a few years ago."), ("A", "Well, welcome back! So what places have you been to?"),
          ("B", "The centre of the city, the market square, the old bridge."), ("A", "Have you been to the main museum?"), ("B", "No, I haven't."),
          ("A", "Oh, you should! It's free to go in."), ("B", "OK. Maybe I'll go there tomorrow.")]
    pu = {"The centre of the city, the market square, the old bridge": 1, "the main museum": 2, "It's free to go in.": 3}
    def purple(t):
        for w in pu: t = t.replace(w, '<span class="pu">%s</span>' % w)
        return t
    s1 = (sh("Speaking") + ins(1, "▶ Work in pairs. Listen to the conversation between a local person and a tourist. Then say it.",
                               "Послухай розмову місцевої людини й туриста. Потім прочитай її вголос (на уроці — в парі з учителькою).")
          + audio_slot("9a-ex01.mp3", "Listen – conversation") + '<div class="dlg">%s</div>' % "".join("<p><b>%s:</b> %s</p>" % (w, purple(t)) for w, t in D1))
    ph = ["the castle, the park, the river", "the cathedral", "It's really beautiful."]
    s2 = (sh("Speaking") + ins(2, "Change the words in purple. Use a dictionary if you need to. Then practise your new conversation with your partner. Exchange roles and repeat.",
                               "Заміни фіолетові слова — місцями твого міста. Натисни «Show my conversation» — і прочитай свою розмову.")
          + "".join(row("", '<span class="pu" style="display:inline-block;width:330px">%s</span> → %s' % (w, inp("e2_%d" % n, 300, ph[n - 1]))) for w, n in pu.items())
          + '<div class="ctl"><button class="btn" onclick="myDlg()">Show my conversation</button></div><div class="out" id="my2"></div>')

    words3 = ["adventures", "carefully", "crowds", "go in", "guidebook", "history", "lie", "view"]
    S3 = [("I'm interested in places with a lot of {w} and culture.", "history"),
          ("I'm not interested in sightseeing. I never take a {w} or go on a tour.", "guidebook"),
          ("I like to plan my trip {w} so I can see as much as possible.", "carefully"),
          ("I don't like places with {w}. I prefer somewhere quieter.", "crowds"),
          ("I don't like to do much. I prefer to {w} by the pool or on the beach.", "lie"),
          ("I like {w}, so I usually go to places where other tourists don't go.", "adventures"),
          ("I don't {w} museums or castles if you have to pay.", "go in"),
          ("If there's a tall building, I usually go up it to see the {w}.", "view")]
    s3 = sh("Vocabulary", "Visiting places") + ins(3, "Complete the sentences with these words.", "Доповни речення словами з рамки.") + wbox(words3)
    for i, (t, a) in enumerate(S3, 1):
        k = "e3_%d" % i; K[k] = [a]; pre, post = t.split("{w}")
        s3 += row(i, pre + inp(k, 130) + fb(k) + post)
    s3 += ctl("e3")

    s4 = ins(4, "Ⓜ Decide if each statement in Exercise 3 is true for you or not and why. Then talk to other students to find the person who shares the most ideas with you.",
             "Чи це правда про тебе? Обери і поясни чому. На уроці порівняємо — скільки збігів у нас з тобою.")
    for i, (t, a) in enumerate(S3, 1):
        full = t.replace("{w}", a)
        s4 += row(i, '<span style="display:inline-block;width:520px">%s</span>%s<br>%s' % (full, sel("e4_%d" % i, ["true for me ✅", "not true for me ❌"], 170), inp("e4_%dw" % i, 560, "because …")))
    s4 += ex(["Number 4 is true for me. I don't like crowds — I prefer small, quiet places.", "Number 5 isn't true for me. I get bored by the pool!"])

    Q5 = {"a": "How long did you spend there?", "b": "Have you been to Topkapı Palace?", "c": "What are you doing later?", "d": "Did you go up the Galata Tower?",
          "e": "Have you been to Istanbul before?", "f": "Have you tried the fish here?", "g": "Where have you been?", "h": "When did you arrive?"}
    order = {"a": 6, "b": 5, "c": 7, "d": 4, "e": 1, "f": 8, "g": 3, "h": 2}
    s5 = (sh("Listening") + ins(5, "▶ Listen to a conversation between two tourists in Istanbul and someone who lives there. Number the questions (a–h) in the order you hear them.",
                                "Послухай розмову двох туристів у Стамбулі з місцевою людиною. Пронумеруй питання 1–8 у тому порядку, як їх чуєш.")
          + '<p class="hint">🎧 Before you listen: read the questions. Listen only for the <b>questions</b> — not every word. The first one is “Have you been to Istanbul before?”</p>'
          + audio_slot("9a-ex05-06.mp3", "Istanbul conversation"))
    for l, q in Q5.items():
        k = "e5_%s" % l; K[k] = [str(order[l])]
        s5 += row(l, "%s %s%s" % (sel(k, [str(n) for n in range(1, 9)], 70), q, fb(k)))
    s5 += ctl("e5")

    A6 = {"e": "No, never. (Harry came for work two or three years ago.)", "h": "Last Friday. It was late.", "g": "The Grand Bazaar (this morning), then Galata.",
          "d": "No. There was a long queue.", "b": "Yes, at the weekend. It's amazing and so big!", "a": "All day!",
          "c": "Go out for dinner — but they're not sure where.", "f": "No, we haven't."}
    s6 = (ins(6, "▶ Work in pairs. Do you remember how the speakers answered the questions in Exercise 5? Listen again and note down the answers.",
              "Спершу спробуй згадати відповіді. Потім послухай ще раз і допиши. Короткі нотатки — достатньо.")
          + audio_slot("9a-ex05-06.mp3", "Listen again"))
    for l in sorted(Q5, key=order.get):
        s6 += row(order[l], '%s<br>%s' % (Q5[l], inp("e6_%s" % l, 520, "answer …")))
    s6 += model("m6", "".join("<p><b>%d</b> %s → %s</p>" % (order[l], Q5[l], A6[l]) for l in sorted(Q5, key=order.get)), "Show the answers")

    s7 = ins(7, "Work in groups. Discuss the questions.", "Дай відповіді — на уроці обговоримо усно.")
    for i, q in enumerate(["Would you like to visit Istanbul? Why? / Why not?", "What kind of places do you like to go to when you visit a new city?"], 1):
        s7 += row(i, "%s %s<br>%s" % (q, say(q), ta("e7_%d" % i, "", 50)))

    gb = ('<div class="gbox"><div class="gh">Present perfect questions (<i>been, tried</i>)</div>'
          '<p>We use the present perfect – <i>Have / Has</i> + subject + past participle (e.g. <i>been / tried</i>) – to ask about experiences in someone\'s life. We often give simple short answers.</p>'
          '<p><i>A: <b>Have</b> you <b>been</b> to Istanbul?</i> %s<br><i>B: <b>No</b> (I <b>haven\'t</b>). / <b>Yes</b> (I <b>have</b>).</i></p>'
          '<p><i>A: <b>Have</b> you <b>tried</b> the fish here?</i> %s<br><i>B: <b>No</b> (we <b>haven\'t</b>). / <b>Yes</b> (we <b>have</b>).</i></p>'
          '<p>We can also add <i>ever</i> to the question.<br><i>Has your partner <b>ever</b> been there?</i> %s</p>'
          '<p class="hint">🇺🇦 Have / Has + ти + been / tried = «Ти колись був / пробував …?» — питаємо про досвід у житті, без конкретного часу.</p></div>') % (
        say("Have you been to Istanbul?"), say("Have you tried the fish here?"), say("Has your partner ever been there?"))
    words8 = ["been", "has", "have", "haven't", "never", "once", "times", "tried"]
    D8 = [("A", "{1} you been to Bangkok before?"), ("B", "No, {2}, so I'm really excited about going."),
          ("A", "What about the friend you're going with – {3} she ever been?"), ("B", "Yes, {4} before, so she knows a couple of places to visit."),
          ("A", "Have you ever {5} Thai food?"), ("B", "Yeah, lots of {6}. That's one reason I want to go there."),
          ("A", "I know, I love it. Have you {7} to the Thai restaurant in Market Street?"), ("B", "No, I {8}."), ("A", "Oh, you should go! It's really nice.")]
    key8 = {1: ["Have"], 2: ["never"], 3: ["has"], 4: ["once"], 5: ["tried"], 6: ["times"], 7: ["been"], 8: ["haven't"]}
    s8 = sh("Grammar") + gb + ins(8, "Complete the conversation with these words.", "Доповни розмову словами з рамки.") + wbox(words8)
    for w, t in D8:
        for n, a in key8.items():
            if "{%d}" % n in t:
                k = "e8_%d" % n; K[k] = a
                t = t.replace("{%d}" % n, '<sup>%d</sup>%s%s' % (n, inp(k, 110), fb(k)))
        s8 += '<div class="row"><b>%s:</b> %s</div>' % (w, t)
    s8 += ctl("e8")
    full8 = [(w, t.replace("{1}", "Have").replace("{2}", "never").replace("{3}", "has").replace("{4}", "once").replace("{5}", "tried").replace("{6}", "times")
              .replace("{7}", "been").replace("{8}", "haven't")) for w, t in D8]
    s8 += '<div class="ctl">%s</div>' % dlg_btn(full8, "▶ Listen to the full conversation")

    s9 = (ins(9, "Write a list of eight places in your country or city. Then work in pairs. Find out if your partner has been to the places or knows anyone who has. What do they think of the places?",
              "Напиши 8 місць у своїй країні чи місті. На уроці запитаємо одна одну: Have you been to …?")
          + '<div class="wbox" style="display:block"><i>Have you been to …?</i> %s<br><i>Yes, I have. / Yes, once. / Yes, a few times.</i><br><i>No, I haven\'t. / No, never. / No. Have you?</i></div>' % say("Have you been to the old town?"))
    s9 += '<div class="two">' + "".join(row(i, inp("e9_%d" % i, 300, "e.g. Lviv / the Opera House")) for i in range(1, 9)) + '</div>'
    s9 += '<p>Now write two questions you will ask:</p>' + row(1, inp("e9_q1", 520, "Have you been to …?")) + row(2, inp("e9_q2", 520, "Have you ever tried …?"))
    s9 += '<p class="hint">G — See Grammar reference 9A.</p>'

    s10 = (sh("Developing conversations") + '<div class="dcbox"><div class="gh">Recommending</div>'
           '<p>When someone hasn\'t been somewhere or tried something, we often say <i>You should!</i> because we think it\'s good or <i>Don\'t!</i> because we think it\'s bad. We usually explain why.</p>'
           '<p><i>A: Have you tried the fish here?<br>B: No, we haven\'t.<br>A: Oh, <b>you should! It\'s very good – very fresh.</b></i> %s</p>'
           '<p><i>A: Have you visited the palace?<br>B: No, I haven\'t.<br>A: <b>Don\'t! It\'s really boring.</b></i> %s</p></div>'
           % (dlg_btn([("A", "Have you tried the fish here?"), ("B", "No, we haven't."), ("A", "Oh, you should! It's very good – very fresh.")], "▶"),
              dlg_btn([("A", "Have you visited the palace?"), ("B", "No, I haven't."), ("A", "Don't! It's really boring.")], "▶"))
           + ins(10, "Think of four places you think are good to visit – and four places that you think are bad. Think about why.",
                 "Чотири місця, куди варто піти 👍, і чотири, куди не варто 👎. Чому?")
           + '<div class="row hint"><span class="w"></span><b style="display:inline-block;width:250px">place</b><b>why?</b></div>')
    for i in range(1, 5):
        s10 += row("👍", inp("e10_g%d" % i, 230, "a good place") + " " + inp("e10_g%dw" % i, 330, "It's really nice / cheap / beautiful …"))
    for i in range(1, 5):
        s10 += row("👎", inp("e10_b%d" % i, 230, "a bad place") + " " + inp("e10_b%dw" % i, 330, "It's very expensive / boring …"))

    E11 = [("A", "Have you been to the Thai restaurant in town?"), ("B", "No, I haven't."), ("A", "Oh, you should! It's really nice. I love their red curry."),
           ("B", "Have you been to Jeffer's department store?"), ("A", "No, but I'd like to go."), ("B", "Don't! It's very expensive!")]
    s11 = (ins(11, "Work in pairs. Have conversations about your places.", "Склади дві міні-розмови про свої місця: одна з You should!, одна з Don't!")
           + '<div class="dlg">%s</div><div class="ctl">%s</div>' % ("".join("<p><b>%s:</b> <i>%s</i></p>" % x for x in E11), dlg_btn(E11))
           + row(1, "A: Have you been to %s? &nbsp;B: No, I haven't. &nbsp;A: Oh, you should! %s" % (inp("e11_1p", 200, "place"), inp("e11_1w", 260, "It's …")))
           + row(2, "A: Have you been to %s? &nbsp;B: No, but I'd like to go. &nbsp;A: Don't! %s" % (inp("e11_2p", 200, "place"), inp("e11_2w", 260, "It's …"))))

    QA = ["Have you been here before?", "When did you arrive?", "Where have you been?", "Did you like it?", "Have you been to / tried …?", "What are your plans for this evening?"]
    s12 = (sh("Conversation practice") + ins(12, "Work in pairs. You're going to roleplay a conversation between a local person and a tourist.",
                                             "Рольова гра: місцева людина 🏠 і турист 🧳. Підготуй відповіді туриста — на уроці граємо обидві ролі.")
           + '<p><b>Student A:</b> You\'re a local person. Ask these questions.</p><div class="wbox" style="display:block">%s</div>' % "".join(
               '<div style="padding:3px 0"><i>%s</i> %s</div>' % (q, say(q.replace(" / tried …", "").replace("…", "the castle"))) for q in QA)
           + '<p><b>Student B:</b> You\'re a tourist. Answer Student A\'s questions. <i>Exchange roles and repeat.</i></p>'
           + "".join(row(i, '<span style="display:inline-block;width:330px">%s</span>%s' % (q, inp("e12_%d" % i, 330, "My answer as a tourist …"))) for i, q in enumerate(QA, 1))
           + '<div class="ctl"><button class="btn" onclick="rpDlg()">Show & listen to my roleplay</button></div><div class="out" id="my12"></div>' + SELF)

    xjs = r"""
const D1=%s;const PU=%s;
function myDlg(){const sub={};PU.forEach((w,i)=>{const v=document.querySelector('[data-k="e2_'+(i+1)+'"]').value.trim();sub[w]=v||w});
 const L=D1.map(([w,t])=>{let x=t;for(const k in sub)x=x.replace(k,sub[k]);return [w,x]});
 $("my2").innerHTML=L.map(([w,t])=>"<p><b>"+w+":</b> "+t+"</p>").join("")+'<button class="say big" id="p2">▶ Listen</button>';$("my2").classList.add("show");$("p2").onclick=e=>{e.stopPropagation();playDlg(L)}}
const QA=%s;
function rpDlg(){const L=[];QA.forEach((q,i)=>{const a=document.querySelector('[data-k="e12_'+(i+1)+'"]').value.trim()||"…";L.push(["A",q.replace(" / tried …"," the old town")]);L.push(["B",a])});
 $("my12").innerHTML=L.map(([w,t])=>"<p><b>"+w+":</b> "+t+"</p>").join("")+'<button class="say big" id="p12">▶ Listen</button>';$("my12").classList.add("show");$("p12").onclick=e=>{e.stopPropagation();playDlg(L)}}
""" % (json.dumps(D1), json.dumps(list(pu)), json.dumps(QA))
    sections = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5), ("6", s6), ("7", s7), ("8", s8), ("9", s9), ("10", s10), ("11", s11), ("12", s12)]
    HW9A.update(s3=s3, s4=s4, s5=s5, s6=s6, s7=s7, s8=s8, K=K)
    vocab = [("Visiting places", words3 + ["sightseeing", "go on a tour", "queue", "It's free to go in."]),
             ("Grammar: present perfect questions", ["Have you been to …?", "Have you tried …?", "Yes, I have. / No, I haven't.", "Yes, once. / Yes, a few times.", "No, never."]),
             ("Recommending", ["You should!", "Don't!"])]
    return page("9A", "Have you ever been there?", "Lesson", ["roleplay a conversation with a tourist about their visit", "give reasons to (not) visit a place",
                "practise listening to a local person talk with tourists in Istanbul", "find out where people have been to and things they've tried"],
                "oa1-9a-lesson", CODE, sections, K, vocab, xjs)

def hw_9a():
    """Homework 9A = lesson exercises 3–8 (Vale, 15 Dec 2026). Same keys as the lesson, saved under oa1-9a-hw."""
    h = HW9A
    s4 = h["s4"].replace("Чи це правда про тебе? Обери і поясни чому. На уроці порівняємо — скільки збігів у нас з тобою.",
                         "Чи це правда про тебе? Обери і напиши чому (because …). На наступному уроці порівняємо наші відповіді.")
    s7 = h["s7"].replace("Дай відповіді — на уроці обговоримо усно.", "Напиши 2–3 речення на кожне питання. Можеш натиснути 🔊 і сказати відповідь уголос.")
    K = {k: v for k, v in h["K"].items() if k[:3] in ("e3_", "e5_", "e8_")}
    sections = [("3", h["s3"]), ("4", s4), ("5", h["s5"]), ("6", h["s6"]), ("7", s7), ("8", h["s8"])]
    vocab = [("Visiting places", ["adventures", "carefully", "crowds", "go in", "guidebook", "history", "lie", "view", "queue"]),
             ("Grammar: present perfect questions", ["Have you been to …?", "Have you tried …?", "Yes, I have. / No, I haven't.", "Yes, once. / Yes, a few times.", "No, never."])]
    return page("9A", "Have you ever been there?", "Homework", ["remember the words for visiting places", "understand a conversation between tourists and a local person",
                "ask and answer: Have you been to …? / Have you tried …?"], "oa1-9a-hw", CODE, sections, K, vocab, "")

write("lessons/9-0/all/lesson.html", opener())
write("lessons/9a/all/lesson.html", lesson_9a())
write("lessons/9a/all/hw.html", hw_9a())
copy_audio("9a", [("out3e_2el_sb_u09A_ex01.mp3", "9a-ex01.mp3"), ("out3e_2el_sb_u09A_ex05_06.mp3", "9a-ex05-06.mp3")])
