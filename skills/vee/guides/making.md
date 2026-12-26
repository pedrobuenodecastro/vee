# Files for making it

Exports are what someone needs to print, cut or order the product. The design itself is the text in
`mechanical/model/`; exports are made from it, and can always be made again.

**When:** the user asks for files, or the design is checked and they say yes to your offer. Not after every
change: each export carries its time, so repeating it fills Git with changes that aren't real.

**Before exporting**
- The model page and `mechanical/model/` match, and the lead has saved the model in Git. An agent asked to export
  an unsaved model stops and says so.
- The lead tells the user about any test of these parts that failed, is out of date, hasn't been run or doesn't cover
  its requirement, and asks whether to go on.
- For printing, ask which printer they have, once. It decides the bed size and how parts are laid out.

**Which file** (the 3D Builds command makes them all from `mechanical/model/`; see its help on options and print):

| For | File | Notes |
|---|---|---|
| their own filament printer | 3MF, one per full print bed | parts laid out, with walls, infill and plastic; the usual choice |
| another slicer or a printing service | STL, one per part | shape only: list the plastic, walls and infill beside it |
| a machine shop, or another CAD program | STEP, whole product and one per part | exact shape; leaves out sculpted parts and imported meshes, so name any |
| a laser, waterjet or router service | DXF, one per flat part | flat outline in mm. The command makes it only for parts marked `made by laser`: for another cutting process, mark them that way in a temporary copy and export from there |

Bought parts appear only in the whole-product STEP, never in a file of their own. Afterwards, check that every made
part is in a file, in the right count.

**Saving:** put them in `mechanical/exports/`, named after the part or print bed (`payload-plate.dxf`, `print-1-petg.3mf`), renaming
what the command calls `-1`, `-2`. Each time, remove the last set first, so that no old file stays behind; Git keeps it. Add `mechanical/exports/README.md`:

```markdown
Made from model version a1b2c3d on 2026-12-26.
| File | Parts in it | Make it | How | Material and settings |
|---|---|---|---|---|
| print-1-petg.3mf | guard ×2, leg ×2 | once | filament print | PETG, 3 walls, 40 % infill |
| side-panel.step | side panel ×1 | 3 times | any | PETG |
```

The first time, add these lines to `.gitattributes`, so that Git stores the files exactly as they are:

```
*.step -text -diff
*.dxf -text -diff
*.stl binary
*.3mf binary
```

The lead commits the exports together, then tags the commit `made-1`, `made-2` and so on, so that a printed part can be traced
to its design. If the files are over 50 MB together, ask before saving them in Git.

**Are the exports still good?** Run `git diff --name-only <model version> -- mechanical/model`. If it lists a part or
the assembly, the exports are out of date: say so before anyone prints or orders, and offer new ones.

Always say that someone qualified should check the design before the product is used.
