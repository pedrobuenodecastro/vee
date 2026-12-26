# Results and checking

**Whoever runs a test** saves its full output in `results/T-<n>.txt`, starting with:

```
test: T-12
measured: mass 217.7 g
used: R-12 mass <= 220 g
depends on: mechanical/model/main.asm.txt mechanical/model/guard.part.txt
command: how to run it again
```

`depends on` lists every design file that could change the answer, by name. `used` lists every limit,
condition and part value the test took from the documents. Don't list
`requirements.md`, `architecture.md` or `parts.md` in `depends on`: they change for many reasons, and `checker` compares
the values in `used` with them instead. Output with no measured value is a failure.

**`checker` decides the status** of each test:

1. **Coverage.** Read the requirement's sentence, then the test, then what was really run. Does the run cover
   all of it: every part, load, condition and case? For a load on an assembly, name every part that carries it
   and look for a test of each. Name what is missing.
2. **Values.** Do the limits and part values in `used` match the documents today? Are the sources real?
3. **Sense.** Work out the size of the answer by hand. If it's far off, say so.
4. **Current.** Run `git log -1 --format=%h -- results/T-<n>.txt` for the version saved with the result, then
   `git diff --name-only <version> -- <depends on>`. Any file listed, saved or not, makes it out of date.

| Status | When |
|---|---|
| proven | the calculation, inspection or software test covers the whole test, from sourced values, and meets the limit |
| estimated pass | the same, by a strength test or simulation, or with a value that is a guess or has no source, or with a margin smaller than what was left out |
| failed | it misses the limit, or gave no value |
| out of date | something it depends on has changed since |
| not tested | nothing run yet, or what was run doesn't cover the test |
| needs a physical test | only the real thing can show it |

**One status per test, never two.** Coverage comes first: if any part, load, condition, case or step written in the
test was left out of the run, it is "not tested", however good the number and however little you think it matters. Put
the number and what is missing in the note. A run that is handed the answer it should find out (such as being told
that the battery is worn) doesn't cover that case. The way out is a fuller run, or a new wording of the test that the
user says yes to. If you couldn't rerun something, say so in the note.

A requirement is only as good as its weakest test.

**`results.md`** starts with the date and one line per status with its count, then:

| Test | Requirement | Measured | Limit | Status | Design version | Checker's note |
|---|---|---|---|---|---|---|
| T-12 | R-12 Airframe mass | 217.7 g | <= 220 g | proven | a1b2c3d | only 1 % to spare |

Every test in `requirements.md` has a row, including those not run.
