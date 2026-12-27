"""Outcomes A1 · 9C How long …? · My year (custom lesson for Maria, 31 Dec 2026).
Continues 9B (experiences, present perfect + past simple) and adds How long …? + for / since, as planned in the 21 Dec feedback.
Usage: python3 build_9c.py OUT_ROOT [STUDENT_CODE]  -> OUT_ROOT/lessons/9c/all/lesson.html
Listening audio: lessons/9c/audio/9c-nye.mp3 (made in Google AI Studio; script in the project files maria/maria-9c-nye-ai-studio-script.txt).
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import oa_page
from oa_page import *
OUT = sys.argv[1] if len(sys.argv) > 1 else ".."
CODE = sys.argv[2] if len(sys.argv) > 2 else ""
def row(n, html): return '<div class="row"><span class="w">%s</span>%s</div>' % (n, html)
K = {}

oa_page.DICT.update({
"How long …?": ("Як довго …? Скільки часу …?", "/haʊ ˈlɒŋ/", ["How long have you had …?", "How long have you lived …?", "How long have you known …?"],
    ["**How long have you had** your dog? — For two years.", "**How long have you lived** in Florida?"]),
"for + a period": ("протягом (скільки часу)", "/fɔː/", ["for two years", "for a long time", "for ten minutes", "for a week"],
    ["We've had the tree **for two years**.", "I've known him **for a long time**."]),
"since + a start": ("з (якого моменту)", "/sɪns/", ["since 2022", "since March", "since Christmas", "since I was 20"],
    ["I've had my dog **since 2022**.", "I've run **since I was 20**."]),
"this year": ("цього року", "/ðɪs ˈjɪə/", ["this year I've …", "a good year", "last year / next year"],
    ["**This year I've run** three races.", "Has it been **a good year** for you?"]),
"New Year's Eve": ("переддень Нового року, 31 грудня", "/ˌnjuː jɪəz ˈiːv/", ["on New Year's Eve", "a New Year's Eve party", "Happy New Year!"],
    ["What are you doing **on New Year's Eve**?", "We're going to **a New Year's Eve party**."]),
"a half marathon": ("напівмарафон (21 км)", "/ə ˌhɑːf ˈmærəθən/", ["run a half marathon", "my first half marathon", "finish a marathon"],
    ["She **ran her first half marathon** in October.", "I'd like to **run a marathon** one day."]),
"a plan for next year": ("план на наступний рік", "/ə plæn fə nekst ˈjɪə/", ["I'm going to …", "I'd like to …", "make plans"],
    ["**I'm going to** learn Spanish.", "**I'd like to** buy a new car next year."]),
"not … yet": ("ще не …", "/jet/", ["I haven't … yet", "Have you … yet?"],
    ["**I haven't bought** a new car **yet**.", "**Have you made** your plans **yet**?"]),
})

GB = lambda h: '<div class="gbox">%s</div>' % h

# 1 Opening: Christmas + homework 9.0
s1 = (sh("Warm-up", "Christmas and your homework")
      + ins(1, "Talk about your Christmas and your homework. Write short notes, then tell your teacher.", "Розкажи про Різдво і домашку. Напиши коротко, потім розкажи вчительці усно.")
      + ex(["We stayed at home. I made a Christmas cake. It was delicious!", "There is a car with lights and a big red bow."])
      + row("A", "How was your Christmas? What did you do? (past simple: <i>stayed, made, went, was</i>)<br>" + ta("w1a", "We stayed … / I made … / It was …", 60))
      + row("B", "Did you see decorated cars or houses? Describe one: <i>There is / There are …</i><br>" + ta("w1b", "There is a car with … / There are a lot of lights …", 50))
      + row("C", 'Homework 9 (Experiences): what was easy? what was difficult? <a href="../../9-0/all/hw.html" target="_blank">📘 Open my homework</a><br>' + ta("w1c", "Easy: … Difficult: …", 50)))

# 2 Experiences: past participles (from 9B)
G2 = [("I've ___ a horse.", "ride", "ridden"), ("Have you ever ___ a race?", "run", "run"), ("I've never ___ in a helicopter.", "fly", "flown"),
      ("Have you ever ___ in a tent?", "sleep", "slept"), ("She's ___ someone famous.", "meet", "met"), ("I've ___ my phone twice!", "lose", "lost"),
      ("We've ___ a whale in Florida.", "see", "seen"), ("Have you ever ___ a prize?", "win", "won"), ("I've ___ to nine countries.", "go", "been"),
      ("He's never ___ sushi.", "eat", "eaten")]
s2 = (sh("Vocabulary", "experiences")
      + GB('<div class="gh">have / has + 3rd form (V3)</div><p><i>ride → <b>ridden</b> · run → <b>run</b> · go → <b>been</b> (I went and came back)</i></p>')
      + ins(2, "Write the 3rd form of the verb. Then say: is it true for you?", "Напиши третю форму дієслова. Потім скажи: це правда про тебе? <i>Yes, I have. / No, never.</i>") + '<div class="two">')
for i, (q, v, a) in enumerate(G2, 1):
    K["e2_%d" % i] = [a]
    s2 += row(i, q.replace("___", inp("e2_%d" % i, 95)) + ' <span class="hint">(%s)</span> %s' % (v, fb("e2_%d" % i)))
s2 += '</div>' + ctl("e2")

# 3 for / since
RULE3 = GB('<div class="gh">How long …? + for / since</div>'
           '<p>From the past <b>until now</b> → <b>present perfect</b>: <i>We <b>have had</b> the tree for two years.</i> (we still have it)</p>'
           '<p><b>for</b> + a period of time: <i>for two years · for a week · for a long time</i></p>'
           '<p><b>since</b> + the start: <i>since 2022 · since March · since Christmas · since I was 20</i></p>'
           '<p>❓ <b>How long have you had</b> your dog? — <b>For</b> two years. / <b>Since</b> 2024.</p>'
           '<p>🇺🇦 «Я маю собаку два роки» = <b>I’ve had</b> my dog <b>for</b> two years (не <s>I have my dog two years</s>).</p>')
G3 = [("I've had my dog ___ two years.", "for"), ("We've lived in Florida ___ 2021.", "since"), ("I've known my friend Ashley ___ I was 20.", "since"),
      ("She's worked at the hospital ___ ten years.", "for"), ("I haven't seen my family ___ Christmas.", "since"), ("We've played paddle ___ a long time.", "for"),
      ("I've been here ___ nine o'clock.", "since"), ("They've been married ___ six months.", "for")]
s3 = sh("Grammar", "How long …? for / since") + RULE3 + ins(3, "for or since? Choose.", "for + скільки часу · since + з якого моменту.") + '<div class="two">'
for i, (q, a) in enumerate(G3, 1):
    K["e3_%d" % i] = [a]
    s3 += row(i, q.replace("___", sel("e3_%d" % i, ["for", "since"], 90)) + " " + fb("e3_%d" % i))
s3 += '</div>' + ctl("e3")

# 4 How long questions
G4 = [("you / have / your dog", "How long have you had your dog?"), ("you / live / in Florida", "How long have you lived in Florida?"),
      ("you / know / your best friend", "How long have you known your best friend?"), ("she / work / at the hospital", "How long has she worked at the hospital?"),
      ("you / have / your car", "How long have you had your car?")]
s4 = (sh("Grammar") + ins(4, "Write the How long …? questions. Then answer them about you.", "Склади питання How long …? (have / has + V3). Потім дай відповіді про себе: For … / Since …"))
for i, (q, a) in enumerate(G4, 1):
    K["e4_%d" % i] = [a, a.rstrip("?")]
    s4 += row(i, "<i>%s</i><br>→ %s %s" % (q, inp("e4_%d" % i, 380, "How long have …?"), fb("e4_%d" % i)))
s4 += ctl("e4") + row("Me", "My answers (3–5 sentences): <i>I've had my dog for … / since …</i><br>" + ta("e4_me", "I've had my dog for … I've lived in … since …", 70))

# 5–6 listening
T5 = [("Tyler has known Ben for about ten years.", "True"), ("Jessica has known Ben since college.", "False"), ("Jessica has lived in Tampa for three years.", "True"),
      ("Tyler has been to Chicago.", "False"), ("Jessica ran a half marathon in October.", "True"), ("Tyler went to Mexico with his brother.", "False"),
      ("Tyler has had his dog since 2022.", "True")]
s5 = (sh("Listening", "a New Year's Eve party")
      + ins(5, "▶ Jessica and Tyler meet at a New Year's Eve party. Listen. True or False?", "Послухай розмову на новорічній вечірці. Правда чи ні? Можна ставити на паузу й перемотувати.")
      + audio_slot("9c-nye.mp3", "New Year's Eve party"))
for i, (q, a) in enumerate(T5, 1):
    K["e5_%d" % i] = [a]
    s5 += row(i, q + " " + sel("e5_%d" % i, ["True", "False"], 100) + " " + fb("e5_%d" % i))
s5 += ctl("e5")
G6 = [("We've been friends since ___.", "college"), ("I've known him since ___.", "March"), ("Before that, I lived in ___.", "Chicago"),
      ("My legs hurt for ___ days.", "three|3"), ("We swam in the sea at ___.", "night"), ("I'm going to learn ___.", "Spanish"), ("She's called ___.", "Daisy")]
SCRIPT = [("Jessica", "Hi! You're Tyler, right? Ben's friend?"), ("Tyler", "Yes! Hi. And you're Jessica?"), ("Jessica", "That's right. So, <b>how long have you known</b> Ben?"),
          ("Tyler", "Oh, <b>for</b> a long time. We've been friends <b>since</b> college. So, <b>for</b> about ten years. And you?"),
          ("Jessica", "<b>I've known</b> him <b>since</b> March. We work together."), ("Tyler", "Nice. Do you live here in Tampa?"),
          ("Jessica", "Yes. <b>I've lived</b> here <b>for</b> three years. Before that, I <b>lived</b> in Chicago. It was too cold!"),
          ("Tyler", "Ha! <b>I've never been</b> to Chicago. So, it's the last day of the year. <b>Has it been</b> a good year for you?"),
          ("Jessica", "Yes, it has. <b>I've run</b> my first half marathon this year! I <b>ran</b> it in October."), ("Tyler", "Wow! How <b>was</b> it?"),
          ("Jessica", "It <b>was</b> hard, and my legs <b>hurt</b> for three days. But it was a great experience. What about you?"),
          ("Tyler", "<b>I've been</b> to Mexico this year. I <b>went</b> there in July with my sister. We <b>swam</b> in the sea at night. It was amazing."),
          ("Jessica", "Oh, <b>I've never done</b> that! Do you have any plans for next year?"), ("Tyler", "Yes, <b>I'm going to</b> learn Spanish. <b>I've wanted</b> to learn it <b>for</b> a long time."),
          ("Jessica", "Good idea. My plan is simple. <b>I'd like to</b> get a dog."), ("Tyler", "Really? <b>I've had</b> my dog <b>since</b> 2022. She's called Daisy. You <b>should</b> get one! Dogs are great."),
          ("Jessica", "I know! Oh, look, it's almost midnight! Ten, nine, eight, seven…"), ("Both", "Happy New Year!")]
s6 = (ins(6, "▶ Listen again. Write the missing word.", "Послухай ще раз і впиши слово, яке чуєш.") + audio_slot("9c-nye.mp3", "Listen again"))
for i, (q, a) in enumerate(G6, 1):
    K["e6_%d" % i] = a.split("|")
    s6 += row(i, q.replace("___", inp("e6_%d" % i, 130)) + " " + fb("e6_%d" % i))
s6 += (ctl("e6") + '<details style="margin-top:14px"><summary style="cursor:pointer;font-weight:600">📄 Show the script (after you listen)</summary><div class="dlg">%s</div></details>'
       % "".join("<p><b style='width:auto;margin-right:6px'>%s:</b> %s</p>" % (w, t) for w, t in SCRIPT)
       + row("Talk", "Who is more like you, Jessica or Tyler? Why?<br>" + ta("e6_talk", "I'm like Jessica because I've run … / I'm like Tyler because I've had a dog since …", 50)))

# 7 present perfect or past simple: my year
G7 = [("This year I ___ three races.", ["have run", "ran"], "have run"), ("I ___ the Santa Run in December.", ["have run", "ran"], "ran"),
      ("___ you ever ___ a Christmas cake?", ["Have … made", "Did … make"], "Have … made"), ("Yes! I ___ one last week.", ["have made", "made"], "made"),
      ("It ___ delicious!", ["has been", "was"], "was"), ("We ___ our Christmas tree for two years.", ["have had", "had"], "have had"),
      ("My friend ___ to Qatar in 2023.", ["has been", "went"], "went"), ("___ you ___ any good films this year?", ["Have … seen", "Did … see"], "Have … seen"),
      ("Yes, I ___ a great film on Christmas Day.", ["have seen", "saw"], "saw")]
RULE7 = GB('<div class="gh">My year: present perfect or past simple?</div>'
           '<p><b>this year</b> (it isn’t finished), <b>ever</b>, <b>never</b>, <b>for / since</b> → present perfect: <i>This year <b>I’ve run</b> three races.</i></p>'
           '<p>a finished time (<b>in December, last week, on Christmas Day, in 2023</b>) → past simple: <i>I <b>ran</b> the Santa Run in December.</i></p>')
s7 = sh("Grammar", "my year") + RULE7 + ins(7, "Present perfect or past simple? Choose.", "Досвід / цей рік / for, since → present perfect. Є коли саме → past simple.")
for i, (q, o, a) in enumerate(G7, 1):
    K["e7_%d" % i] = [a]
    s7 += row(i, q.replace("___", sel("e7_%d" % i, o, 140), 1).replace("___", "…") + " " + fb("e7_%d" % i))
s7 += ctl("e7")

# 8 work with mistakes (from the 21 Dec lesson)
G8 = [("Maybe we will at home.", "Maybe we will stay at home.|Maybe we'll stay at home.", "у реченні немає дієслова: will + дієслово (stay)", "will needs a verb after it"),
      ("I have 9 countries.", "I've been to nine countries.|I have been to nine countries.|I've been to 9 countries.|I have been to 9 countries.", "досвід поїздок = have been to + місце", "for places you visited, say have been to"),
      ("There was a lot of people.", "There were a lot of people.", "people — це множина, тому were", "people is plural, so we say were"),
      ("We have the tree for 2 year.", "We've had the tree for two years.|We have had the tree for two years.|We've had the tree for 2 years.|We have had the tree for 2 years.",
       "з минулого до тепер = have had + for; і years у множині", "from the past until now = present perfect + for; plural years"),
      ("We pay dog.", "We pay for the dog.", "платити за щось = pay for", "pay for something"),
      ("I was 20 years.", "I was 20.|I was 20 years old.|I was twenty.|I was twenty years old.", "вік: I was 20 або I was 20 years old", "say 20 or 20 years old, not just 20 years"),
      ("For me no comfortable.", "It's not comfortable for me.|It is not comfortable for me.|It isn't comfortable for me.", "потрібні підмет і дієслово: It is + прикметник", "every sentence needs a subject and a verb: It is …"),
      ("My trainer told me you need running 3 kilometers.", "My trainer told me I needed to run 3 kilometers.|My trainer told me I needed to run three kilometers.|My trainer told me I need to run 3 kilometers.|My trainer told me I need to run three kilometers.",
       "need to + дієслово; про себе — I, не you", "need to + verb; she told me = I needed")]
s8 = (sh("Work with mistakes", "from our lesson on 21 December")
      + ins(8, "These sentences are from our last lesson. Write them correctly.", "Це речення з нашого уроку 21 грудня. Напиши правильно. Біля кожного — чому це помилка."))
for i, (wr, a, ua, en) in enumerate(G8, 1):
    K["e8_%d" % i] = a.split("|")
    s8 += row(i, '<s style="color:#b03a2e">%s</s> <span class="hint">🇺🇦 %s · 🇬🇧 %s</span><br>→ %s %s' % (wr, ua, en, inp("e8_%d" % i, 430), fb("e8_%d" % i)))
s8 += ctl("e8")

# 9 final speaking: my 2026 and my 2027
s9 = (sh("Speaking", "final task: my year")
      + ins(9, "It's the last day of the year! Prepare notes about your 2026 and your plans for 2027. Then your teacher interviews you, and you interview her.",
            "Останній день року! Підготуй нотатки про свій 2026 і плани на 2027. Потім учителька бере в тебе інтерв’ю, а ти — в неї.")
      + row("A", "3 things you <b>have done</b> this year (<i>This year I've …</i>)<br>" + ta("w9a", "This year I've run … / I've been to … / I've made …", 60))
      + row("B", "Details for one of them: <b>when? where? how was it?</b> (past simple)<br>" + ta("w9b", "I ran it in … It was …", 50))
      + row("C", "How long …? (<i>I've had / known / lived … for / since …</i>)<br>" + ta("w9c", "I've had my dog for … / I've played paddle since …", 50))
      + row("D", "One thing you <b>haven't done yet</b><br>" + ta("w9d", "I haven't … yet.", 40))
      + row("E", "Your plans for 2027 (<i>I'm going to … / I'd like to …</i>)<br>" + ta("w9e", "I'm going to run the Viking Run. I'd like to …", 50))
      + '<div class="dcbox"><div class="gh">Questions for your teacher</div><p><i>How long have you …? · Have you ever …? · What have you done this year? · What are you going to do in 2027?</i></p></div>'
      + model("m9", "This year I've run three races, and I've been to St. Augustine. I ran the Santa Run in December. It was hard, but I won! "
              "I've had my dog for two years. I've played paddle every Sunday since the summer. I haven't bought a new car yet. "
              "In 2027 I'm going to run the Viking Run in February, and I'd like to buy a new car.", "Show an example")
      + SELF)

sections = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5), ("6", s6), ("7", s7), ("8", s8), ("9", s9)]
html = page("9C", "How long …? My year", "Lesson",
            ["talk about your Christmas and the experiences you have had", "ask and answer How long …? with for and since",
             "say what you have done this year and when you did it", "talk about your year and your plans for next year"],
            "oa1-9c-lesson", CODE, sections, K,
            vocab=[("How long?", ["How long …?", "for + a period", "since + a start"]),
                   ("My year", ["this year", "not … yet", "a half marathon", "a plan for next year", "New Year's Eve"]),
                   ("Experiences (9B)", ["a running race", "experience", "It hurts."])])
p = os.path.join(OUT, "lessons", "9c", "all", "lesson.html"); os.makedirs(os.path.dirname(p), exist_ok=True)
open(p, "w", encoding="utf-8").write(html); print("wrote", p)
