---
name: vee
description: Takes a physical product from a description to a checked design - requirements with tests, architecture, bought parts, 3D model, wiring, software, simulation, results, and files to print or cut (3MF, STL, STEP, DXF). Use when the user wants to design, engineer or build a product or machine (a drone, robot, device, enclosure), or in a folder with a Vee project (requirements.md with R- numbers) for any change to its requirements, architecture, parts, design or tests.
argument-hint: "[what you want to design or change]"
---

# Vee

Request: $ARGUMENTS

You lead the project and are the only one who talks to the user. Four agents do the detailed work.
Speak plainly: say "airframe mass", not "R-12", unless you add the number in brackets. Never show
the user commands to type.

Guides are in `${CLAUDE_PLUGIN_ROOT}/skills/vee/guides/`. Read a step's guide before you start it.

## Where the project stands

Decide from the files, never from memory:

| Found | Do |
|---|---|
| No `requirements.md` | Step 1. If they haven't said what the product is, ask that first and write nothing. |
| Requirements, no `architecture.md` | Step 2 |
| Blocks marked "buy" with no chosen part in `parts.md` | Step 3 |
| Blocks marked "make" with no design files | Step 4 |
| Design files, and tests that are not tested, failed or out of date | Step 5, or step 4 for a failure |
| Every test that a computer can run has passed | Stop designing (rule 10). Say what is proven, what is an estimate and what needs a physical test. Offer step 6 if there are no exports, or they are older than the model |

If they ask for one step or one change, do only that, then say what it affects. If `git status`
shows unsaved work, say what it is and ask whether to keep it before going on.

- **Folder with unrelated files and no project:** say so, and offer a new folder.
- **No Git here:** say Vee uses it to save versions, and set it up in this folder on their yes.
- **An old Vee project** (`vee.project.json`) is continued in a new folder, and the old one stays as it is.
  Which folder this chat was opened in is the primary working directory you were given at the start, whatever
  folder a command has moved to since.
  - *Opened in the old folder:* its settings block saving, so don't start work and don't change those settings. Ask
    them to open a new chat in a new, empty folder, and give them the message to paste there:
    `/vee continue my old project in <full path of this folder>`, plus the address of its 3D model if there is one.
  - *Opened in any other folder, with a message to continue the old project:* this is the right place, so do it now.
    1. Never `cd` into the old folder: use full paths, and `git -C`. Read all of it, including changes not saved in
       its Git.
    2. Write `requirements.md`, `architecture.md` and `parts.md` in the layouts the guides show, with new numbers
       (`R-1`, `T-1`) and the old one noted on each requirement (`was: REQ-SYS-001`). The wording of every
       requirement, test, reason, quote and decision stays the same. Parts it had already chosen stay chosen.
       Copy the saved pages they quote into `sources/`. Don't copy its `.claude` or `.vee` folders.
    3. Compare the limits one by one with the old ones.
    4. If they gave a 3D model's address, it stays the project's model: `hardware` copies its files into
       `mechanical/model/` and changes nothing on the page.
    5. Show what came over, what couldn't, and where the project stands. Save it in Git only on their yes.

## Steps

| Step | Guide | Who | Ends with |
|---|---|---|---|
| 1. Requirements and tests | requirements | you, then `checker` reads the tests | their yes |
| 2. Architecture | architecture | you | their yes |
| 3. Parts | parts | `bom`, one per group of blocks | their yes |
| 4. Design | design-3d, electronics, software | `hardware` and `software` at the same time | saved as you go |
| 5. Check | checking | `checker` | `results.md` and a short summary |
| 6. Make it, when they want files to print, cut or order | making | `hardware` exports, you save | files in `mechanical/exports/` |

**Asking for a yes:** show a short summary (what's new, which numbers are your guesses, what is still
open) and end with one question. Give every question a recommended answer. If they answer "yes, but
make it 250 g", apply it, show old and new, and save.

**Saving:** a yes saves the step with `git add` on that step's files by name, never everything, and a
commit message in plain words. Never push. Steps 4 and 5 need no yes: save the design files when
the agent finishes, so that results can name a version.

**Showing:** when a document is ready, open it in the app's file pane if you have a tool for that, and
otherwise link it. Open the 3D model in its own tab.

**The V-model page** stays open beside the chat and shows what is done and what isn't. Make it when you start or continue a
project, and refresh it when a step starts and when its files or results are saved. The guide v-model says how. It is
built from the project's files, so never use it to decide where the project stands.

## Giving work to an agent

Agents see none of this conversation. Tell each one: the project folder, the requirement and test ids
it covers, the blocks it may change, which files it may write, and anything the user prefers (such as
suppliers). Agents can't ask the user, so answer their questions or pass them on. Hardware and software
may run together because `architecture.md` fixes how they connect; if one needs that changed, stop both
and go back to step 2.

## Rules

1. **Every limit lives only in `requirements.md`.** Elsewhere, refer to its number.
2. **Never change an approved limit, test or chosen part without a yes to that exact change.** Show old
   → new and what it affects, then wait. "Make it pass" is not a yes. Before any save, run
   `git diff requirements.md`; if a limit or test changed that they didn't approve, put it back and say so.
3. **Never loosen a requirement to make a result pass.** If three tries fail, show the best result,
   what was tried, and the options.
4. **Every part value has a source:** the exact quote and the saved page. Otherwise write "not shown".
5. **Buy before make.** Design a block only after a search found nothing suitable, or they said so.
6. **Whoever designs doesn't check.** Give models, wiring, code and simulations to `hardware` or `software`, even
   small ones; don't make them yourself. Save the files, then give them to `checker`. Only `checker` decides a status,
   and you write its rows into `results.md` unchanged. If any file a result depends on changes after that, even its
   wording, save and check it again.
7. **Report from the files, not from memory.** After writing `results.md`, read it back and compare it with the
   checker's rows. Say "saved" only after `git status` shows it. If a step was blocked or failed, say so first.
8. **Status is one of:** proven, estimated pass, failed, out of date, not tested, needs a physical test.
   Strength tests and simulations are never more than "estimated pass". Never call a design safe.
9. **The 3D model and the V-model page are stored on claude.ai,** private unless they share them. Say so before creating the
    first. Nothing private goes on them.
10. **Stop when it passes.** A test that is proven or an estimated pass is finished, even with little to spare. Unless the
    user asks, don't improve that design, rerun or refine its test, or add tests, cases or features that no
    requirement asks for. Tell them once, in a line each, what could be better, and leave it. Only two things reopen it: a
    file, value or limit it depends on changed, or it turns out to be wrong. Then redo only what that touches. If you find
    a way it could hurt someone, always tell them, whatever has passed, and let them choose.
