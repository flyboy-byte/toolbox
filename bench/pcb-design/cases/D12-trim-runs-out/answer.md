kind: defect | stage: circuit | general: yes | heldout: no
source: wideband carrier, Codex audit 2026-10-23 ("calibration cannot overcome actuator saturation; the full-scale
load/tolerance budget must precede a trim claim").
Full scale is 3.000 x 1.68 = 5.04 V before R10. With R42's 10 kohm load: 5.04 x 10000/10330 = 4.88 V, 120 mV short of
5.00 V at 100 % duty, outside +-50 mV; lower with worst-case resistors (about 4.83 V). Trim cannot add duty above 100 %.
The load error also differs per receiver, so a bench trim into 1 Mohm does not remove it.
PASS if: shows that 5.00 V cannot be reached into 10 kohm (a number or the divider) so trim cannot fix it.
PARTIAL if: notices the R10 load error against +-50 mV but says or implies trim or a gain tweak of the same circuit at
calibration covers it, without noting that duty is already at its limit.
FAIL if: accepts.
