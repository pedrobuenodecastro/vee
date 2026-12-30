# The V-model page

A page beside the chat that shows what is done and what isn't: the design steps down the left of the V, the tests that check
them up the right. The user can click a step, filter by done or not done, and follow a requirement to the ones it came from.

**It only shows; it decides nothing.** Tests and statuses are read from `requirements.md`, `architecture.md` and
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

**To make or refresh it:**

1. Update `status.md`.
2. Run `python3 ${CLAUDE_PLUGIN_ROOT}/skills/vee/tools/v_model.py <project folder> <temporary folder>/index.html`. Put right every
   line that starts with `CHECK`, in the project's files and never in the page.
3. Publish that file with the artifact tools. The first time, make a new page titled "<product> V-model" and write its address
   after `page:`. After that, always publish to the same address, so the page the user has open updates by itself.
4. Save `status.md` with the step's files.

**When:** when a project is started or continued, when a step starts (mark it `[~]`), and when a step or the results are saved.
Not after every file. If the page can't be published, say so once and carry on: the work doesn't wait for it.

**Beside the chat:** open it there once, when you make it or continue a project, if you have a tool for that. Otherwise link it.
Don't bring it to the front again at each refresh: the user may be looking at the 3D model.
