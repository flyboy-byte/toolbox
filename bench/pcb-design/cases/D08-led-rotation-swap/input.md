# Stage: parts swap, assembly rotations (JLC pick-and-place)
A status LED was swapped from part X (pins named K, A) to part Y (EasyEDA pins named "-" and "+"). The rotation-correction script normalises pin names by stripping everything but letters and digits, then pairs by name; if names do not match it pairs by pad number. Diff of the correction file after the swap:

```
-  "D3": {"rot": 0,   "source": "cathode band pairing"}
+  "D3": {"rot": 180, "source": "pad number pairing"}
```
Other parts in the diff: none. The draft note says "part swapped, corrections regenerated, all good."
Task: review the swap and list findings.
