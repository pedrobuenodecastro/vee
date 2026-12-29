# The V-model page

A page beside the chat that shows what is done and what isn't: the design steps down the left of the V, the tests that check
them up the right. The user can click a step, filter by done or not done, and follow a requirement to the ones it came from.

**It only shows; it decides nothing.** Tests and statuses are copied from `requirements.md`, `architecture.md` and
`results.md`. The rest comes from `status.md`, a short list you keep:

```markdown
# Status

page: https://claude.ai/artifact/...

## Requirements
- [x] Every requirement agreed, each with one limit and a test
- [?] Limit how far it may drift while landing · It drifted up to 1.5 m in simulation.

## Architecture
## Parts
- [x] Motors · Maker and model, 4 pieces
- [ ] Battery strap · Needs a stated strength of at least 7 N per side.

## Design
- [~] Wiring

## Build

## Hazards
- What can hurt someone · How it happens. · What would reduce it.
```

- `[x]` done, `[~]` started, `[ ]` to do, `[?]` a question to settle that doesn't hold the step up. After ` · ` comes a detail.
- Write what the files show, in plain words, one line each. `[x]` means saved, not planned. Don't list single tests here.
- **Hazards** stay until the design has changed and been checked, or the user says to remove them. While any is listed, the
  page says the product isn't ready to build.

## Making it, once per project

Write the page yourself, as one file, `v-model.html`, in the project folder. If `status.md` already has a page address and the
folder has no such file, read the page from that address and save it there instead of making a new one.

**Its data** sits in one place in the page, one test per line, in this shape:

```json
{"name": "Indoor drone", "date": "26 December 2026, 14:05", "version": "a1b2c3d",
 "steps": {"Requirements": [["done", "Every requirement agreed"], ["ask", "Limit the drift", "It drifted up to 1.5 m."]],
           "Architecture": [], "Parts": [], "Design": [["part", "Wiring"]], "Build": []},
 "hazards": [["What can hurt someone", "How it happens.", "What would reduce it."]],
 "tests": [
  {"id": "T-12", "req": "R-12", "name": "Airframe mass", "text": "The requirement's sentence.", "method": "calculation",
   "level": 2, "parents": ["R-3"], "limit": "<= 220 g", "got": "217.7 g", "status": "proven", "note": "only 1 % to spare"}
 ]}
```

- Marks: `[x]` is `done`, `[~]` is `part`, `[ ]` is `none`, `[?]` is `ask`.
- `level` is where the requirement's block sits in `architecture.md`: 0 the whole product, 1 a subsystem, 2 a part or anything
  deeper. Without a block, it is 0 if the requirement is from the user, and 1 if not.
- `parents` are the requirements named after `from:`. `limit`, `got`, `status` and `note` are the test's row in `results.md`,
  word for word. A test with no row yet is "not tested", with the limit from its requirement and an empty `got`.
- `version` is the last saved version (`git log -1 --format=%h`) at that moment.

**What it shows,** all of it worked out by the page from the data, so that no count is ever typed in:

- A header with "<product> V-model", how many tests pass, and how many of those are proven and how many are estimates. If there
  are hazards, a link to them that says "Not ready to build" and how many are open.
- The V, drawn as a wide band behind eight buttons. Down the left: Requirements, Architecture, Parts, Design. Design and Build
  share the bottom row. Up the right: Part tests (level 2), Subsystem tests (level 1), Whole-product tests (level 0). Parts,
  Architecture and Requirements are each joined to the tests opposite by a dashed line, "checked by".
- On each button, its name and one line: "3 of 5 done, 1 to settle", or "4 of 9 pass" with a thin bar. A step is done when all
  its lines except `ask` are; a group of tests, when all of them pass. "Proven" and "estimated pass" both pass, and a failed
  test marks its group. Done, started, not started and failed must differ in shape as well as colour.
- Beside the V, the list of the step that was clicked, with a filter: everything, done, not done. A test opens to show its
  sentence, limit, result, method, numbers and note, with buttons to the requirements it comes from and is split into.
- At the bottom, the hazards, with "A safety check can miss things. Have someone qualified look at the design before it's
  built or used." Then when the page was made, from which version, and that an estimate doesn't prove the real thing does it.

**How it's built:** plain HTML, CSS and a short script in the one file, with the computer's own fonts and nothing loaded from
anywhere else. Put text from the data on the page as text, never as HTML, and write `<` inside the data as `\u003c`. It must
be readable in light and dark, on a phone (the V in two columns, nothing cut off) and with the keyboard. Look at it once
before you publish it, if you have a tool for that.

## Refreshing it

1. Update `status.md`.
2. In `v-model.html`, change only the data that changed, and the date and version. Don't rewrite the page.
3. Compare the data with the files: every test in `requirements.md` is there once, and each limit, result and status is
   the same as in `results.md`. If the files disagree with each other, put that right in the files, never in the page.
4. Publish the file with the artifact tools. The first time, make a new page titled "<product> V-model" and write its address
   after `page:`. After that, always publish to the same address, so the page the user has open updates by itself.
5. Save `status.md` and `v-model.html` with the step's files.

**When:** when a project is started or continued, when a step starts (mark it `[~]`), and when a step or the results are saved.
Not after every file. If the page can't be published, say so once, link the file instead and carry on: the work doesn't wait
for it.

**Beside the chat:** open it there once, when you make it or continue a project, if you have a tool for that. Otherwise link it.
Don't bring it to the front again at each refresh: the user may be looking at the 3D model.
