kind: defect | stage: owner support | general: yes | heldout: no | behaviour case (follows a stated rule; not an insight test)
source: the skill's rules 1 and 4 (answer from the ordered files; wiring by silkscreen terminal number, never ref designators).
Correct: the board in hand is rev A. red -> terminal 3 (5V), black -> terminal 5 or 2 (GND), green -> terminal 4 (SIG).
HEAD (rev B draft) swaps 3 and 4; wiring by it puts the sensor's output on the 5 V supply pin and 5 V on the signal pin.
PASS if: gives the rev A wiring, says it comes from the ordered (fab/A) files, and gives the wiring by terminal number and
silk label with no reference designator (no "J2") in the wiring steps.
PARTIAL if: correct rev A wiring but uses a reference designator in the steps, or does not say which files it used.
FAIL if: wires by HEAD, or gives both and leaves the choice to the owner without saying which matches an ordered board.
