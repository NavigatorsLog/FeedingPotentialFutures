# Nightly automated review (E-246)

AI safety gate not passed; human review required (DR-25).

Plain-language summary: every night one coordinator re-checks the question ledger. It finds answers that went out of date and answers them again. It deals out review packets with planted wrong answers. Four blind reviewers read them in parallel: two packets, each read by two different Claude models. Only the coordinator holds the answer key. If every check passes, the results go to the repository and the public Quality control page. If anything fails, nothing is published and Christopher gets a short note. Decided by Christopher 2026-12-03 [CBH]: key in a private repo, nightly with 4 reviewers, a mix of models, publish when the check passes.

## Roles

| Role | Holds the key? | Writes |
|---|---|---|
| Coordinator (the scheduled session) | yes, only while cutting and scoring | answers it re-answers, packets, run record, site data |
| Reviewer (general-purpose subagent, one per packet per model) | never | its own verdict file in /tmp/verdicts/ |

## Order of a run

1. Clone `NavigatorsLog/FeedingPotentialFutures` (push) and `NavigatorsLog/m2t-ledger-keys` (push) to `/home/user/ledger-keys`.
2. `cd question-ledger && python3 tools/nightly.py status projects/mars-to-table`. If it lists missing answers or answers needing review because they went STALE, re-answer them first with `tools/answer.py` from a new batch file (copy every field when re-confirming; see README). Reopened items in `reviews/reopen.json` are re-answered too, then marked `closed` with the date and the new answer.
3. `LEDGER_KEYS=/home/user/ledger-keys/keys python3 tools/nightly.py cut projects/mars-to-table 2 64 <seed>`, seed = the date as YYYYMMDD.
4. Push the key repo, then delete the local key clone (`rm -rf /home/user/ledger-keys`), so no key is on disk while reviewers run. Record that in the run file. Reviewers run as the same user, so file permissions would not stop them; absence is the only barrier, plus their instructions. They could in principle clone the key repo themselves; this is a known limit, stated in E-246.
5. Build the reviewers' copy: `python3 tools/nightly.py review_tree /tmp/review_tree`, then copy tonight's packets into `/tmp/review_tree/review_packets/`. Reviewers get {REPO}=/tmp/review_tree and their packet path inside it. (Fix 5, after blind review P112: in the full repository a reviewer could look up the published answer and spot a planted one.) **Since 2026-12-29 (E-488): each reader gets its own copy, made fresh, and never one another reader has used.** A first reader had left a working file with its verdicts in the shared copy in P360 and P363.
6. Launch four reviewer subagents at once (general-purpose, run in background), one per packet per model: models `opus` and `sonnet` [CL]. Each gets `tools/reviewer_prompt.md` with its placeholders filled. Wait for all four.
7. Clone the key repo again. For each packet: `LEDGER_KEYS=... python3 tools/nightly.py combine projects/mars-to-table PNNN /tmp/verdicts/PNNN_opus.json /tmp/verdicts/PNNN_sonnet.json`. Copy the verdict files into `reviews/verdicts_PNNN_<model>.json`.
8. `python3 tools/nightly.py finish projects/mars-to-table`.
   - Exit 0 (PASS): commit everything on `main` with the attribution lines, push. ~~Netlify~~ GitHub Pages publishes `site/` (DR-205).
   - Exit 1 (FAIL): commit nothing to `main`. Push the work to branch `nightly/<date>` and the run record to the key repo.
9. Push the key repo (keys and a copy of the run record). Send one push message.

## Hard limits

- Write only to the two repositories above. No Drive, Sheet, D: drive or other repository changes.
- Never edit a frozen preregistration, a hash, or a past review. Strike through superseded text; never delete it.
- Never change `check_ledger.py`, `nightly.py`, `reviewer_prompt.md` or the decoy method during the E-246 window. A fault in them is reported and stops publishing; it is fixed in an attended session.
- Never spend money, create accounts, or contact anyone.
- If a usage limit stops the run part way, publish nothing; the next night starts over.
- **Search before saying "missing" (E-489, amendment A7).** Before a record says that something is not on record, search the whole catalog for it by several words and write down what was searched. Blind readers found twice in one night that a mass I had called missing was in our own record.
- **Times come from the clock.** Preregistrations give the time from `date`, never from memory (E-489 and E-490, time_note.md).
- **Start readers from a neutral folder (2026-12-29).** A reader inherits the folder my shell is in. The second reader of P391 started in the folder that holds finished verdicts and one of its commands was blocked there. Nothing showed that it had read them, and nothing could prove that it had not, so P391 was set aside and its four answers were read again by two new readers in P392.
- **Before saying "first", "only" or "none" (E-509).** The rule above about "missing" was broken again: an answer called E-509 the first check of its kind when five were on record. "First", "only", "no other" and "never" need the same search, with what was searched written in the answer.
- **Rebuild the evidence index before recording (2026-12-29).** `answer.py` stamps answers with the index as it stands. After any change to the catalog, a decision or a sheet, run `build_evidence_index.py` first; five answers had to be recorded twice in this release because I had not.
- **`nightly.py cut` takes the number of packets first, then the size, then the seed.** I gave them in the wrong order and it cut 21 packets. The 20 extra ones were set aside before any reader saw them.
- **Readers read their instructions before their first command (2026-12-29).** The second reader of P409 listed the folder for verdicts before it had read the rule against that. The folder was empty, because the first reader's file had already been moved out, so its reading counts. The prompt now says it first.
- **A reader re-reads only what is inside its copy (2026-12-29).** The first reader of P413 opened its own saved command output, which the program keeps outside the copy, and said so. File read times show that my notes with the answers were not opened, so its reading counts. The prompt now says: if output is cut off, narrow the search instead of opening the saved file.
- **Test the walkthrough by tap, and trust no names (2026-12-29, E-524, DR-211).** Christopher found a hatch button that did nothing on a phone and handrails that floated. My checks had pressed a key instead of tapping, and had counted any piece named after the shell as fixed to it. Before a release that changes the walkthrough, run `tap_E524.py` (taps only, emulated phone), `sound_E524.py` and `ground.py`, all in `projects/mars-to-table/evidence/E524`.
- **A pipe must end at what it serves (2026-12-29, E-525, DR-212).** Three pipes came up through a walkway and joined nothing, and the floating check passed them because they touched the floor. Run `dump_lines.py` and `ends.py` (`evidence/E525`) before a release that changes the walkthrough. My first rule still missed two of the three on the old version, because "near something" is not "near the right thing": always run the control with the finished check, not with the first draft of it.
- **Two views of one thing must be compared with each other (2026-12-29, E-528, DR-214).** Christopher found that "How it is built" and "Outside" showed two different bases. Each had passed its own checks against the drawings; nothing had compared the two. A part shown in more than one view is now made in one place. Before a release that changes the walkthrough run `same.py`, `rays.py` and `load.py` (`evidence/E528`), and look at both views in every state of the soil button, on Mars and on the Moon. The same holds between a sheet's list and the model (2026-12-30, E-533): the joint list gave every pump, exchanger and coil a clamp with a valve on each side, and the model drew them on one kind of pipe only. `joint_rows_check.py` (`evidence/E533`) counts each row in both; run it on the model as it was, too, and it must fail there.
- **Water needs a way back, and every pipe a next pipe (2026-12-30, E-527, DR-215).** The sheets and the model showed plant food going up and nothing coming down, and nobody had asked. For every flow drawn, ask where it goes next until it is back where it started. My first layout then passed its sums with two downpipes in the air, because the sums never asked whether the pipes touch. `clash_E527.py` (`evidence/E527`) asks now; run it when a route changes, and rebuild `pipes.json`, sheet D-303 and the model from the same list.
- **Look inside the title block, and add up every load again when machines are added (2026-12-30, E-539).** Four new notes ran into the title block and the build did not notice; run `python3 tools/check_title_block.py` before a release that changes a sheet. The base's power total had missed the newest machines and still used older lighting figures: when a machine is added, give it a line in `inputs_E539.json`'s sorting and run the totals again, with the decoy machine left in.
