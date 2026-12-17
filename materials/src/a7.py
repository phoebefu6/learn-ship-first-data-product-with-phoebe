from pagelib import *
PAGE = dict(
 level=3, accent="three people", aud=["Anyone with a working page and one tester", "No launch experience needed"],
 agenda=["Who, where and what you tell them", "launch to three"],
 desc="Choose three people for a first launch, put the page where only the right people can open it, and write a launch note under 100 words.",
 sub="Your page works and one person has tried it. Now other people will use it when you are not in the room. A first launch can be very small. Three people are enough to show you what you missed, and few enough that you can speak to each of them. Today you choose the three, decide who can open the page, and write the note they will read.",
 intro_h2="Where this session sits",
 intro="In session 6 one person tested your page while you watched. Today it goes to three people, who will use it in their own work. The example is <strong>Wrenfold, a constructed bike-share company</strong>. Its trips are real, from Helsinki in May 2021. Its crew, its planner and its launch are constructed.",
 win="Three named users, a launch note under 100 words, and the name of the person to call when a number looks wrong. You also leave with one page for the colleague who covers when you are away.",
 parts=[
  dict(covers="who comes first", h2="Three people, chosen for three reasons", mins=5,
   lede="Choose each person because they can show you something the others cannot. Three people who do the same job at the same hour will tell you the same thing three times.",
   fig=fig("a7a", 338, "One page on a screen leads to three people. The crew lead asked the question and shows whether the answer is useful. The evening crew lead has the same job on another shift and shows whether it works at another hour. The operations planner is nearby with a different need and shows where the product ends. Everyone else waits behind a closed door.", "three people, three different things to learn, and a door that stays closed for now", [
     screen(40, 118, 150, 96), bar(62, 176, 18, 24, "soft"), bar(90, 162, 18, 38, "soft"), bar(118, 170, 18, 30, "soft"), bar(146, 182, 18, 18, "soft"), label(115, 238, "your page", "L", "middle"),
     arrow(198, 146, 288, 76), arrow(198, 166, 288, 166), arrow(198, 186, 288, 254),
     person(300, 36, "mint"), label(362, 58, "The person who asked", "B"), label(362, 76, "the crew lead", "L"), label(362, 94, "shows you: is the answer useful?", "S"),
     person(300, 130, "mint"), label(362, 152, "The same job, another shift", "B"), label(362, 170, "the evening crew lead", "L"), label(362, 188, "shows you: does it work at 16:00?", "S"),
     person(300, 224, "mint"), label(362, 246, "Nearby, with a different need", "B"), label(362, 264, "the operations planner", "L"), label(362, 282, "shows you: where does it stop?", "S"),
     line(667, 36, 667, 112, dash=True), door(640, 122), line(667, 208, 667, 290, dash=True)] +
     [person(730 + i * 41, 66 + j * 60, "white", .7) for i in range(3) for j in range(3)] +
     [label(788, 268, "everyone else", "L", "middle"), label(788, 286, "after the two weeks", "S", "middle"), label(30, 324, "Put a name beside each reason. If you cannot reach the person this week, choose someone else.", "N")]),
   cards=[("live", "Why three", 3, "<p>With one user you cannot tell a problem with the page from one person's habit. With thirty you cannot speak to everyone, and a wrong number becomes thirty messages.</p>" + table(["Person", "Why them", "At Wrenfold"], [["The one who asked", "They know whether the answer is useful", "The crew lead, before 8:00"], ["The same job, another shift", "They use it at another time and were not part of the design", "The evening crew lead, at 16:00"], ["Nearby, a different need", "They show you the edge of what it does", "The operations planner, once a week"]]) + "<p>Three is a practical choice, not a rule from research. If you have only two people, start with two.</p>"),
     ("live", "Keep it closed for two weeks", 2, "<p>You may be asked to send it to the whole department. Say: \"Three people are trying it until the 14th. Then I will tell you what we learned.\" Give a real date.</p><p>The first days will show you small problems. Most people open a new page once. If that one visit is on a bad morning, they may not come back.</p>"),
     ("self", "The third person will ask for more", 2, "<p>The person with a different need will probably ask for a new view. Thank them, write it on the \"not now\" list from session 2, and do not build it yet. Wait and see whether they use what already exists.</p>")],
   story="<strong>A government starts small too.</strong> The United Kingdom's guide for public services describes a step called beta, where a real service meets real users. It says: \"You'll start in private beta by inviting a limited number of people to use your service.\" A public version comes later. Those services may have very many users in the end. Yours can also begin with a short list of names."),
  dict(covers="who can open it", h2="Know how far your link reaches", mins=5,
   lede="Before you send a link, find out who else could open it. The answer depends on where the page lives and how it was set up. It does not depend on who you sent it to.",
   fig=fig("a7b", 336, "A page with three zones around it, separated by two walls with doors. In the first zone are people you name, who are invited one by one. Behind the first door is anyone with a company login. Behind the second door is anyone with the link, which means the page is public.", "each open door lets in everyone on the other side of it", [
     label(160, 28, "PEOPLE YOU NAME", "B", "middle"), label(470, 28, "ANYONE WITH A COMPANY LOGIN", "H", "middle"), label(752, 28, "ANYONE WITH THE LINK", "H", "middle"),
     screen(34, 116, 124, 90, "mint"), label(96, 226, "your page", "L", "middle"),
     person(190, 62, "mint", .85), person(234, 130, "mint", .85), person(190, 198, "mint", .85),
     path("M296 44 C322 62 330 90 330 116"), door(303, 124), path("M330 210 C330 238 322 262 296 280"),
     path("M596 44 C622 62 630 90 630 116"), door(603, 124), path("M630 210 C630 238 622 262 596 280")] +
     [person(x, y, "tint", .7) for x, y in [(382, 70), (440, 70), (498, 70), (411, 138), (469, 138), (527, 138), (382, 206), (440, 206), (498, 206)]] +
     [person(x, y, "white", .7) for x, y in [(682, 70), (732, 70), (782, 70), (706, 138), (756, 138), (806, 138), (682, 206), (732, 206), (782, 206)]] +
     [label(160, 302, "you invite each one", "S", "middle"), label(470, 302, "IT or the platform team sets this up", "S", "middle"), label(752, 302, "this is public: open data only", "R", "middle"), label(30, 326, "Test it: open the link in a private browser window. If the page appears with no login, it is public.", "N")]),
   cards=[("live", "Where the page may live", 3, "<p>To put a page on a computer that other people can reach is called to <strong>deploy</strong> it. Where you may deploy depends on the data.</p>" + table(["Your data", "Where it goes", "Who to ask"], [["Company data", "Only hosting your company has approved", "IT or the platform team"], ["Open data, for practice", "Streamlit Community Cloud is one free choice", "Nobody, but read the licence"], ["A spreadsheet", "The company's shared drive, with three names on it", "Whoever owns the folder"]]) + "<p>Ask early. The answer can take longer than building the page. Your question can be short: \"Three colleagues need to open a small internal page with trip counts. Where should it live?\"</p>"),
     ("live", "A link that anyone can open is public", 2, "<p>A long, strange address is not a lock. People forward links, and links stay in old messages.</p><p>On Streamlit Community Cloud the setting follows your repository, the online folder that holds your code. Its documentation says: \"if your repo is private your app will be private and if your repo is public your app will be public\". And: \"A private app will not be visible to anyone else unless you grant them explicit permission.\" A private app there still sits outside your company, so it is not a place for company data without approval.</p>"),
     ("self", "Give each person only what they need", 2, "<p>Your three users need to read the page. They do not need to change the code or open the trip file. Security people call this least privilege: each person has \"the minimum necessary to accomplish assigned tasks\".</p><p>Keep passwords out of the code too. For a company setup on Amazon's cloud, with logins and a private address, see <a href=\"https://phoebefu6.github.io/learn-ship-data-app-aws-with-phoebe/\">Ship a Data App on AWS</a>.</p>")],
   story="<strong>The link that went further than the note.</strong> At constructed Wrenfold, the analyst first put a practice version on a public address. It used only the open trip data, so no harm was done. Then they opened the link on a personal phone with no login, and it worked. For the real launch they asked the platform team for a place behind the company login. It took three days, and the launch moved to the Monday after."),
  dict(covers="what you tell them", h2="A short note, then five quiet minutes", mins=5,
   lede="The launch has two pieces. A note says what the page is for and who to call. Then you sit beside each person for five minutes while they use it for the first time.",
   fig=fig("a7c", 346, "On the left, a launch note with five parts: what it answers, what it does not, when it is ready, what a bad morning looks like, and who to call. On the right, a user at a screen with the analyst sitting beside them. A five-minute line below: at 0 they open the link, from 1 to 4 you watch and stay quiet, at 5 you ask one question.", "the note says who to call, and the five minutes show what the note forgot", [
     doc(30, 24, 400, 276, "white", 0),
     label(52, 58, "1 · What it answers", "H"), label(52, 76, "bikes needed today at five stations", "S"), label(52, 108, "2 · What it does not", "H"), label(52, 126, "other stations, or special events", "S"),
     label(52, 158, "3 · When it is ready", "H"), label(52, 176, "by 7:00 each morning", "S"), label(52, 208, "4 · What a bad morning looks like", "H"), label(52, 226, "\"not ready\", and the last good answer", "S"),
     bar(42, 244, 376, 44, "mint"), label(52, 262, "5 · Who to call", "B"), label(52, 279, "the analyst, by name, with a number", "I"),
     person(496, 62, "mint", 1.2), screen(572, 52, 170, 104), bar(598, 116, 20, 28, "soft"), bar(630, 100, 20, 44, "soft"), bar(662, 108, 20, 36, "soft"), bar(694, 122, 20, 22, "soft"), person(772, 62, "white", 1.2),
     label(522, 166, "they click", "L", "middle"), label(798, 166, "you watch", "L", "middle"),
     line(496, 222, 826, 222), dot(496, 222, 7, "soft"), dot(562, 222, 7, "mint"), dot(760, 222, 7, "mint"), dot(826, 222, 7, "soft"),
     label(496, 206, "0", "A", "middle"), label(562, 206, "1", "A", "middle"), label(760, 206, "4", "A", "middle"), label(826, 206, "5 min", "A", "middle"),
     label(484, 250, "they open", "S"), label(484, 265, "the link", "S"), label(661, 250, "you stay quiet", "B", "middle"), label(661, 267, "and write down every pause", "S", "middle"), label(846, 250, "you ask", "S", "end"), label(846, 265, "one question", "S", "end"),
     label(30, 330, "The question: \"What will you do next with this number?\"", "N")]),
   cards=[("live", "The first five minutes", 3, "<p>Let them open the link themselves, on the device they will really use. Then stay quiet. If you explain the page, you will not find out what it fails to explain.</p><ul><li>Note where they stop, and what they read first.</li><li>If they ask what something means, ask: \"What would you expect?\" Then answer.</li><li>At the end, ask: \"What will you do next with this number?\"</li></ul><p>Before you leave, show them the message for a bad morning. They should see it once before it is real.</p>"),
     ("live", "Keep the old way for two weeks", 2, "<p>Do not remove the spreadsheet on launch day. Leave it in place, so people can compare the two and go back to it if the page fails.</p><p>Set the date now. After two weeks, ask each person: \"Do you still open the sheet? For what?\" If they do, the sheet holds something your page does not. If nobody does, make it read-only, and tell people where the new page is. For bringing a whole department to a new way of working, see <a href=\"https://phoebefu6.github.io/learn-change-management-with-phoebe/\">Change Management for Data and AI</a>.</p>"),
     ("self", "A page for the day you are on holiday", 3, "<p>\"Who to call\" must still work when you are away. Write one page for the colleague who covers. It answers three questions: how to run it again, where the file comes from, and who owns it. For the starter product, the first answer is one line:</p><pre><code>python refresh.py --today 2021-05-09</code></pre><p>It prints <code>OK</code>, or <code>HELD:</code> and the reason. When it says HELD because the file is late, your colleague waits for the file and runs the line again. They do not need to fix the code. For a spreadsheet, write down which file to paste, into which tab, and which cell turns red.</p>")],
   story="<strong>What the note had forgotten.</strong> At constructed Wrenfold, the evening crew lead opened the page and waited ten seconds before speaking. \"So is this for tonight?\" The note said \"today\". For someone who starts at 16:00, most of today is over. The analyst added one line to the note: \"The number is for the whole day, from midnight to midnight.\" It had taken one quiet minute to find.")],
 demo=dict(h2="Launch to three", lede="Use your own product. You will finish with three names, a note you can send, and a list of what could stop you. If your page is not ready, write the note anyway: it will show you what is missing.",
  fig=fig("a7d", 250, "Four steps. Three people chosen, a note written, a rehearsal with a partner at a screen, and a list of things that could stop launch day.", "choose, write, rehearse, then look for what could stop you", [
     person(34, 64, "mint", .9), person(82, 64, "mint", .9), person(130, 64, "mint", .9), label(102, 164, "Choose three", "L", "middle"), label(102, 182, "4 min", "S", "middle"), arrow(184, 94, 236, 94),
     doc(262, 46, 76, 92, "tint", 4), label(300, 164, "Write the note", "L", "middle"), label(300, 182, "7 min", "S", "middle"), arrow(364, 94, 416, 94),
     person(432, 64, "soft", .9), screen(482, 58, 100, 70), person(592, 64, "white", .9), label(532, 164, "Rehearse with a partner", "L", "middle"), label(532, 182, "7 min", "S", "middle"), arrow(646, 94, 698, 94),
     bell(724, 64, "red"), door(790, 52), label(786, 164, "What could stop it?", "L", "middle"), label(786, 182, "4 min", "S", "middle"), label(30, 226, "Your partner plays a real user. They know nothing about your page except the note.", "N")]),
  steps=[("<strong>Choose your three.</strong> Four minutes. Write a role, the reason for each person, and the day you will sit with them.", "★ Wrenfold's three", """
The crew lead            asked the question        Mon, 7:15
The evening crew lead    same job, another shift   Mon, 16:00
The operations planner   nearby, different need    Tue, 11:00"""),
   ("<strong>Write the note.</strong> Seven minutes. Five parts, fewer than 100 words. Count them. Put a person's name and number at the end, not a team mailbox.", "★ The launch note, 85 words", """
From Monday you can see how many bikes each of our five
busiest stations needs today: [link]

It covers the whole day. It does not cover other stations
or special events.

It is ready by 7:00. If the data is late or incomplete,
the page says so and shows the last good answer with its
date.

Please keep the spreadsheet open too for two weeks, so you
can compare.

If a number looks wrong, call me: [name, number]. When I
am away, call [name, number]."""),
   ("<strong>Rehearse the first use.</strong> Seven minutes, about three each way. Give your partner the note and the page, or a sketch of it. They think aloud. You say nothing and write down every pause. Change one line of the note afterwards.",),
   ("<strong>List what could stop launch day.</strong> Four minutes. Write three things, who can fix each one, and the date you will ask. Then write the three lines for the person who covers for you.", "★ Wrenfold's list, and the cover page", """
Could stop us                        Who       Ask by
The page is outside company login    platform  Wednesday
The evening lead has no account      IT        Wednesday
A bad file on the first morning      me        test Friday

When I am away
Run it again:          python refresh.py  (prints OK or HELD)
The file comes from:   the trip system, overnight
                       if late, call the data engineer
Who owns it:           the analyst. Cover: [name, number]""")],
  bad=("A launch note that answers nothing", "Hi all! Excited to share our new operations dashboard.\nPlease explore it and let us have your feedback!\n\nWhich question does it answer? When is it ready?\nWho do I call when it is wrong?")),
 home_h2="Before session 8", home=["Ask where your page may live, and test the link in a private browser window.", "Send the note to your three people, then sit with each of them for five minutes.", "Ask the person who covers for you to run the product once, using only your page. Fix what they could not find.", "Start a small log with one line for each working day: who opened it, what broke, what people asked. Tell your users you keep it. Session 8 uses it."],
 quiz=[dict(q="You have the crew lead who asked the question. Who is the most useful second person?", a=1, o=["Another member of the same morning crew, at the next desk", "The lead of the evening crew, who has the same job at another hour", "The head of the department, who can tell everyone about it", "A data colleague, who can check how the code is written"], why="They have the same need under different conditions, so they can show you something the first person cannot. At Wrenfold, that was what \"today\" means at 16:00."),
  dict(q="You sent the link to three colleagues only. It opens in a private browser window with no login. What is true?", a=3, o=["It is private, because only three people have the address", "It is private as long as the address is long and hard to guess", "It is safe for company data if you ask the three not to share it", "It is public, so it may hold only data that anyone may see"], why="Who can open a page depends on its settings. The people you chose to tell do not change that. Move it behind a login, or keep only open data on it."),
  dict(q="It is launch day, and the page works well. What do you do with the old spreadsheet?", a=0, o=["Keep it for two weeks, then ask who still uses it and for what", "Delete it today, so that people have to use the page", "Keep it for ever, so that nobody can complain", "Hide it, and wait to see whether anyone notices"], why="People can compare the two, and they have something to use if the page fails. The date matters as well: without one you will look after two answers for a long time.")],
 sources=[(1, "Starting with a limited number of people", "GOV.UK Service Manual, beta phase, updated February 2021, read at source"), (1, "Public and private apps", "Streamlit documentation, share your app, read at source December 2026"), (1, "The minimum access for a task", "NIST glossary, least privilege, read at source"), (1, "The command, and the words it prints", "From the starter product, run by us. Trips: HSL Helsinki, May 2021, CC BY 4.0"), (0, "Wrenfold, its three users and its launch", "Constructed for teaching. Starting with three people is our advice, not a research result")],
 cheat=[("Three reasons", "Who asked, the same job elsewhere, nearby with a different need."), ("Closed for two weeks", "Give a date when you will tell the others."), ("Company data", "Only on hosting the company has approved. Ask early."), ("Link test", "If it opens in a private window, it is public."), ("Five parts of the note", "Answers, does not, when, bad morning, who to call."), ("Two weeks side by side", "Keep the old sheet, then ask who still opens it.")],
 next="Three people have your page and a name to call. Session 8 looks at what they did with it in the first two weeks, and helps you decide whether to keep it, fix it or stop.")
