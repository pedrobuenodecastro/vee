# Electronics

For bought modules connected by wires. Custom circuit boards aren't covered yet: say so if one is needed.

`electrical/wiring.md` has:

- **Connections, pin by pin:** from (part, pin), to (part, pin), signal, voltage, highest current, wire size,
  connector. Pin names come from the datasheet, with its source.
- **Power:** each supply, what it feeds, typical and highest current, and what is left over.
- **Checks,** each with its numbers: voltage levels match on both ends; no supply or wire is over its rating,
  with at least 20 % to spare; every ground is shared; no port or address is used twice; connectors mate;
  battery and motor wires can carry the highest current; there is a fuse or a stated reason for none.

**The picture** is an SVG drawing, saved beside it under the same name. It shows the parts as boxes and the wires between them, coloured by voltage, with a legend. Leave spare
room in every box: letters can come out wider than you expect.

A value the datasheet doesn't give is "not shown", and its check can't pass. Mains voltage or a home-built
lithium pack: say that a qualified person must check it.
