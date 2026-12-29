import json
R=json.load(open('results_E479.json')); W={'SHOW':'Can show','LABEL':'Show with a label','WAIT':'Wait','OTHERS':'Someone else\'s'}
out=['''# E-479: the series, scene by scene: what we can show truthfully today

Date 2026-12-28. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. The idea is Christopher's (2026-12-28 15:30, DR-195): once the building designs are complete, a limited documentary series showing the project built, launched, flown, landed, finished and lived in.

## Plain-language summary

- **Of 33 scenes, 13 can be shown now,** 12 can be shown if they carry a "not decided yet" label, 5 have to wait, and 3 belong to someone else's vehicle or building.
- **The life inside is the strong part.** Planting, harvest, cooking, eating, the waste loop, air and water, a reactor failure, a fire and a lost cargo ship all have drawings and records behind them.
- **The gap is the building of it.** From the moment a room comes off the lander until the first power comes on, no scene is ready. Nothing on record says what lifts a room, what carries it 2 km, what order the pieces go together, or how the base is started up.
- **So the most useful next work for the series is one new sheet:** the build and start-up sequence. The design needs it anyway, and it has been an open item since December 1 (OI-305).
- **The new walkthrough (E-478) can be the film set.** It is built from the drawings part by part, so when a sheet changes, the set changes with it.

## Suggested episodes [CL]
''']
for e in range(1,9):
    L=[x for x in R['rows'] if x['episode']==e]; out.append(f"\n### {e}. {L[0]['name']}\n\n| Scene | Today | What has to come first |\n|---|---|---|")
    for x in L: out.append(f"| {x['scene']} ({', '.join(x['records'])}) | **{W[x['label']]}** | {x['first'][:1].upper()+x['first'][1:] if x['first'] else 'Nothing'}{' ('+x['item']+')' if x['item'] else ''} |")
out.append('''
## How it was sorted

- **Rules were fixed first** (prereg_E479.md): "can show" needs a record for what is there, its size and the order things happen, with at least two records named.
- **Control:** the harvest cycle came out "can show", as it should.
- **Decoys:** a crane lifting a room off the lander came out "wait", as it should; a planted scene citing a record that doesn't exist was caught by the script.
- **Both predictions were right:** under half the scenes are ready, and none between landing and first power.

## What it takes to make [CL]

1. **Close the gaps** in the order above. Each one is drawing work.
2. **One scene as a test,** from the "can show" list. The harvest cycle already moves in the walkthrough, so it is the cheapest place to learn what an episode takes.
3. **Every scene carries its source** the way the walkthrough does, so a viewer can ask "how do you know?" and get an answer.
4. **Sound, narration, a crew worth following, and film-quality rendering** are not things this record can supply. They need people, or tools that may cost money, and nothing is spent without Christopher's yes.

## A correction along the way

My first pass opened two new items, for the build sequence and for start-up. A wider search of the whole record then found the gap already logged (OI-305, with OI-285 for starting from no power), so I used those instead. No scene changed its label.

## Limits

- I drafted the scene list after reading the records, so this is a sorted review, not a blind one.
- "Can show" means the record supports it. It doesn't mean the design has been proven to work.
- Maturity 1: one desk review by one reviewer.
''')
open('E-479_series_scene_list_report.md','w').write('\n'.join(out))
