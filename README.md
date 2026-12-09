# Mad Minute Auto — Demo

One-minute automotive knowledge drills from **Mana Industries LLC**.

**Open it:** https://manafest01.github.io/MadMinute/

**All apps in one place (Hub):** https://manafest01.github.io/MadMinute/hub/

## Put it on your phone (with its own icon)
1. Open the link above on your phone.
2. **iPhone (Safari):** tap Share → **Add to Home Screen**.
   **Android (Chrome):** tap ⋮ → **Install app** (or Add to Home Screen).
3. Open it once from the new **AUTO** icon. After that it works with **no internet**.

## What's inside
Six subjects:
- **Shop Safety**: 8 topics, 491 questions, built on OSHA and ANSI rules: PPE, Hazard Communication (SDS), Fire Safety, Lifts/Jacks & Stands, Tools & Equipment, Air & Exhaust, Electrical Safety, Emergencies & First Aid
- **Automotive Technician**: 8 topics, ordered easy to hard (Tires & Wheels → Brakes → Steering & Suspension → Engine → Drivetrain → Heating & A/C)
- **Basic Maintenance**: oil & filter service, fluids & levels, belts/hoses/filters, battery/lights/wipers, under-car checks, and inspections & intervals
- **12 V & 48 V Electrical**: batteries, starting & charging, wiring, sensors & actuators, test tools, and 48 V mid-voltage systems
- **Vehicle Networks**: CAN, LIN and other networks, OBD-II & UDS, automotive Ethernet, and DoIP
- **High Voltage**: HV safety & PPE, isolation, HVIL & interlocks, contactors & shutdown, HV battery & BMS, and inverter, motor & charging

A **Shop Path** card on the home screen walks a new tech through all six subjects in order: Shop Safety → Basic Maintenance → Tires & Wheels → Brakes → Steering → 12 V & 48 V → Engine → Drivetrain → Vehicle Networks → High Voltage. Tap any step to jump to it.

**Vocab flashcards** for every topic (term, plain meaning, shop tip; 40 per topic in Shop Safety and Maintenance), plus **symbol flashcards** that show schematic symbols in circuit order, with **Drill my misses** and a hands-on **Circuit Lab** where you tap parts of a 12 V lamp circuit and watch the meter readings change.

Placement test, ranks (Trainee → Master Tech), progress timeline, and a sample manager crew view. Progress is saved only on your device. No account, no Claude, no internet needed after the first open.

Training content only. Always follow the manufacturer's service procedure and your employer's safety program.

## Also here: Mad Minute Biology
One-minute drills for a college freshman General Biology course — 12 topics, 637 questions, from chemistry of life through ecology.

**Open it:** https://manafest01.github.io/MadMinute/biology/

Add it to a phone's home screen the same way (it gets its own **BIO** icon). Its progress is kept separate from the Auto demo.

## Also here: Mad Minute Music
One-minute drills for college music majors — 7 subjects, 300+ questions each (2,114 total):
Applied Lessons, Harmony & Theory, Aural Skills (ear training with real sound), Sight Reading & Sight Singing (real staff notation), Keyboard Skills (drawn piano keyboard), Music History, and Music Composition.

A **Music Path** card walks through all seven subjects in 24 steps, easy to hard.

**Open it:** https://manafest01.github.io/MadMinute/music/

Add it to a phone's home screen the same way (it gets its own **MUS** icon). Sound plays on the device, so ear training works offline too. Its progress is kept separate from the other apps.

## Also here: Mad Minute Dev
One-minute drills from first line of code to junior full-stack and DevOps — 9 subjects, 1,369 questions, levels Beginner → Junior → Intermediate → Senior:
Dev Vocabulary, Programming Fundamentals, Read & Debug (predict the output, spot the bug, reading errors, working with AI code), Git & Version Control, Front-End, Back-End, Full Stack & Architecture, DevOps & Kubernetes, and **Real-World Problems** (scenarios based on what developers hit most: Git disasters, async surprises, CSS fights, database surprises, "works on my machine", and production fires).

- **Dev Path**: 38 steps, easy to hard, across all 9 subjects.
- **Recall first**: answer from memory before the choices appear (active recall).
- **Skills checkup + Roadmap**: one test across everything, then a map of your gaps and your next 3 moves.
- Code questions show real, scrollable code.

**Open it:** https://manafest01.github.io/MadMinute/dev/

Add it to a phone's home screen the same way (it gets its own **DEV** icon). Its progress is kept separate from the other apps.

## Also here: Mad Minute NETA
One-minute drills for electrical testing and commissioning, built around NETA's exam outline. 4 subjects, 27 topics, 432 questions, with levels that match NETA's: **L1 Trainee → L2 Assistant → L3 Certified → L4 Senior**.
- **Electrical Safety**: risk & job briefings, arc flash & boundaries, PPE & rubber gloves, lockout/tagout, grounds & hipot safety, codes & NETA standards
- **Testing Fundamentals & Theory**: units & math, three-phase power, reading drawings, faults & grounding, insulation theory, CTs & PTs, protection & ANSI device numbers
- **Component Testing**: visual/mechanical & infrared, insulation resistance, hipot/VLF/power factor, grounding & batteries, transformers, breakers & switchgear, relays & CT testing, cables & fault locating, motors/arresters/capacitors
- **Systems & Commissioning**: documentation, the commissioning process, functional & trip testing, ATS & emergency power, generators & paralleling

A **NETA Path** card walks through all 27 topics, easy to hard. **Vocab flashcards** for every topic (241 cards: term, plain meaning, on-the-job tip).

**Open it:** https://manafest01.github.io/MadMinute/neta/

Add it to a phone's home screen the same way (it gets its own **NETA** icon). Its progress is kept separate from the other apps. Study aid only: questions are original, not NETA's; the ANSI/NETA standards, NFPA 70E and the NEC always win.

## Also here: Mad Minute Electrical
The original Mad Minute electrical theory, back on the phone side, plus Electrical Engineering Technology. 2 subjects, 13 topics, 1,010 questions.
- **Electrical Trade** (the original build): electrical fundamentals, Ohm's & Watt's law, grounding & bonding, PPE & arc flash, lockout/tagout, transformers, switchgear
- **Electrical Engineering Technology**: industrial safety, AC/DC circuits, digital electronics, PLCs, computer programming, CAD

An **Electrical Path** card walks through all 13 topics, easy to hard. Vocab flashcards for the EET topics.

**Open it:** https://manafest01.github.io/MadMinute/electrical/

Add it to a phone's home screen the same way (it gets its own **ELEC** icon). Its progress is kept separate from the other apps.

How the engine got here, stage by stage: [ENGINE_HISTORY.md](ENGINE_HISTORY.md)

---
## In every app: Skills checkup, Roadmap and Recall first
- **Skills checkup**: one test across every subject, about 2 questions per topic. Stop any time; it picks up where you left off.
- **Roadmap**: what you have, what's missing, and your next 3 moves. "Copy roadmap as text" to share it with a manager or teacher.
- **Recall first**: the choices stay hidden until you've pulled the answer from memory. Switch it on or off on Home.

These live in one shared file (`shared/mm-learn.js`), so an improvement there reaches every app.

---
© 2026 Mana Industries LLC. All rights reserved. This demo is provided for evaluation only. No part of it may be copied, modified, redistributed, or resold without written permission.


## Working on the code
AI assistants and developers: start with **[AGENTS.md](AGENTS.md)**. To rebuild or extend the demo with Grok or another AI, use **[GROK_STARTER_PROMPT.md](GROK_STARTER_PROMPT.md)**.
