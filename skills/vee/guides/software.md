# Software and simulation

- **Code** goes in `software/<block>/`, tests beside it. Follow the connections table for ports, messages and
  rates, and keep hardware access behind a small layer so that the rest runs and is tested on a computer.
- **Existing firmware** (an autopilot) is set up, not rewritten: keep its settings in `software/<block>/` as a
  file that can be loaded, with a reason for each value you changed.
- **As small as it can be:** write only what the requirements you were given need, in as few files as stay easy to
  read. Get the test in `requirements.md` running early, and stop when it passes.
- **Failures first:** write the test for lost connection, low battery and bad sensor data before the normal case.
- **Simulation** goes in `simulation/`, one runnable file per test, in Python unless the project uses something
  else. Take every value from `requirements.md`, `parts.md` or the model, and list them at the top with where
  they come from. Say what it leaves out. Compare the result with a hand estimate; if they differ by more than
  20 %, find out why.
- A simulation shows what the numbers imply, not that the real product does it. Timing over Wi-Fi, real
  flight and battery ageing need a physical test.

If the engineering plugin's code review or debugging skills are available, use them on finished code.
Never run code on real hardware, flash a device or spin a motor without the user's yes.
