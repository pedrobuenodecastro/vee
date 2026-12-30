<div align="center">

# Vee

### The way to engineer real products with Claude

**Describe what your product has to do. Vee takes it from requirements to parts, a 3D model, wiring,
software, checked results and files you can print.**

A Claude Code plugin · Works in the Claude desktop app · One command

</div>

```text
DECIDE                                                               CHECK

1. Requirements - - - - - - - - - - - - - - - - - - - -  Check the product
   \                                                                  /
    2. Architecture - - - - - - - - - - - - - - -  Check them together
       \                                                          /
        3. Parts - - - - - - - - - - - - - - -  5. Check each part
           \                                                  /
                  4. Design: 3D model, wiring, software
```

You decide down the left, and Vee checks up the right: every check answers a decision on the same line.

## Start

In the Claude desktop app, open a new folder in the Code tab and type:

> `/vee` A small indoor drone that hovers for 7 minutes with a 150 g payload and comes home on low battery

That's the only command. From there, you talk: "make it 250 g", "what's proven so far?", "find a lighter
battery", "give me the files to print". Come back days later, type `/vee`, and it continues where the project
stands.

More to try:

- `/vee` A desk lamp with a 3D-printed arm that holds a 300 g head and runs from USB-C
- `/vee` A weatherproof box for a garden sensor that lasts a month on one battery charge
- In a project you already started: "Make the payload 250 g. What does that change?"

## Why Vee

Ask a chatbot to "design a drone" and you get confident numbers that nobody checked. Vee makes Claude work the
way good hardware teams do: decide what the product must do and how to test it, then design, then have someone
else check.

- **Every requirement has a test.** One sentence, one limit, one way to prove it.
- **Every part value has a source.** Thrust, mass and price are quoted from a saved page. What a supplier
  doesn't publish is written "not shown".
- **Buy before make.** Vee designs only what you can't buy.
- **Whoever designs doesn't check.** A separate agent looks for what is missing or wrong.
- **Old results don't count.** Change a part, and the results that relied on it are marked out of date.
- **It stops when it passes.** Vee doesn't keep polishing a design that meets its tests unless you ask.
- **Your limits stay yours.** "Just make it pass" gets you options, not a quietly weaker requirement.

## From idea to files you can print

| Step | What you get | You |
|---|---|---|
| 1. Requirements | what it must do, and a test for each point | approve |
| 2. Architecture | blocks, connections, mass and power, and a picture | approve |
| 3. Parts | chosen parts with price, stock and quoted values | approve |
| 4. Design | 3D model, wiring, software, simulations | watch, or step in |
| 5. Check | what is proven, estimated, failed or still open | read |
| 6. Make it | 3MF, STL, STEP and DXF files to print, cut or order | ask for them |

The 3D model is a 3D Builds page: turn it, change it and test it in a tab next to your chat.

A V-model page stays beside the chat too. It shows what is done, what isn't and any open hazards, and it updates as the
work is saved. Click a step to see what's in it, or a test to see its limit, result and the requirements it links to.

## The team

Claude leads four agents, and is the only one who talks to you.

| Agent | Does |
|---|---|
| **BOM** | finds parts you can buy, with a source for every value |
| **Hardware** | 3D parts, strength tests, mass, wiring, power, print files |
| **Software** | code with tests, firmware settings, simulations |
| **Checker** | checks every test and result, and fixes nothing itself |

## Your project is plain files

```text
requirements.md   what it must do, and how each point is tested
architecture.md   blocks, connections, mass and power
parts.md          chosen parts and why
sources/          the saved pages the part values are quoted from
mechanical/       the 3D model's files, and exports/ to print, cut or order
electrical/       wiring and its checks
software/         code and its tests
simulation/       flight, battery and other simulations
results/          the full output of every test run
results.md        every test, its status and the version it was run on
status.md         what is done and to do in each step
v-model.html      the V-model page, which shows all of this at a glance
```

Versions are saved in Git, so you can see what changed and go back. Each set of print files is tagged, so you can
trace a printed part to its design.

## Install

You need:

- a Claude account that can make 3D Builds
- the Claude desktop app
- [Claude Code](https://claude.com/claude-code) in the terminal, version 2.1.292 or later, to install the plugin
- Git, Node.js 22 or later, and Python 3

In a terminal, run:

```bash
claude plugin install vee --marketplace pedrobuenodecastro/vee
```

Then start a new local session in the desktop app's Code tab and type `/vee`.

Vee is tested on Mac. Nothing in it is specific to Mac, so it should work on Windows and Linux too, but that hasn't
been tested yet.

## Good to know

- **The 3D model and the V-model page are stored on claude.ai,** private until you share them. The page holds your
  requirements, results and status list. The project's files stay in your folder.
- **Vee has no servers and collects nothing.** It works through Claude, so your messages and the files Claude reads go
  to Claude, as in any other chat.
- **3D models use Claude's own tools.** Claude downloads the 3D Builds tools from claude.ai and runs them on your
  computer with Node.js.
- **Parts searches use the web.** Search words, such as "2004 motor 25 g", go to the search service, and Claude opens
  suppliers' pages.
- **Strength tests are estimates,** one part at a time. Vee says what each one leaves out.
- **Custom circuit boards and airflow simulation aren't included.** Wiring between bought modules is.
- **Vee doesn't certify anything.** Have someone qualified check a design before you rely on it.

## Help

- **`/vee` doesn't show up:** start a new session. If it's still missing, run the install command again.
- **The 3D model can't be made:** check that `node --version` says 22 or later, and that your Claude account can make
  3D Builds.
- **Vee can't save:** it needs Git, and asks before setting it up in your folder.

For anything else, [open an issue](https://github.com/pedrobuenodecastro/vee/issues). For a security problem, open one
that asks for a private contact, and leave the details out.

## What's inside

One skill, nine short guides and four agents, all in plain text. No programs, no servers, no hooks, nothing running in the
background.

```text
skills/vee/SKILL.md   the steps and the rules
skills/vee/guides/    one guide per kind of work
agents/               the four agents
.claude-plugin/       what Claude needs to install Vee
```

To change how Vee works, download this repository, install Vee with the folder's path in place of `pedrobuenodecastro/vee`, edit
these files and start a new session.

## License

[MIT](LICENSE)
