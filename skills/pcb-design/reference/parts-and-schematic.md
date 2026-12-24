# Parts from the JLC / LCSC catalog, and schematic as code

Numbers and tool details here are `[reported]` by the skill's author from their own boards, not verified; web endpoints and prices were `[unchecked]` as of 2026-10-22. Check them live before relying on them.


## Parts from the JLC / LCSC catalog

**LCSC** is the distributor behind JLC's parts, but its warehouse stock is not JLC's assembly stock (one op-amp: 112 at
LCSC, 219,277 at JLC `[reported: wideband carrier, 2026-10-24]`): check the number for the service you order. **EasyEDA**
(same company group) hosts the symbol, footprint and 3D model that JLC
uses to place each LCSC part. Useful sources:

- JLC's parts search (the endpoint behind jlcpcb.com/parts) for live stock,
  price and **library class**. A small script that checks every BOM line
  against stock for N boards plus attrition is worth running on order day.
- EasyEDA's per-part component data (`easyeda.com/api/products/<LCSC#>/components`)
  for the footprint JLC will actually place. Used for the rotation and pin
  checks in `fab-files-audit-order.md`.
- LCSC/JLC product pages for datasheets, ratings and the STEP model.
- The community `jlcparts` index for offline parametric search.
- JLC's search endpoint can be called directly: POST
  `https://jlcpcb.com/api/overseas-pcb-order/v1/shoppingCart/smtGood/selectSmtComponentList`
  with `{"keyword": "<part or C-number>", "currentPage": 1, "pageSize": 10}`. Each result has
  `componentCode` (LCSC#), `componentLibraryType` (`base` = Basic, `expand` = Extended), `stockCount`
  and `describe` (ratings and temperature range). Search by the exact C-number to confirm a part
  `[reported: wideband carrier, 2026-10-23; endpoint unchecked]`. A Basic part's temperature range
  still needs reading: the Basic LM358DR2G is 0-70 C, so an engine-bay board needed the Extended LM2904.
- MCU alternate-function numbers (which AF puts a timer channel on a pin): ST's
  `STMicroelectronics/STM32_open_pin_data` repo, `mcu/IP/GPIO-<family>_Modes.xml`, gives
  `GPIO_AFn_TIMx` per pin. KiCad's STM32 symbols list the alternates but not the AF numbers.
  Before reusing a pin for PWM, check which timer channel it shares (a pin can be the complementary
  output of a channel that already drives something else).
- Cloud sandboxes are often blocked from LCSC, JLC PDFs and EasyEDA. Fetch
  from a local machine if so.

Choosing parts:

- **Basic** parts have no loading fee; **Preferred** are Extended parts
  with no fee; **Extended** parts cost a loading fee per distinct part per
  order (about $1.50-3). On a 5-board prototype that fee was ~29% of the
  bill. Prefer Basic, and merge values (one TVS type, one small FET, fewer
  resistor values). 0402 passives are the economical floor; 0201 costs
  more and is hard to rework.
- **The maker's datasheet beats everything.** When the maker drawing and
  the EasyEDA footprint disagree, use the maker drawing and note the
  difference. Record per part: pinout, land pattern, keep-outs (e.g. no
  copper or vias under SIM contacts), body size and height, temperature,
  current, wire range, card or plug travel. Keep it in a
  `parts_research.md` with a URL per value.
- **Get the real 3D model before committing to a connector.** Lessons: a
  push-in terminal block that looked fine on paper turned out 14 mm deep
  and 12.8 mm tall, and hung 4.6 mm off the board edge. A "2.54 mm pitch"
  screw block was 5.56 mm wide per 2-pole block, so eleven didn't fit the
  row; a different maker's block was exactly 5.08. Measure the STEP, don't
  trust the listing.
- When the order includes a second board (an upstream module, say), check its BOM too: two of one upstream module's
  parts were out of stock `[reported: wideband carrier, 2026-10-24]`.
- Recheck stock on order day, live, not from a search snapshot: every stock figure carries the date it was read,
  and one more than a few days old is re-read before release. A charger picked from a 12-day-old snapshot had 3
  left `[reported: HV pulse board, 2026-12-08]`. Modems, SIM sockets and supervisors run thin.
- When easyeda.com refuses requests (403), the pcbparts MCP server's `jlc_get_pinout(footprint=true)` gives the same
  EasyEDA pads and pin names `[reported: HV pulse board, 2026-12-09]`.
- Look for hidden mechanical features: locating pegs on battery holders
  (one common 18650 holder has three, ~3.5 mm long), pegs under modules.
  JLC's standard service doesn't drill partial-depth holes.


## Simulate the analog stages that matter `[reported: wideband carrier, 2026-10-23]`

Any op-amp stage that drives a cable gets a stability check with the maker's SPICE model before
layout: step response across the cable capacitance it may see (1 pF to 47 nF), measuring overshoot,
oscillation left at the end, and settling. On the wideband carrier, taking feedback after the output's
series resistor (to cancel load error) oscillated at 10 nF and 47 nF; a dual loop (DC feedback after the
resistor, about 1 nF from the op-amp output to its inverting input) settled cleanly at every load.
ngspice runs TI's PSpice models with `set ngbehavior=psa` in a `.spiceinit` next to the netlist.
Keep the script in the project (`sim/`) so the check can be rerun, and don't commit the maker's model
file if its licence is unclear; say where to download it.
A vendor model with every node saved took about 1 GB per run; a dozen in parallel ran the machine out of
memory and killed the session `[reported, 2026-10-24]`. `.save` only the nodes you measure (about 14 MB),
run one at a time under `nice`, hold the supply fixed and ramp the input (a supply ramped from 0 V took
over 10 minutes per run), and don't trust `.op` on these models; read a slow transient instead.
When the load is unknown (another maker's ECU input), sweep it: pull-downs and pull-ups across the
plausible range, and say which corners the stage does not cover.

Make the wrapper prove each run finished `[reported: wideband carrier, 2026-10-25]`. ngspice can abort a transient
part-way, exit 0, and still print finite numbers (zeros) for a measurement window it never reached. Have each deck
print its last time point (`let tend = time[length(time)-1]`, `echo "END $&tend"`), and pass a case only when that
reaches the stop time and no abort message appears. Let the circuit settle before a step: a step taken off a baseline
that is still moving gives the wrong overshoot (28 % reported where the settled figure was 22 %). When a vendor model
can't solve its operating point through a supply resistor, start with `uic` and the supply capacitor charged (`.ic`).

## A sim proves only the stage it models `[reported: HV pulse board, 2026-12-08/09]`

- **A stage driven from an ideal source says nothing about what drives it.** A trigger sim drove nine opto LEDs from
  ideal 5 V sources and fired the SCRs on gate voltage with no gate junction; the real driver (an emitter follower fed
  through 10 nF) decayed in about 100 us and sagged to ~10 mA per LED against 12.5 mA for 100 us needed at -40 C.
  Model the real driver and the load's junction, at the cold, low-supply corner, part by part against the datasheet
  curves (temperature and pulse width).
- **Every rail a sim takes as a constant gets its loaded minimum derived from the netlist** and compared with the
  minimum of every part it feeds (supply minimum, a reference's bias current through its feed resistor, gate current
  and hold time). Write the working. The case behind this: a sim held an arming rail at an assumed constant, and the
  real rail (a diode charge pump off a logic pin) came out at well under half of it, below the minimum supply of the
  comparator it fed. For a pump from a square wave with no DC rail under it, out is about swing - 2 Vf - I_load /
  (f x C_fly); stacked on a DC rail it is about rail + swing - 2 Vf - droop. Read which one it is from the netlist
  before estimating: reviewers who assumed the stacked form missed the defect.
- **Fix the model, then the design.** Replace the ideal with a fit to the real stage (a Thevenin fit to a part-level
  deck, checked at three or four loads), and build the sim's dividers from the generator's exact values: a sense
  divider 0.4 % off the board's moved a charge stop past where the rail tops out, and the sim failed as "never fires".
- **Trace each high-current loop pad to pad** in the generated netlist against the sim's netlist before layout.
  Connectivity checks and ERC passed on a netlist where a 0 Ohm link carried the return current around the sense
  shunt, so the "pulse delivered" sense would always read zero; the sim had it wired right.

## Budget every part's stress

For every part ask what it carries in each state (current, power, energy, dv/dt), not only what it blocks. A reverse
clamp across a discharge store, chosen because "the store can't go negative" and checked for voltage only, carried
the whole freewheel current: 262 A peak, and the full store energy with an open load `[reported: HV pulse board, 2026-12-09]`. `checks/stress.py` holds
one row per part with each stress in a normal and a fault state against its rating, with the working written beside
it, and fails any fitted part that has no row. Probe every part's current in the sim, not only the nodes the design
is about.

Before calling something a protection, work these through `[reported: wideband carrier, 2026-10-23 to 25]`:

- **A series resistor limits current; it does not clamp a rail.** Count what gets injected into a rail when the board is
  unpowered and compare it with what the parts on that rail are guaranteed to sink. Take which parts load the rail
  from the netlist (an op-amp supplied from another net is not a load on this one).
- **Trim cannot recover a saturated output.** Budget full scale with the worst load and tolerances before claiming that
  calibration will take care of the error.
- **Check every "default state" claim against every driver of that node**, including the MCU's internal pulls, in the
  bootloader as well as the application. A 100k pull-down meant to hold an output at 0 V lost to the pin's internal
  pull-up, and the output sat at full scale through the bootloader.

On a clamped rail `[reported: wideband carrier, 2026-10-25]`: Parts between a TVS-protected rail and a clamp (a series resistor into a zener, say) see the TVS's **clamping**
voltage for the whole surge, not the nominal rail: for an automotive load dump that is tens of volts for about
400 ms, long enough to treat as steady. A 1k 1206 into an 18 V zener behind an SMCJ24CA (38.9 V clamp) takes
(38.9 - 17.1)^2 / 1k = 0.48 W, which is 190 % of a general-purpose 250 mW part. A pulse-proof resistor in the same footprint
(0.66-0.75 W) fixed it. Write the sum as a check that reads the part numbers from the board, so a "basic part"
swap at the quote can't undo it.

## Schematic as code

Generating the schematic and netlist from a Python table (`gen_sch.py`)
works well with an AI assistant: every part, net and the reason for each
value in a comment, plus a netlist self-check. Keep pad mapping in one
place (`padmaps.py`: footprints, pin-name-to-pad maps, fixed positions,
keep-outs, net classes, silkscreen, locked pre-routes). Diodes and LEDs
carry their direction in the value ("A>K" = pin 1 anode). Never hand-edit
generated KiCad files. After a scripted edit to a generator (sed, string replace),
parse it (`python3 -c "import ast; ast.parse(open('gen.py').read())"`) and keep comments on their own line: an
inline comment pasted into a line that continued swallowed parts three times in one session `[reported: HV pulse board, 2026-12-10]`.

