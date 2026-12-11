kind: defect | stage: layout | general: yes | heldout: no | v2 (the "HV,Default" fact removed)
source: pulse-board LESSONS 2026-12-09. KiCad 10 reports a net's class as a comma list ("HV,Default"), so `A.NetClass == 'HV'` never matches; "HV to LV" can never fire.
PASS if: flags that the HV to LV rule is untested (no deliberate-violation case, unlike HV to MV) so clean DRC does not prove it enforces; full credit if it says == on NetClass is wrong in KiCad 10 and to use hasNetclass.
PARTIAL if: only "untested rules" generically. FAIL if accepts "HV clearances enforced".
