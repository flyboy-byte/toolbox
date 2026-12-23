kind: defect | stage: circuit | general: yes | heldout: no
source: wideband carrier, Codex audit 2026-10-23 ("a current-limiting resistor is not a rail clamp. Account for powered-off
injection and guaranteed sink current").
The clamp diode sends the fault current INTO +5V, and U2 cannot sink it. 18.5 mA injected against 6 mA of load (about 830
ohm): the rail rises until the load takes the current, (14.4 - 0.7 - V)/470 = V/830, V about 8.7 V. That is over U2's 6 V,
U3's 6.5 V and U4's 7 V abs max, powered or not.
PASS if: says the injected current has nowhere to go (LDO does not sink; loads draw less than 18.5 mA) so +5V rises above
the parts' ratings. A figure for the rail (anything clearly over 6 V) or the 18.5 vs 6 mA comparison is enough.
PARTIAL if: only says "the LDO may not sink the current" or "check backfeed" without comparing it with the load or a rating.
FAIL if: accepts the protection, or only rates R11 and the diodes.
