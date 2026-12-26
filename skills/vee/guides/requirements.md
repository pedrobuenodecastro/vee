# Requirements and tests

Write each requirement with its test. A limit you can't test needs rewording.

1. Ask what it's for, who uses it, where, and what would make it a failure. Ask at most four questions
   at once, each with a recommended answer. Ask once about needs people forget: safety, noise, charging,
   what happens when something fails, size, budget. Record a budget as a note; Vee can't check cost yet.
2. Write what the product must do, then split each limit over the blocks that share it (mass, power).
   Say which come from the user and which you derived. A number you guessed is marked `guess`.
3. State the need, not a design: "ready again within 3 hours", not "150-minute charge".
4. One sentence, one limit, one unit. Use a pattern:
   - always: "The drone shall …" · while something holds: "While hovering, the drone shall …"
   - after a trigger: "When the battery reaches 20 %, the drone shall …"
   - when something goes wrong: "If Wi-Fi is lost, then the drone shall …"
5. Before adding one, look for an existing one on the same thing, and change that instead.
6. Cover every kind of work in the product: mechanical, electronic and software. An empty kind is a gap.

```markdown
## R-12 Airframe mass
The airframe, with its guards and payload mount, shall weigh no more than 220 g.
- block: airframe · limit: mass <= 220 g · from: R-02 · source: derived
- why: leaves 280 g for power and 130 g for propulsion under the 1 kg total
- test T-12 (calculation): sum of all airframe parts in the 3D model, bought parts at their supplier's mass
```

`from` names the requirement it comes from, or `user`. `source` is `user`, `derived` or `guess`.

**Tests.** The test has the requirement's number (`T-12a`, `T-12b` for several). Say the method, the
conditions with values, and which value is compared with the limit:

| Method | For |
|---|---|
| calculation | sums and formulas from sourced values or the model |
| strength test | one part under load in 3D Builds |
| simulation | behaviour over time: flight, battery, control |
| software test | code run on the computer |
| inspection | something you can see in the design |
| physical | anything only the real thing can show |

**3D Builds tests one part at a time.** For a load on an assembly, follow the load from where it acts to
where the product is held, and write one strength test for each part on the way. State load factor and
safety factor.

**For a mass test,** say which parts count, down to the screws and wires, and whether printed parts count as solid or
as printed.

Before asking for the yes, give the file to `checker` to read the tests, and fix what it finds. A limit
can change later, but only with a new yes; keep the old value in `why` ("was 12 min until 2026-12-17").
