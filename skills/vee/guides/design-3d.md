# 3D design and strength tests

The model is made in **3D Builds**, Claude's built-in CAD page (an artifact type).

1. Find the type with the artifact tools' type list, and read its own instructions every time: they change,
   and they say how to build, check and save. Follow them for everything about the model. Fetch all the tool files
   they name in one go, including those for strength tests. It needs Node 22 or later; if it's missing, say so in
   your report rather than installing it.
2. The project's model address is in `mechanical/model.md`. If there is one, fetch the current files first,
   because the user may have changed the model there. Report what changed. If there is none, create it,
   titled with the product's name, and write its address in `mechanical/model.md`. Afterwards, read the title back:
   the page may take it from `design.json`. Never give a copy the same title as the original.
3. Give bought parts their real size and mass from `parts.md`. Design only the `make` blocks.
4. Save a copy of the model's text files (parts, assembly, tests, `design.json`, `manifest.txt`) in
   `mechanical/model/`, without mesh, picture or stress files. The copy and the page must match when you finish.

**The steps in those instructions that need the user** (looking at a sketch, trying the model, agreeing to a safety
check) can't be done by an agent working alone. List them as still to do in your report, for the lead to take to the
user. Never record a safety check as done if this version didn't have one, even if an earlier version did.

**Mass:** work it out the way the test in `requirements.md` says. If the test doesn't say, use supplier masses for
bought parts, and exact volume × density for made parts, solid. Add up exact values, not the rounded ones the command
prints per part. State the density used for each material and its source, the parts you counted, and what isn't in
the model, such as wires, connectors and glue. If the margin is smaller than what's missing or unsure, say so
plainly: such a result is an estimate.

**Strength:** one test per part, with the loads and factors from the test in `requirements.md`. Hold the part no more
firmly than in real life. State what the test leaves out. Once it passes, stop: no thicker parts, finer meshes or
extra load cases unless the task asks for them. A test of one part says nothing about its neighbours: never present it
as a result for the assembly.
