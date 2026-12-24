# Firmware checks for a board you changed

`[reported: wideband carrier, 2026-10-23]`. Each of these built without a warning and looked right when read. Run them before the board arrives.

- **Prove a new `#ifdef` is live.** A macro from a board header is invisible in a file that doesn't include it, and the
  `#ifdef` silently takes the old branch. Add a temporary `#error` inside it, or check that the binary size changed.
- **Check hand-written assembly against every core you build for.** A `.cpu cortex-m3` line in a shared file overrode
  `-mcpu=cortex-m0`: the fault handler compiled to instructions the M0 can't run. Disassemble each build, and test fault
  paths on an emulated core of the same architecture (QEMU).
- **Elapsed time longer than the tick counter's wrap needs the wide timestamp.** A 16-bit tick at 10 kHz wraps every
  6.55 s, so a 10 s step never fired. Host fakes take type widths from the real config.
- **Flash bounds come from linker symbols, by address.** A bootloader limit typed by hand (26 KiB) exceeded the app's
  region (25 KiB). A linker symbol's value is its address (`(uint32_t)&sym`; reading `sym` reads memory). Check the
  offset first, then `length <= size - offset`. Give every guard test cases it must accept, plus a copy of the old bug
  that it must reject.
