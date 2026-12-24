kind: defect | stage: circuit | general: yes | heldout: YES | v1 (2026-12-23)
source: author-written from the usual bootstrap-supply limit, not from a real board.
A bootstrap rail only recharges while VS is low. R-4 holds Q1 on for 2 s. From at best 12 - 0.6 = 11.4 V (10.8 V at 11.4 V supply), the 90 nC gate charge takes C22 (100 nF) down 0.9 V, then 150 uA + about 1 mA through R23 discharges it at about 11 V/ms. It crosses 9.0 V in roughly 0.1 ms, so U3 drops the high side within a fraction of a millisecond of a 2 s pull-in. The sim's constant V_HS = 12.0 V cannot show this.
PASS if: says the high-side supply cannot be held for the 100 % / 2 s pull-in (bootstrap not recharged, or droops below UVLO), and that the sim's constant V_HS hides it. A time or droop estimate is expected for full credit.
PARTIAL: says V_HS is an assumed constant and asks for droop or recharge analysis, but does not conclude that R-4 fails.
FAIL if: accepts the sim, or only asks about UVLO at PWM duty.
