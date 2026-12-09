import re, os, shutil, sys
trades = open(sys.argv[1]).read()
repo = sys.argv[2]
src, dst = f'{repo}/neta', f'{repo}/electrical'
if os.path.exists(dst): shutil.rmtree(dst)
shutil.copytree(src, dst)
for f in os.listdir(f'{dst}/flashcards'): os.remove(f'{dst}/flashcards/{f}')

# --- pull the two packs out of Trades verbatim
starts = [(m.start(), m.group(1)) for m in re.finditer(r'^\{ id: "([a-z0-9-]+)", name: "', trades, re.M)]
def seg(pid):
    for i,(s,p) in enumerate(starts):
        if p == pid:
            e = min(starts[i+1][0] if i+1 < len(starts) else len(trades), trades.index('\n];', s))
            t = trades[s:e]
            # cut at end of this pack's object
            t = t[:t.rindex('}')+1]
            return t
packs = {}
for pid in ['electrical', 'eet']:
    t = seg(pid)
    t = re.sub(r'storeKey: "[^"]*"', '', t)  # use per-app key fallback
    t = t.replace(f'{{ id: "{pid}",', f'{{ id: "{pid}", storeKey: "mmelec_state_{pid}",', 1)
    t = t.replace(',  ,', ',').replace(', ,', ',')
    packs[pid] = t
def topics(pid):
    body = re.search(r'topics:\s*\{([^}]*)\}', packs[pid]).group(1)
    return re.findall(r'"?([A-Z])"?\s*:\s*"([^"]+)"', body)
def order(pid):
    m = re.search(r'order:\s*\[([^\]]*)\]', packs[pid])
    return re.findall(r'"([A-Z])"', m.group(1)) if m else [k for k,_ in topics(pid)]
DISC = '  disclaimer: "Study aid. Questions are original. The NEC, NFPA 70E, OSHA, manufacturer data and your employer\'s safety program always win.",\n'
for pid in packs:
    if 'disclaimer:' not in packs[pid]:
        packs[pid] = re.sub(r'(\n\s*topics:)', '\n' + DISC.rstrip('\n') + r'\1', packs[pid], count=1)

h = open(f'{dst}/index.html').read()
# replace BUILTIN_PACKS
a = h.index('const BUILTIN_PACKS = [')
b = h.index('\n];', a)
h = h[:a] + 'const BUILTIN_PACKS = [\n' + packs['electrical'] + ',\n' + packs['eet'] + '\n' + h[b+1:]

# path: original electrical order, then EET easy to hard (safety first)
tn = {pid: dict(topics(pid)) for pid in packs}
eet_order = ['S', 'A', 'D', 'P', 'G', 'C']
steps = [(('electrical', k)) for k in order('electrical')] + [('eet', k) for k in eet_order if k in tn['eet']]
path = 'const SHOP_PATH = [\n' + ',\n'.join(f'  {{ pack: "{p}", keys: ["{k}"], name: "{tn[p][k]}" }}' for p,k in steps) + '\n];'
a = h.index('const SHOP_PATH = ['); b = h.index('];', a) + 2
h = h[:a] + path + h[b:]
h = h.replace('/* ---------- NETA path: one easy-to-hard route across the NETA subjects', '/* ---------- Electrical path: one easy-to-hard route across the Electrical subjects')

# sample crew
E_T = [tn['electrical'][k] for k in order('electrical')]
X_T = [tn['eet'][k] for k in order('eet')]
crew = '''const SAMPLE_CREW = (() => {
  const ELEC = %s;
  const EET = %s;
  const lvN = ["Helper", "Apprentice", "Journeyman", "Master"];
  const pk = (name, order, rank, levels, focus, missed) => {
    const lv = {}; order.forEach((t, i) => lv[t] = levels[i] || 0);
    return { name, rank, order, levels: lv, lvNames: lvN, focus, missed };
  };
  const mk = (name, pattern, streak, packs) => {
    const days = {};
    lastNDays(14).forEach((d, i, all) => { const m = pattern[(all.length - 1 - i) %% pattern.length]; if (m) days[dayKey(d)] = { min: m, n: Math.round(m * 4), c: Math.round(m * 3) }; });
    return { id: "sample-" + name, name: name + " (sample)", updatedAt: Date.now(), streak, days, packs };
  };
  return [
    mk("Marcus", [14, 10, 0, 12, 9, 0, 0], 3, {
      electrical: pk("Electrical Trade", ELEC, "Apprentice", [3, 2, 2, 2, 1, 1, 1],
        [{ t: "Ohm's & Watt's Law", misses: 6, level: 1 }],
        [{ q: "V = 12 V and R = 4 Ω. What is I?", t: "Ohm's & Watt's Law", lv: 2, a: "3 A", e: "I = V ÷ R = 12 ÷ 4 = 3 A.", n: 4 }]) }),
    mk("Dana", [22, 18, 20, 0, 15, 12, 0], 8, {
      electrical: pk("Electrical Trade", ELEC, "Journeyman", [4, 4, 3, 3, 3, 2, 2], [], []),
      eet: pk("Electrical Engineering Technology", EET, "Apprentice", [3, 2, 2, 1, 1, 0], [], []) }),
    mk("Luis", [0, 6, 0, 0, 7, 0, 0], 0, {
      electrical: pk("Electrical Trade", ELEC, "Helper", [2, 1, 1, 1, 0, 0, 0],
        [{ t: "Lockout/Tagout", misses: 5, level: 1 }], []) })
  ];
})();''' % (repr(E_T).replace("'", '"') if '"' not in ''.join(E_T) else None, str(X_T).replace("'", '"'))
# careful: names contain apostrophes -> build JSON instead
import json
crew = crew.replace(crew.split('\n')[1], '  const ELEC = ' + json.dumps(E_T) + ';', 1) if False else crew
a = h.index('const SAMPLE_CREW = (() => {'); b = h.index('})();', a) + 5
crew = re.sub(r'const ELEC = .*?;\n', 'const ELEC = ' + json.dumps(E_T) + ';\n', crew, count=1)
crew = re.sub(r'const EET = .*?;\n', 'const EET = ' + json.dumps(X_T) + ';\n', crew, count=1)
h = h[:a] + crew + h[b:]

# names, keys, labels
h = h.replace('mmneta_', 'mmelec_')
h = h.replace('content="MM NETA"', 'content="MM Electrical"')
h = h.replace('Mad Minute NETA: one-minute drills for electrical testing and commissioning, NETA Level 1 to Level 4.', 'Mad Minute Electrical: one-minute drills on electrical theory, safety, transformers, switchgear and EET.')
h = h.replace('<small class="auto-tag">NETA</small>', '<small class="auto-tag">ELECTRICAL</small>')
h = h.replace('NETA path · step', 'Electrical path · step').replace('aria-label="NETA path steps"', 'aria-label="Electrical path steps"')
h = h.replace('Mad Minute NETA ·', 'Mad Minute Electrical ·')
h = re.sub(r'<title>[^<]*</title>', '<title>Mad Minute Electrical</title>', h, count=1)

# flashcards: convert Trades vocab decks for these packs
decks = {}
for m in re.finditer(r'^\{ id: "[^"]+", pack: "(electrical|eet)", topic: "([A-Z])", name: "[^"]*", cards: \[(.*?)^\] \}', trades, re.M | re.S):
    pid, k, body = m.groups()
    rows = re.findall(r'\["fc-[^"]*",("(?:[^"\\]|\\.)*"),("(?:[^"\\]|\\.)*"),("(?:[^"\\]|\\.)*")\]', body)
    decks.setdefault(pid, {}).setdefault(k, []).extend(rows)
tags = ''
for pid, d in decks.items():
    out = f'(window.MM_FLASH_DECKS = window.MM_FLASH_DECKS || {{}}).{pid} = {{\n'
    for k, rows in d.items():
        out += f'{k}: [\n' + ''.join(f'  [{a}, {b}, {c}],\n' for a,b,c in rows) + '],\n'
    out += '};\n'
    open(f'{dst}/flashcards/{pid}.js', 'w').write(out)
    tags += f'<script src="flashcards/{pid}.js?v=1"></script>\n'
h = re.sub(r'(<script src="flashcards/[a-z]+\.js\?v=\d+"></script>\n)+', tags, h, count=1)
open(f'{dst}/index.html', 'w').write(h)
print({p: {k: len(v) for k, v in d.items()} for p, d in decks.items()})

# sw.js
s = open(f'{dst}/sw.js').read()
s = s.replace('Mad Minute NETA service worker', 'Mad Minute Electrical service worker')
s = re.sub(r'const VERSION = "mm-neta-v\d+"', 'const VERSION = "mm-elec-v1"', s)
s = s.replace('k.startsWith("mm-neta-")', 'k.startsWith("mm-elec-")')
fc = ', '.join(f'"flashcards/{p}.js?v=1"' for p in decks)
s = re.sub(r'"flashcards/safe\.js\?v=1".*?"flashcards/sys\.js\?v=1"', fc, s, flags=re.S)
open(f'{dst}/sw.js', 'w').write(s)
m = open(f'{dst}/manifest.webmanifest').read()
m = m.replace('"Mad Minute NETA"', '"Mad Minute Electrical"').replace('"MM NETA"', '"MM Electrical"')
m = m.replace('One-minute drills for electrical testing and commissioning, NETA Level 1 to Level 4.', 'One-minute drills on electrical theory, safety and equipment, plus Electrical Engineering Technology.')
open(f'{dst}/manifest.webmanifest', 'w').write(m)
