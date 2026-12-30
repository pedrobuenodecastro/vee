# Architecture

`architecture.md` holds the blocks, how they connect and how the mass and power add up.

- **Blocks:** the product, its subsystems and their components, down to what is bought or made as one
  thing. Include software (on the product, on a computer) and things not carried, such as a charger.
- **Buy or make:** hardware starts as `buy`. It becomes `make` only after a parts search finds nothing,
  or the user says so; write the reason. Existing software (an autopilot) is `buy`.
- **Values** say where they come from: `guess`, `datasheet`, `model` or `measured`.
- **Connections** are exact enough for two people to work apart: hole pattern and screw, voltage and
  current, connector, port and protocol, message names and rates.

```markdown
## Motors ×4
component · hardware · buy · part of: Propulsion
- values: mass 17 g each (datasheet) · thrust 6.7 N each (datasheet)
- covers: R-13, R-14
```

Then three tables:

- **Mass** and **Power:** each block, its count, value, where it comes from, and the total against the limit.
- **Connections:** from, to, kind (mechanical, power, data), details.

**Choices I made:** a short list of what the user didn't ask for, each with its reason and the main
alternative. If explaining a choice reveals a risk, write a requirement for it.

**The picture** is an SVG drawing, saved beside `architecture.md` under the same name: one row per subsystem with its name on the left; a box per component
with only its name and buy or make; colour by kind of work, with a legend. Draw lines only between
neighbouring boxes or rows, in the gaps, never across a box. All other connections stay in the table.
It must read well at 900 px wide. Leave spare
room in every box: letters can come out wider than you expect.

Before the yes: every requirement is covered by a block, every block has buy or make, the totals fit,
and you have named every risk that could still change a limit. If a risk is big, find that part first.
