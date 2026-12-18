# Scheduled X4 merge batches

Requested 2026-09-05: start one bounded batch every five hours, targeting
roughly half the account's five-hour Codex allowance. This is a best-effort
usage target, not a guaranteed quota reservation or 2.5 hours of runtime.
Scheduled work uses the five-hour cadence; explicit manual continuation is allowed.

## User direction — feature ports first (2026-09-09 UTC)

This section supersedes the earlier verification-first queue and per-app
verification cadence. Port the approved Biscuit features in larger coherent
batches; run the comprehensive tests together after the implementation waves.
Do not spend another scheduled run reconciling old evidence before porting.
The historical queue/log below is retained only as history.

- Each eligible run ports several related features where feasible, with one
  compile sanity check for the batch. Defer host suites, simulator interaction
  scripts, soaks, performance measurements and exhaustive reviews to the final
  validation phase. Do not claim any deferred test passed.
- Commit and push each porting batch to the existing origin branch; keep all
  new ports marked wip/unverified until final validation. Record only a compact
  list of implemented features, limitations and next targets.
- Physical partition/recovery and SecureStore hardware gates apply to release
  validation, not a blanket halt on source implementation. Keep shipping
  partitions unchanged; do not flash or activate a proposed table. Respect C3
  memory limits, HAL boundaries, translations and real security semantics while
  porting. Do not copy a second full framebuffer or fake missing capabilities.
- Preserve the approved PORT_LEDGER scope; skip genuinely unresolved product
  choices and unsupported hardware without stalling other features. No new
  offensive/capture scope is authorized by this change of testing order.
- Preserve the five-hour cadence. Never buy credits or redeem resets, and do
  not overlap active manual work.

## User direction — full available usage (2026-09-23 local)

Use all available included account usage to accelerate the approved ports.
This supersedes all earlier percentage budgets, starting/weekly deferral
thresholds, reset-stop rules, unavailable-usage subtask limits and the
one-batch-per-wakeup restriction, including historical instructions below.

- Continue through larger coherent batches in the earliest actionable wave
  while actual account capacity and actionable work remain. Do not restart P1.
- Check usage at start and major boundaries for visibility, not reservation.
  A window reset or missing usage report is not a reason to stop.
- Checkpoint frequently so actual rate limits or interruptions do not lose
  work; resume at the next wakeup. Compile once per related porting batch,
  commit and push completed batches, then continue when capacity permits.
- Keep comprehensive testing in V1 and mark ports wip/unverified. Existing
  C3, flash-size, scope, security, hardware/recovery and no-purchase/no-reset
  constraints remain in force. Keep progress notes short.

## User direction — Chess depth and scope review (2026-10-06 local)

- Skip Medical Card entirely.
- New implementation priority C1: deepen Chess before further broad V1 work.
  Add castling with moved/captured-rook rights and attacked-transit checks,
  en passant with king-safety simulation, player promotion choice, and standard
  draw handling. Replace random-only bot with a bounded material/position search;
  preserve responsive cancellation, small C3 stack and no move-loop heap churn.
  Work in coherent verified increments; do not claim these are implemented yet.
- Measure actual firmware size before committing to the expanded build. Existing
  image has only 6,624 bytes OTA headroom; no partition changes. If it cannot fit,
  report measured overflow and propose an optional build profile rather than
  silently removing existing apps.
- Offense/Capture is reopened for feature-by-feature assessment only. Category
  names do not authorize all reference behavior; keep undecided ports out of the
  build. Passive PCAP tools, owned-device diagnostics and clearly labelled lab
  demos can be assessed separately from credential harvesting/impersonation.

## Active implementation queue

| Wave | Status | Work |
|---|---|---|
| P1 | implementation complete; validation deferred | Snake, Minesweeper, Tetris, Sudoku and Maze integrated (wip). Other approved games remain in P7. |
| P2 | implementation complete; validation deferred | Etch-A-Sketch, file-browser registration, Barcode and Key Bitting Charts integrated. |
| P3 | actionable implementation complete; validation deferred | Event Logger, Flashcards, Habit Tracker and bounded Transit Alert integrated (wip). Breadcrumb Trail/Vehicle Finder need product/location choices. |
| P4 | actionable implementation complete; validation deferred | Password Manager, Authenticator/TOTP QR and Stego Notes integrated (wip). Medical Card skipped by user direction. Hardware crypto/recovery gates remain unverified. |
| P5 | source implementation complete; validation deferred | Eight migration sites and Settings/KOReader-auth/OPDS/Calibre parents integrated (wip). Every picker caller passes a station token; legacy fallback removed. OTA/recovery and radio lifecycle hardware gates remain open. |
| P6 | actionable source implementation complete; validation deferred | Tools WiFi Networks entry integrated (wip), reusing the existing picker with its own bounded-lifetime radio hold. WiFi Scanner snapshot/detail and channel-count view integrated (wip); CSV export integrated; passive signal history integrated; DNS Lookup and bounded mDNS Browser with all-services/IPv6/CSV integrated (wip); Ping (TCP) and Host Scanner integrated (wip); HTTP Client integrated (wip); Packet Monitor/Probe Sniffer/Deauth Detector bounded views/exports integrated (wip); AP History/Wardriving/Network Change and Signal Locator/WiFi Heat Map/Perimeter Watch integrated (wip); Crowd Density history/chart and Device Fingerprint metadata integrated (wip). Vendor Lookup needs a dataset/flash decision; Full Sweep needs passive composite scope and BLE availability. Runtime validation deferred. |
| P7 | actionable implementation complete; validation pending | Matrix Rain, Voronoi, simplified Chess, Screen Decoy and Task Manager diagnostics integrated (wip); Network Monitor passive views, aggregation/rate history and event CSV integrated (wip). Casino six core modes, five slot variants/powerups and explicit saved credits/collection integrated (wip); gameplay/device validation deferred. Real/decoy vault route, authorized setup, bounded vault-file deletion and small-file encryption integrated (wip). Mesh Chat direct transport, peer discovery and opt-in relay integrated (wip). Bulletin Board and small-file Dead Drop bounded AP/server integrated (wip). Authenticated WiFi QR Share integrated (wip). Remaining entries have documented BLE/hardware/product gates. |
| C1 | source implementation complete; device unverified | Castling, en passant, promotions, current/intended human draw claims, bot current-position claims and capped two-ply search implemented. Device latency/stack validation joins V1. Medical Card skipped. |
| V1 | active consolidated validation | One consolidated host/simulator/soak/static-analysis/flash-budget and integration pass; fix failures together. |
| V2 | deferred until V1 | Produce test firmware and a concise hardware checklist; complete available device checks and record outstanding product/recovery gates. |

Original approved source ports are integrated. C1 planned source increments are integrated; resume V1 including Chess regression/soak and resource checks; skip Medical Card and unresolved product/dataset/composite/BLE gates.
Porting is separate from the deferred V1 verification phase.

## Historical execution rules (superseded where conflicting above)


- Read AGENTS.md, PORT_LEDGER.md and SESSION_REPORT_2026-09-05.md, then inspect
  git status. Preserve the inherited uncommitted work. Do not redo verified
  work unless changes or failed checks justify it.
- At each wakeup, handle only the earliest incomplete actionable batch below.
  If it cannot finish within the usage budget, checkpoint and resume it at
  the next wakeup. Never overlap another run or an active manual edit session.
- Read account usage at start and at major boundaries. Target no more than
  40 percentage points of the five-hour window for implementation, leaving
  about 10 more for verification and checkpointing. Stop by an observed
  50-point increase or 85% total window usage, whichever comes first. If
  start usage is above 40%, defer this wakeup. If weekly usage is at least
  90%, defer. Shared account activity and delayed usage reporting mean this
  is approximate; do not promise an exact cap. If a window resets mid-run,
  checkpoint instead of treating the reset as a fresh budget for that run.
- If usage is unavailable, do one small subtask only and checkpoint within
  20 minutes of active work. Avoid repeated unchanged polling.
- User update, 2026-09-06: commit and push every completed batch to
  `origin/feat/x4-merge-v2-foundations-and-launcher` (Qiizzard/X4-custom)
  after verification and scoped review. Never force-push or bypass hooks.
  Do not include .agents, firmware-builds, generated files, local overrides,
  or unrelated changes. Flashing, live partition changes, purchases and
  usage-credit redemption remain prohibited. Report failed pushes and
  retain the local commit for retry.
- Keep hardware and product gates open. Do not fabricate a soak PASS,
  measured peak, static-analysis result, or done status. Static analysis is
  deferred to CI on this Mac.
- Record results below and in the ledger/port notes as appropriate. Notify
  only on completed work, meaningful failure, or newly required user action;
  remain quiet on unchanged/deferred wakeups.

## Queue

| Batch | Status | Bounded scope and exit criteria |
|---|---|---|
| 1 | complete | Finish the corrected lifecycle soak: build current simulator once, run scripts/run_simulator_soak_test.py for five apps with 50 cycles and 600000-ms holds in isolated filesystems. Verify explicit PASS markers and cleanup; record actual coverage. The last runs were manually stopped, never passed. Fix only a blocking harness defect; checkpoint if a larger defect appears. |
| 2 | complete | QR verification: retain passing entry/output/edit-cancel/exit smoke; add initial-cancel coverage and review the keyboard/QR transient budget. Measure what the simulator/compiler can establish, distinguish C3 estimates, and leave phone-scan/physical checks open. |
| 3 | complete | Cipher verification: script key/input/result/cancel paths through the existing simulator input harness, retain host transform tests, review keyboard lifetime/budget. Fix only findings in this app and leave genuinely unverified hardware behavior open. |
| 4 | complete | Review the remaining Clock/OTP/Game of Life evidence and resource lifetimes. Complete small host/simulator checks that require no device manipulation; record RTC, entropy and physical control checks precisely. Do not fake populated RTC or real OTP randomness to close a gate. |
| 5 | complete | Review the inherited compound-CSS fix, version-16 invalidation, fixture and cold/cache assertions. Add a focused missing regression only if needed, validate relevant builds and update cache/hardware instructions. No engine rewrite or runtime-font expansion. |
| 6 | complete | Close off-device flash-budget bookkeeping: reconcile actual full-image gate with stale documentation; add tested per-app flash attribution/planning support only if it is useful and clearly distinguishes estimates from linked image size. Keep shipping partitions unchanged. |
| 7 | complete | Review and locally commit verified work in coherent units (apps, CSS, navigation/SSID fixes, harness/docs as dependencies allow). Check formatting and relevant existing test/build evidence; rerun only checks invalidated by changes. Unverified implementations remain wip. Push the completed scoped commits. |
| 8 | pending | Reconcile ledger, CHANGELOG, port notes and session report; record commit IDs, outstanding working-tree items, hardware checklist and decision list. Identify whether any further work is actually unblocked. If only hardware/product gates remain, pause this automation and notify once. |

These batches have different real costs. A difficult batch may span several
wakeups; a small batch may use substantially less than half an allowance.
Do not spend extra quota merely to hit the target.

## Conditional continuation after gates clear

Do not schedule speculative app ports over the current flash/recovery gate.
After the user supplies the required hardware results/product choices,
append bounded batches using PORT_LEDGER's order: one security app per batch
(Authenticator, TOTP QR, Password Manager, Medical Card, Stego Notes), one
radio migration site per batch in RADIO_MIGRATION order, then one remaining
app per batch in ledger order. Each may require multiple wakeups and stays
wip until its entire checklist clears. All 60 todo rows remain real work;
this schedule does not declare them completed or permanently blocked.

## Run log

- 2026-09-05: Queue created after user stopped the interactive run. No batch
  completed by scheduling. Five-hour usage was 96%, weekly usage 15%.

- 2026-09-06 batch 1 checkpoint: simulator build PASS (4.07s). Started all
  five corrected 50-cycle/600000-ms soaks. All completed 50 cycles with zero
  measured Home-baseline delta; last observation had reached roughly 481s
  of idle hold. No final PASS verified yet. Logs and binary/source hashes:
  `/tmp/x4-soak-20260906-batch1/`; build log:
  `/tmp/x4-batch1-build-20260906.log`. Runner session 27791 was left running
  to finish its bounded 850-second timeout without further model work.
  **Next wakeup: inspect these logs for final explicit PASS markers and
  cleanup before rebuilding or restarting; complete batch 1 if proven.**
  Account usage rose from 20% to 48% to 100% (weekly 35% to 48%) despite
  mostly waiting. Attribution is unavailable; the approximate half-window
  budget could not be maintained. Stopped immediately on observing 100%.
  No code edits, commits, pushes or hardware actions in this batch.

- 2026-09-06 21:53 UTC: Batch 1 completed by verifying all five final PASS
  markers, holds >=600000 ms, zero post-cycle Home delta, idle growth
  160–352 bytes, and final cleanup within tolerance. Evidence retained in
  `verification/BATCH_1_SOAK_2026-09-06.md`. Next wakeup starts batch 2.
  No firmware edits, pushes, flashing or new app-done claims.

- 2026-09-06: User authorized pushing every completed batch. Batch 1
  publishes this queue and its verified evidence; the inherited uncommitted
  firmware implementation remains local pending scoped integration/review.

- 2026-09-08 UTC: Batch 2 complete: simulator build and full smoke PASS,
  including initial QR cancellation. Source-level QR heap/stack accounting
  reviewed; keyboard peak and C3 runtime measurements remain open. Evidence
  and QR-only smoke patch are in verification/BATCH_2_QR_2026-09-08.md and
  verification/BATCH_2_QR_SMOKE.patch. Firmware integration remains batch 7;
  QR stays wip. Next wakeup starts batch 3.

- 2026-09-08 09:00 UTC wakeup: Batch 3 complete. Final simulator build and
  eight-entry Cipher button script PASS; 14 Cipher host tests PASS. Resource
  lifetimes reviewed; peak keyboard heap remains unmeasured. Evidence and
  saved smoke patch: verification/BATCH_3_CIPHER_2026-09-08.md and
  verification/BATCH_3_CIPHER_SMOKE.patch. Runner timeout raised to 90s.
  Cipher remains wip; firmware integration remains batch 7. Next: batch 4.

- 2026-09-08 14:05 UTC wakeup: Batch 4 complete. Simulator build and full
  smoke PASS, including actual Game of Life block/wrapped-blinker/restart
  assertions and Clock/OTP/Game of Life button paths. Resource lifetimes
  reviewed. RTC, entropy, physical display and C3 runtime-memory gates stay
  open; all three apps remain wip. Evidence/test patch published under
  verification/BATCH_4_BASIC_APPS*. Firmware integration remains batch 7.
  Next wakeup: batch 5.

- 2026-09-08 19:05 UTC wakeup: Batch 5 complete. A new regression exposed
  bare compounds overriding tag-qualified compounds across class pairs;
  two-pass resolution fixes it. Cold/cache assertions and version-16
  rejection PASS; cache version is now 17. Simulator smoke and C3 default
  builds PASS (6,316,256-byte image; 237,344 bytes OTA headroom). Scoped CSS
  implementation/tests/fixture source are committed directly in this batch;
  app integration remains batch 7. Physical rendering checks remain open.
  See verification/BATCH_5_CSS_2026-09-08.md. Next wakeup: batch 6.

- 2026-09-09 00:06 UTC wakeup: Batch 6 complete. Rechecked 6,316,256-byte
  image / 6,553,600-byte smallest app slot (237,344 free; 24,800 below reserve).
  Corrected stale missing-gate prose and misleading app-count extrapolation;
  documented controlled image-delta planning without invented per-app budgets.
  Existing flash gate passes five new boundary subcases. No firmware or
  partition changes. See verification/BATCH_6_FLASH_2026-09-09.md.
  Next wakeup: batch 7, scoped integration of the remaining verified work.

- 2026-09-09 05:07 UTC wakeup: Batch 7 complete. Integrated app ports
  (99ca9764), harness/tests (3c70ae7a), and Home/SSID/comment fixes (8994be8e).
  Review caught and fixed Caesar signed overflow and partial malformed-decode
  output, with failing-then-passing regressions. 246 host tests, 16 UBSan
  Cipher tests, full simulator smoke, C3 build and budget checks PASS.
  Image 6,316,352 bytes; 237,248 OTA bytes free. All apps remain wip for
  documented gates. See verification/BATCH_7_INTEGRATION_2026-09-09.md.
  Next wakeup: batch 8 documentation reconciliation and remaining-gate audit.

- 2026-09-09 manual delivery: user requested GitHub synchronization and a test
  binary. Remaining relevant documentation reconciled and pushed; X3/X4
  updated.bin delivered from batch 7, checksum/hash validation PASS. Shipping
  partitions unchanged. Batch 8 final remaining-actionable-work audit stays
  pending; this delivery does not certify hardware gates or complete scope.

- 2026-09-09 user changed priority: feature-porting waves now precede combined
  testing. Remaining old batch 8 documentation audit is superseded. Current
  window usage was 93%, so no new port started during this workflow update.

- 2026-09-09 10:08 UTC wakeup, P1 chunk: ported Snake, Minesweeper and
  Tetris into Games with bounded storage and translated labels; all remain
  wip/unverified. Final C3 default compile sanity PASS (27.493s) after fixing
  a translation-format rejection and completing layout adjustments. Log:
  `/tmp/x4-p1-games-build-final.log`. Image 6,328,768 bytes, stock OTA free
  space 224,832 bytes (reserve warning remains). No host/simulator/soak or
  hardware tests run. Usage observed 4% → 31%, weekly 55% → 59%; no reset.
  Next wakeup resumes P1 with Sudoku and Maze; comprehensive testing stays V1.

- 2026-09-09 15:09 UTC wakeup, P1 final chunk: ported Sudoku and Maze
  into Games; both wip/unverified. Sudoku generation/solver are bounded and
  nonrecursive; Maze shares generation/BFS/path storage. C3 default compile
  sanity PASS (81.510s) after renaming a type that collided with Storage macro.
  Log: `/tmp/x4-p1b-build-final.log`. Image 6,338,624 bytes; unchanged OTA slot
  has 214,976 bytes free (reserve warning). No host/simulator/soak/hardware
  tests run. Usage observed 9% → 29%, weekly 61% → 64%, no reset. P1 source
  implementation complete; V1 validation remains deferred. Next: P2 offline
  creative tools. Other approved games remain scheduled in P7.

- 2026-09-09 20:09 UTC wakeup, P2 chunk: integrated Etch-A-Sketch with a
  4800-byte drawing and checked BMP export, and registered the existing file
  browser in Tools. Drawing is wip; new browser launcher route unverified.
  C3 default compile sanity PASS (135.556s), `/tmp/x4-p2a-build.log`. Image
  6,342,288 bytes, stock OTA headroom 211,312 bytes (reserve warning remains).
  No host/simulator/soak/hardware tests run. Usage observed 11% → 29%, weekly
  67% → 70%; no reset. Next wakeup continues P2: Barcode and Key Copier charts.

- 2026-09-10 P2 final chunk: integrated Barcode (Code 128B, Code 39,
  EAN-13) and reference-only Key Bitting Charts; both wip/unverified. Barcode
  input/label buffers bounded, unsupported/over-wide payloads rejected, and
  mismatched Code 128 symbol widths corrected against the linked reference.
  C3 compile sanity PASS (202.452s), `/tmp/x4-p2b-build.log`. Image 6,351,808
  bytes, unchanged OTA headroom 201,792 bytes; reserve warning remains.
  No host/decoder/simulator/soak/hardware tests run. Usage observed 0% → 33%,
  weekly 78% → 83%, no reset. P2 source implementation complete. Next: P3
  Event Logger, Flashcards and Habit Tracker. Full validation remains V1.

- 2026-09-10 P3 checkpoint: Event Logger integrated, wip/unverified. Bounded
  50-note ring and 64 KiB log, explicit-submit writes, truthful uptime labels.
  C3 compile sanity PASS (150.938s), `/tmp/x4-p3a-build.log`; image 6,356,528
  bytes, unchanged OTA headroom 197,072 bytes (reserve warning remains). No
  host/simulator/soak/hardware tests run. Usage observed 40% → 70%, weekly
  84% → 89%; no reset. Stopping this chunk; next eligible run continues P3
  with Flashcards and Habit Tracker. Existing local unrelated files preserved.

- 2026-09-12 11:01 UTC wakeup, P3 checkpoint: Flashcards integrated (wip),
  bounded to 16 deck names and 32 cards with session grading. C3 compile
  sanity PASS (143.760s), `/tmp/x4-p3b-build.log`. Image 6,361,984 bytes;
  stock OTA headroom 191,616 bytes, reserve warning remains. No host/parser/
  simulator/soak/hardware tests run. Usage observed 17% → 35%, weekly 3% → 6%;
  no reset. Next eligible run: Habit Tracker. Existing unrelated files preserved.

- 2026-09-12 16:02 UTC wakeup, P3 checkpoint: Habit Tracker integrated
  (wip), explicit sessions, bounded habits, debounced alternating save slots.
  Final C3 compile PASS (128.802s), `/tmp/x4-p3c-build-final.log`; reran after
  a final translation key missed initial generation. Image 6,367,552 bytes;
  stock OTA free 186,048 bytes, reserve warning remains. No host/simulator/
  soak/hardware tests run. Usage 0% → 47%, weekly 6% → 14%, no reset.
  P3 actionable source work complete; unresolved location/network apps stay
  gated. Next: P4 SecureStore consumers. Full validation remains V1.

- 2026-09-12 21:03 UTC wakeup, P4 checkpoint: added bounded encrypted SD
  file adapter using SecureStore and HalStorage, no registered vault UI yet.
  Exclusive create preserves existing paths; failed valid-buffer loads wipe
  plaintext and scratch. Consumer records, secure keyboard lifetime, editing
  and lock/exit behavior remain next. C3 compile PASS (123.344s),
  `/tmp/x4-p4a-build.log`; adapter source compiled, unused adapter discarded
  at link (image unchanged: 6,367,552 bytes, headroom 186,048). No runtime
  crypto/file, host, simulator, soak or hardware tests run. Usage observed
  20% → 41%, weekly 18% → 21%, no reset. P4 remains in progress.

- 2026-09-13 02:04 UTC wakeup, P4 checkpoint: fixed eight-record password
  model/codec and fixed-buffer secret-entry child activity implemented. No
  Password Manager screen registered yet. Next: create/unlock/edit/save and
  lock/exit integration with encrypted file adapter. C3 compile PASS
  (165.926s), `/tmp/x4-p4b-build.log`; image 6,367,872 bytes, unchanged OTA
  headroom 185,728 bytes (reserve warning). New source files compiled;
  unused components are not evidence of a working vault. No host/runtime
  crypto/input/simulator/soak/hardware tests run. Usage 20% → 42%, weekly
  25% → 29%, no reset. P4 remains in progress.

- 2026-09-13 07:04 UTC wakeup, P4 checkpoint: Password Manager integrated
  in Tools (wip): create/repeat key, unlock, add/replace/delete, encrypted
  previous-file retention, timed reveal and idle/cancel/exit wiping. One C3
  compile sanity PASS (152.050s), `/tmp/x4-p4c-build.log`; image 6,378,976
  bytes, stock OTA free 174,624 bytes (reserve warning). No host, runtime
  crypto, simulator, soak or hardware tests run. Usage observed 1% → 18%,
  weekly 34% → 36%, no reset. Next eligible run: Authenticator/TOTP QR.
  Recovery UI and hardware crypto gates remain open; unrelated files preserved.

- 2026-09-13 P4 checkpoint: Authenticator and TOTP QR integrated (wip),
  shared encrypted eight-account vault, strict Base32, fixed SHA-1/6/30 codes,
  code-only QR, per-boot synced-time gate and RTC-less Settings sync path.
  One C3 compile sanity PASS (209.579s), `/tmp/x4-p4d-build.log`; image
  6,382,192 bytes, stock OTA free 171,408 bytes (reserve warning). No host,
  runtime crypto, simulator, soak or hardware tests run. Usage observed
  0% → 28%, weekly 38% → 42%, no reset. Next eligible run: Stego Notes;
  Medical Card still needs access policy. Existing unrelated files preserved.

- 2026-09-13 18:28 UTC wakeup, P4 checkpoint: encrypted BMP trailer hide/reveal
  helper implemented, bounded notes/carriers, exclusive new output, original
  preserved. Stego Notes UI is still next; no new app exposed. Final C3 compile
  PASS (34.504s), `/tmp/x4-p4e-build-final.log`; recompiled after correcting
  file-size checks to the 64-bit HAL API. Unused helper is discarded at link;
  image remains 6,382,192 bytes, OTA free 171,408 bytes. No host/runtime crypto/
  simulator/soak/hardware tests run. Usage observed 39% → 54%, weekly 44% → 46%,
  no reset. Unrelated files preserved; hardware/product gates remain open.

- 2026-09-13 23:29 UTC wakeup, P4 checkpoint: Stego Notes registered in Tools
  (wip), bounded file selection, masked chunked note input, confirmed key,
  exclusive new BMP output and timed reveal/secret wiping. One C3 compile
  sanity PASS (135.161s), `/tmp/x4-p4f-build.log`; image 6,389,472 bytes,
  stock OTA free 164,128 bytes (reserve warning). No host/runtime crypto,
  simulator, soak or device tests run. Usage observed 2% → 19%, weekly
  48% → 51%, no reset. P4 actionable source ports complete; Medical Card
  access policy and hardware gates remain open. Next: P5 radio migration.

- 2026-09-14 04:31 UTC wakeup, P5 checkpoint: ClockSync and FontDownload
  acquire station ownership around their existing WiFi picker; checked owner
  release/status, busy handling and fallible picker allocation added. Font-change
  restart retained after owned teardown. Source integrated, runtime unverified.
  One C3 compile sanity PASS (145.447s), `/tmp/x4-p5a-build.log`; image
  6,391,744 bytes, stock OTA free 161,856 bytes (reserve warning). No host,
  simulator, network, soak or hardware tests run. Usage observed 15% → 41%,
  weekly 55% → 59%, no reset. Next: KOReaderSync; picker and remaining radio
  migrations still pending. OTA/recovery and unrelated files unchanged.

- 2026-09-14 09:32 UTC wakeup, P5 checkpoint: KOReaderSync station ownership
  integrated (wip), owner-checked early/exit release, station/IP preflight and
  fallible picker; existing reader reboot and TLS/EPUB flow retained. One C3
  compile sanity PASS (31.696s), `/tmp/x4-p5b-build.log`; image 6,392,080
  bytes, stock OTA free 161,520 bytes (reserve warning). No host, simulator,
  live sync/network, soak or hardware tests run. Usage observed 18% → 38%,
  weekly 63% → 66%, no reset. Next: CrossPointWebServer/AP ownership mode.
  Unrelated files, OTA/recovery code and shipping partitions preserved.

- 2026-09-16 19:30 UTC wakeup, P5 checkpoint: bounded owner-checked AP
  acquisition/address API and AP cleanup added to RadioManager. Web-server
  consumer wiring remains next; no site-4 completion or runtime AP claim.
  One C3 compile sanity PASS (220.334s), `/tmp/x4-p5c-build.log`; image
  6,392,272 bytes, stock OTA free 161,328 bytes (reserve warning). No host,
  simulator, radio, network, soak or hardware tests run. Usage observed
  21% → 51%, weekly 71% → 75%, no reset. Next: CrossPointWebServer AP/STA
  ownership and existing restart/service cleanup integration. Unrelated work,
  OTA/recovery code and shipping partitions preserved.

- 2026-09-17 00:30 UTC wakeup, P5 checkpoint: web-server AP/STA ownership,
  address/status/RSSI, picker-cancel release and guarded startup/error/exit
  cleanup integrated (wip). Fast-exit restart and legacy Calibre fallback remain.
  One C3 compile sanity PASS (28.283s), `/tmp/x4-p5d-build.log`; image
  6,393,760 bytes, stock OTA free 159,840 bytes (reserve warning). No live
  transfer/radio, host, simulator, soak or hardware tests run. Usage observed
  22% → 46%, weekly 81% → 84%, no reset. Next: the two ESP-NOW sync sites;
  shared picker/OTA migrations remain pending. Unrelated work preserved.

- 2026-09-19 15:13 UTC wakeup, P5 checkpoint: NearbyStatsSync and
  NearbyBookPositionSync acquire named ESP-NOW holds; manager configures channel
  and power save. Partial startup failures clean up, failed startup cannot send,
  and callbacks/ESP-NOW stop before owner-checked radio shutdown. Reader restart
  semantics and packet/security formats retained. Source wip/unverified.
  One C3 compile sanity PASS (28.639s), `/tmp/x4-p5e-build.log`; image
  6,394,528 bytes, stock OTA free 159,072 bytes (reserve warning). No host,
  simulator, two-device sync, soak or hardware tests run. Usage observed
  24% → 41%, weekly 4% → 6%, no reset through compile/checkpoint boundary.
  Next: shared WiFi picker; OTA/recovery release gates remain open.
  Unrelated work and shipping partitions preserved.

- 2026-09-19 20:14 UTC wakeup, P5 picker checkpoint: explicit parent tokens
  wired through four managed callers; denied/lost ownership prevents picker
  operations and teardown, cancellation preserves the parent's reservation,
  unfinished exits clean up. Wip; SDK migration/legacy handoff remains next.
  C3 compile PASS, final 25.824s (`/tmp/x4-p5f-final-build.log`), after
  initial 29.649s compile and a Done-button correction. Image 6,394,976 bytes,
  OTA free 158,624 bytes; reserve warning remains, partitions unchanged.
  No host/simulator/soak/device tests. Usage 6% → 17%, weekly 8% → 10%;
  no window rollover (reset timestamp varied by one second). Unrelated work
  preserved. Resume site 7 before OTA; five-hour cadence remains unchanged.

- 2026-09-20 01:15 UTC wakeup, P5 picker scan checkpoint: async scan start,
  polling, bounded result reads and cleanup moved into owner-checked manager
  APIs. Retains at most 40 SDK results plus manual SSID entry; SDK internal
  allocation remains outside that cap. Source wip; association/legacy handoff
  next. One C3 compile PASS (32.470s), `/tmp/x4-p5g-build.log`; image
  6,395,600 bytes, stock OTA free 158,000 bytes (reserve warning).
  No host/simulator/soak/device tests. Usage 8% → 17%, weekly 12% → 13%
  through compile/checkpoint boundary, no reset. Unrelated work preserved;
  partitions and OTA/recovery code unchanged. Five-hour cadence continues.

- 2026-09-20 06:15 UTC wakeup, P5 connection checkpoint: picker preparation,
  begin and disconnect paths moved behind manager authorization; preserves
  non-erasing disconnect, strongest-AP policy, parent holds and credentials.
  Hostname uses 46 bytes of local buffers, no new heap storage. Wip/unverified.
  C3 compile PASS (27.781s), `/tmp/x4-p5h-build.log`; image 6,396,144 bytes,
  stock OTA free 157,456 bytes, reserve warning unchanged. No deferred suites
  or device tests. Usage 10% → 15%, weekly 15% → 16% at compile boundary,
  no reset. Next: status/events and legacy handoff, then OTA. Unrelated work,
  shipping partitions and five-hour cadence preserved.

- 2026-09-20 13:14 UTC wakeup, P5 status/events checkpoint: picker uses
  manager status snapshots/MAC reads and centralized event logging; no direct
  WiFi/ESP SDK calls remain in that activity. Atomic callback-shared flags;
  legacy handoff remains next, source wip/unverified. C3 compile PASS
  (27.492s), `/tmp/x4-p5i-build.log`; image 6,396,768 bytes, stock OTA free
  156,832 bytes, reserve warning remains. No deferred suites/device tests.
  Usage 21% → 34%, weekly 17% → 19% through compile/checkpoint, no reset.
  Unrelated work, partitions and five-hour cadence preserved.

- 2026-09-20 18:15 UTC wakeup, P5 parent batch: Settings Wi-Fi and KOReader
  authentication/sign-up now acquire/pass/release named holds. Settings releases
  on picker return/global exit; auth preserves own-session restart and refuses
  foreign-session borrowing/restart. Fallible picker allocation, source wip.
  One C3 compile PASS (37.353s), `/tmp/x4-p5j-build.log`; image 6,397,296
  bytes, stock OTA free 156,304 bytes, reserve warning remains. No deferred
  suites/device tests. Usage 12% → 26%, weekly 22% → 24% at checkpoint,
  no reset. Next OPDS/Calibre, then OTA. Unrelated work/partitions preserved.

- 2026-09-20 23:15 UTC wakeup, P5 OPDS/Calibre batch: named parent holds,
  guarded requests/server startup, fallible picker/server allocation, preserved
  restart paths and removal of web parent's legacy Calibre teardown. Source
  wip/unverified. One C3 compile PASS (23.453s), `/tmp/x4-p5k-build.log`;
  image 6,397,440 bytes, stock OTA free 156,160 bytes, reserve warning remains.
  No deferred suites/device tests. Usage 14% → 28%, weekly 27% → 29%
  through checkpoint, no reset. Next OTA then remove picker legacy fallback.
  Unrelated work and shipping partitions preserved; five-hour cadence unchanged.

- 2026-09-21 04:16 UTC wakeup, P5 source completion: OTA owns its station,
  guards update check/install entry, uses fallible picker allocation and releases
  on exit. All nine picker callers require tokens; null-owner fallback removed.
  Updater validation/install/success reboot and partition table unchanged.
  C3 compile PASS (29.433s), `/tmp/x4-p5l-build.log`; image 6,397,552 bytes,
  stock OTA free 156,048 bytes, reserve warning remains. Source wip/unverified;
  no flashing, host/simulator/soak/device tests. Usage 15% → 27%, weekly
  32% → 34% through checkpoint, no reset. Next P6 approved ports; release
  hardware/recovery gates stay open. Unrelated work and five-hour cadence preserved.

- 2026-09-21 09:16 UTC wakeup, P6 WiFi Connect: Tools > WiFi Networks
  registers the existing picker with a standalone tools_wifi hold. Scan/select,
  hidden SSIDs and credential persistence are reused; success/cancel/global
  exit release the hold. Existing parent-owned constructor remains unchanged.
  Source wip/unverified. One C3 compile PASS (191.767s after dependency restore),
  `/tmp/x4-p6a-build.log`; image 6,397,824 bytes, OTA free 155,776 bytes,
  reserve warning remains. No host/simulator/soak/device tests. Usage observed
  17% → 48%, weekly 38% → 43%, no reset. Unrelated work preserved.
  Device check: Tools > WiFi Networks, connect/save/forget/cancel, global Home,
  then Clock Sync; verify tools_wifi releases and denied entry leaves another
  owner untouched. No cache reset. Next remaining approved P6 utilities/recon.

- 2026-09-21 14:17 UTC wakeup, P6 WiFi Scanner core: adapted Biscuit's
  snapshot/detail concept with 40 fixed AP records (1,680 bytes in the fallibly
  allocated activity), passive SDK scans, RSSI ordering, sanitized SSID display,
  BSSID/channel/security details and manual rescan. No association/export/live
  charts yet. SDK internal scan memory is not capped by the result buffer.
  Source wip/unverified; keyboard/button browsing, touch Back supported.
  Initial compile found a theme API mismatch; corrected final C3 compile PASS
  (69.013s), `/tmp/x4-p6b-final-build.log`. Image 6,402,160 bytes, stock OTA
  free 151,440 bytes, reserve warning remains. No host/simulator/soak/device tests.
  Usage reached 40% from 0%, weekly 44% → 50% at correction/build boundary;
  implementation stopped for verification/checkpointing. Reset timestamp moved
  one second without a window rollover. Unrelated work/partitions preserved.
  Device: Recon > WiFi Scanner, inspect APs with Left/Right, Confirm rescan,
  Back/global Home then Clock Sync; verify passive-only RF behavior, capped
  results, failed scan/denied owner, orientation and heap. No cache reset.
  Next: remaining approved scanner views/export and P6 utilities.

- 2026-09-21 19:19 UTC wakeup, P6 scanner channel view: 13-channel AP-count
  chart and selected-channel peak/mean RSSI derived from the existing capped
  passive snapshot. Page/Up/Down switches views; Left/Right selects channel.
  Counts are labeled observed snapshot data, not congestion recommendations.
  Uses 56 bytes of temporary arrays, no additional scans or heap buffers.
  One C3 compile PASS (127.178s), `/tmp/x4-p6c-build.log`; image 6,403,600
  bytes, stock OTA free 150,000 bytes, reserve warning remains. Source wip;
  no host/simulator/soak/device tests. Usage 20% → 42%, weekly 55% → 59%,
  no reset at checkpoint. Unrelated work/partitions preserved.
  Device: Recon > WiFi Scanner, toggle views, inspect empty/populated channels,
  rescan, rotate and exit to Clock Sync; check chart bounds/ownership. No cache
  reset. Next: approved signal history/CSV export and remaining P6 utilities.

- 2026-09-22 00:21 UTC wakeup, P6 scanner CSV export: Page Back saves up to
  40 retained rows to exclusive /crossink/wifi/scan-00.csv through scan-99.csv.
  Streams bounded rows, quotes/doubles SSID quotes and prefixes formula-like
  SSIDs for spreadsheet safety. Exports sanitized display SSIDs; no credentials.
  Checked mkdir/open/write/sync/close, best-effort partial-file removal, visible
  success/failure. No growing CSV string or added radio scan. Source wip.
  C3 compile PASS (160.48s), `/tmp/x4-p6d-build.log`; image 6,405,088 bytes,
  stock OTA free 148,512 bytes, reserve warning remains. No deferred suites or
  hardware tests. Usage 21% → 46%, weekly 63% → 67%, no reset at checkpoint.
  Device: export repeated snapshots, inspect commas/quotes/formula-like SSIDs,
  all 100 occupied slots, absent/full/removed SD, then exit and reuse radio.
  No cache reset. Next signal history, then remaining P6 utilities.
  Unrelated work and partitions preserved.

- 2026-09-22 05:23 UTC wakeup, P6 scanner signal history: view cycle now
  details/channels/signal. Pins selected BSSID, stores 40 outcomes in an 80-byte
  fixed ring, shows current/min/mean/max, and leaves gaps for unseen/failed
  scans. Passive full scans pause five seconds after completion while signal
  view is active; no sampling in other views or during export-result display.
  Missing means absent from the capped snapshot, not proof the AP is offline.
  Blocking scan behavior remains; charts show scan sequence, not fixed time.
  Source wip/unverified. C3 compile PASS (142.528s), `/tmp/x4-p6e-build.log`;
  image 6,406,784 bytes, stock OTA free 146,816 bytes, reserve warning remains.
  No host/simulator/soak/device tests. Usage 22% → 46%, weekly 72% → 75%,
  no reset at checkpoint. Unrelated work/partitions preserved.
  Device: select an AP, cycle to signal view, vary signal/remove AP, run past
  40 scans, force scan failure, switch views/export/exit and reuse radio.
  Check graph gaps, BSSID identity, bounds/orientation and heap; no cache reset.
  Next remaining approved P6 network utilities/recon ports.

- 2026-09-23 00:03 UTC wakeup, P6 DNS Lookup: Tools entry with named
  station hold, fallible picker/keyboard, 253-byte ASCII hostname limit and one
  IPv4/IPv6 result. Manager validates input/ownership and rechecks connection
  after synchronous SDK resolution. SDK timeout/cache policy retained; no
  background queries. Fixed activity buffers plus one bounded SDK formatting
  String per lookup; no recurring allocation loop. Source wip/unverified.
  C3 compile PASS (201.434s), `/tmp/x4-p6f-build.log`; image 6,410,544 bytes,
  stock OTA free 143,056 bytes, reserve warning remains. No host/simulator,
  soak or live network/device tests. Usage 19% → 48%, weekly 80% → 84%
  at late-build boundary, no reset. Unrelated work/partitions preserved.
  Device: Tools > DNS Lookup, connect, resolve known/missing/long/invalid names,
  try IPv4/IPv6 results, drop Wi-Fi and cancel/global Home; verify radio reuse.
  No cache reset. Next remaining approved P6 utilities/recon ports.

- 2026-09-23 05:04 UTC wakeup, P6 mDNS Browser core: Tools service selection
  (ten TCP service types), single 2-second SDK query, eight fixed records with
  name/hostname/IPv4/port, manual repeat and owned station cleanup. Refuses an
  existing mDNS responder; frees query results and its responder before returning.
  Result storage is 1,184 bytes in the fallibly allocated activity; SDK transient
  TXT/address/task memory still needs measurement. Source wip/unverified; names
  are display-sanitized/truncated. No all-services aggregation, CSV or IPv6 detail
  yet; these remain P6 work, alongside other approved utilities/recon.
  One C3 compile PASS (126.098s), `/tmp/x4-p6g-build.log`; image 6,415,104 bytes,
  unchanged OTA free 138,496 bytes, reserve warning remains. No host/simulator,
  live queries, soak or hardware tests. Usage 3% → 16%, weekly 87% → 89% at
  late-build boundary, no reset. Unrelated work and partitions preserved.
  Device: Tools > mDNS Browser, connect, select/discover a known TCP service,
  browse results with Left/Right; check empty, >8, IPv6-only and lost-Wi-Fi cases.
  Back returns to selection then exits; test global Home, busy responder/radio,
  repeated-query heap and subsequent Clock Sync/Calibre. No cache reset.

- 2026-09-24 UTC manual continuation, P6 mDNS IPv6/CSV: records retain first
  IPv4 and IPv6 addresses (numeric scope when supplied by SDK). Page Back exports
  up to eight records to exclusive `/crossink/mdns/services-00.csv` through
  `services-99.csv`; streams quoted fields with formula-prefix protection,
  checks write/sync/close and attempts partial-file removal on failure.
  Result storage grows 384 bytes to 1,568 bytes in the activity; export uses
  bounded stack fields, no document-sized buffer. All-services aggregation
  remains next; source is wip/unverified. One C3 compile PASS (225.112s),
  `/tmp/x4-p6h-build.log`; image 6,418,000 bytes, unchanged OTA free 135,600
  bytes, reserve warning remains. No host/simulator/soak/live network/device
  tests. Usage 1% → 15%, weekly 0% → 2% at mid-build boundary, no reset.
  Unrelated work and shipping partitions preserved.
  Device: discover IPv4-only/IPv6-only/dual-stack services, inspect address
  display and export columns; check commas/quotes/formula-like names, occupied
  export slots, absent/full/removed SD, dismiss export result and exit/reuse
  radio. Earlier exports must remain intact. No cache reset.

- 2026-09-23 local: user authorized all available included usage. Removed
  artificial usage deferrals and one-batch-per-wakeup cap from the active
  instructions and saved automation; five-hour cadence and safeguards retained.

- 2026-09-24 06:08 UTC run, P6 mDNS completion checkpoint: all-services
  selection steps through ten TCP types, one 2-second query per loop. Retains
  eight total records plus eight service-index bytes; CSV preserves each row's
  type. Back cancels between queries; failed/cancelled/capped sweeps are marked
  partial. Source wip/unverified. C3 compile PASS (144.829s),
  `/tmp/x4-p6i-build.log`; image 6,418,656 bytes, OTA free 134,944, reserve
  warning remains. No deferred suites/device tests. Usage 10% → 23%, weekly
  7% → 9%; continuing under full-usage policy. Device: browse All services,
  cancel midway, exceed cap, drop Wi-Fi, export mixed types and reuse radio.
  No cache reset. Next Ping/remaining P6 utilities; unrelated work preserved.

- 2026-09-24 06:08 UTC run, P6 TCP utilities batch: Ping (TCP) performs five
  port-80 attempts with connection timings, no ICMP/loss claim. Host Scanner
  discovers TCP-80 responders in the owned station's local /24 slice or smaller
  subnet, excludes own/network/broadcast addresses, caps at 32 eight-byte records,
  checks 14 common TCP ports on explicit selection and streams numbered CSV.
  Shared manager uses nonblocking sockets with bounded waits, explicit close,
  owner checks and subnet-change aborts. UI cancels between probes; no worker
  tasks or application receive buffers. SDK socket memory needs device checks.
  Source wip/unverified. C3 compile PASS (173.720s), `/tmp/x4-p6j-build.log`;
  image 6,428,800 bytes, OTA free 124,800, reserve warning persists. No deferred
  suites/live network/device tests. Usage 44% five-hour/13% weekly at boundary;
  continuing HTTP Client under full-usage policy. Unrelated files preserved.
  Device: Ping reachable/closed/unresolved targets, cancel and radio reuse;
  Host Scanner /24 and smaller subnets, DHCP changes, >32 responders, partial
  port checks, missing/full SD and CSV tested/open columns. Check heap and
  orientation. No cache reset; no flashing/partition changes.

- 2026-09-24 06:08 UTC run, P6 HTTP Client: explicit GET/plain-text POST menu,
  fixed 256-byte URL/512-byte body and 1024-byte response preview. Helper uses
  esp_crt_bundle_attach, refuses embedded credentials/encoded authorities, does
  not follow redirects, and always cleans the client. Preview flattens whitespace
  and replaces non-ASCII bytes; cap is visible. SDK read/connect timeouts apply;
  write/read loops also check elapsed time and ownership. DNS/TLS setup timing
  and SDK allocation peaks require hardware measurement; no hard overall deadline
  claimed. Fixed activity data ~1.8 KiB; large SDK config allocated fallibly off
  task stack. Source wip/unverified. C3 compile PASS (162.499s),
  `/tmp/x4-p6k-build.log`; image 6,434,560 bytes, OTA free 119,040, reserve warning.
  No deferred suites/live requests/device tests. Usage read unavailable at this
  boundary; continuing with checkpoints per updated policy. Unrelated work kept.
  Device: valid/invalid TLS, GET/POST, 204/redirect/error/chunked/large responses,
  timeout/disconnect, paging/orientation and repeated entry/exit heap. No cache
  reset. Next passive recon; shipping partitions unchanged.

- 2026-09-24 06:08 UTC run, P6 passive monitor batch: shared fixed 2 KiB
  callback queue, 96-byte frame prefix, eight recent events, channel/hop/pause
  controls. Packet Monitor counts types/drops and writes exclusive PCAP files
  capped at 1 MiB; timestamps are dequeue uptime, FCS stripped per native SDK
  length contract. Probe Sniffer displays source/SSID/RSSI; Deauth Detector
  counts deauth/disassociation frames and reports protected/short reasons as
  unavailable. No attack attribution. Callback only copies; bounded loop parses
  and writes SD. Manager owner checks plus short dispatch/detach critical section
  prevent context teardown racing an in-flight copy. Runtime/RF behavior unverified.
  Source wip; channel chart/CSV, probe aggregation/CSV and deauth spike view remain.
  Initial compile rejected category ordering; corrected final C3 PASS (110.438s),
  `/tmp/x4-p6l-final-build.log`. Image 6,443,728 bytes, OTA free 109,872, reserve
  warning persists. No deferred suites, live capture or device tests. Usage
  84% five-hour/19% weekly at correction boundary; durable checkpoint before
  more work. Unrelated work preserved; no flashing or partition changes.
  Device: each Recon entry, fixed/hopping channels, pause/resume/Home and next
  radio app; malformed/protected/short frames, queue pressure and heap. Packet
  Monitor: inspect PCAP prefix lengths/uptime, cap, all slots, SD removal/failure
  and partial-file status. No cache reset; RF passivity remains a hardware gate.

- 2026-09-24 11:09 UTC run, P6 monitor summaries: channel frame chart/CSV,
  24 fixed source-MAC rows (1,152 bytes), probe last-SSID/RSSI/count summaries
  and quoted/formula-safe CSV. Packet Up toggles chart, Down exports; Probe
  Page Back exports. Deauth burst threshold matches reference (five frames in
  approximately two seconds), labels actual processing interval, Page Back
  clears; no device-count or attack claim. Source wip/unverified. One C3
  compile PASS (152.545s), `/tmp/x4-p6m-build.log`; image 6,447,456 bytes,
  OTA free 106,144, reserve warning. No deferred suites/device/live capture tests.
  Usage 16% → 33%, weekly 24% → 27%; continuing snapshot/logger ports. Unrelated
  work/partitions preserved. Device: >24 source MACs, repeat/randomized MACs,
  mixed SSID quoting, saturated channel counters/unequal dwell, pause/export,
  queue drops and burst acknowledge. Check SD failures and radio reuse; no cache reset.

- 2026-09-24 11:09 UTC run, P6 AP journal batch: AP History repeats capped
  passive observations at 1/5/10/30-minute pauses; Wardriving logs first sightings
  at 10-second pauses. Both track at most 64 BSSIDs, log to new numbered files
  capped at 1 MiB, close after each scan, and retain partial logs on failure.
  Network Change compares at most 40 BSSIDs with new/absent/metadata labels,
  deduplicates results and persists explicit version-1 CRC-protected baselines
  in increasing exclusive slots. Invalid latest files fall back to earlier valid
  slots; failed saves preserve the active baseline. Fixed shared activity buffers
  ~5.4 KiB. Source wip/unverified. C3 PASS (140.892s), `/tmp/x4-p6n-build.log`;
  image 6,456,128 bytes, OTA free 97,472, reserve warning persists. No deferred
  suites/live scan/device tests. Continuing remaining P6; unrelated work preserved.
  Device: repeated/empty/capped scans, pause/resume, first/last uptime, duplicate
  BSSIDs, >64 identities, SD removal/full logs; baseline reload, corruption/short
  files, exhausted slots, channel/security/SSID changes and absent snapshot
  entries. Check radio reuse and heap. No cache reset or partition changes.

- 2026-09-24 11:09 UTC run, P6 signal/watch batch: Signal Locator uses 40
  fixed AP rows (1,680 bytes) and three bounded sample positions, reports
  missing readings and strongest observed RSSI without location inference.
  Heat Map reuses the AP journal buffers for RSSI CSV at five-second pauses,
  capped at 1 MiB/10,000 rows. Perimeter Watch reuses 64 records for a volatile
  baseline and new BSSID observations, with pause/reset and exclusive CSV export;
  no intrusion attribution. Source wip/unverified. C3 compile PASS (144.550s),
  `/tmp/x4-p6o-build.log`; image 6,462,240 bytes, OTA free 91,360, below the
  262,144-byte reserve. Deferred suites/device/RF tests not run. Usage now
  64% five-hour/31% weekly. Unrelated work and partitions preserved.
  Device: missing/reappearing target samples, cancel/retry, baseline reset,
  capped identities, pause/resume, journal row/file caps, SD failure and export
  quoting; check radio reuse and heap after repeated entry/exit. No cache reset.

- 2026-09-24 16:09 UTC run, P6 Crowd Density: reused fixed passive queue and
  24-MAC table; 60 fixed history rows add 720 bytes. Thirty-second processing
  windows show actual elapsed time and untracked frames, with cumulative queue
  drops visible. Resume discards the partial window; counts never estimate
  people/devices. Source wip; chart remains, runtime/RF tests deferred. C3
  compile PASS (130.300s), `/tmp/x4-p6p-build.log`; image 6,463,792 bytes,
  OTA free 89,808, reserve warning persists. Initial usage 4%/weekly 33%.
  Full Sweep reference requires BLE and makes unsupported hidden-SSID threat
  inferences; marked blocked pending passive-only composite scope. No other
  manual repo task active; unrelated work retained. No deferred suites run.
  Device: repeated/randomized/>24 source MACs, 60-window wrap, browsing,
  pause/resume, channel switching/hopping and queue pressure; check exit radio
  release/heap. No cache reset, flashing or partition changes.

- 2026-09-24 16:09 UTC run, P6 metadata/chart batch: Device Fingerprint
  reuses the 24-row probe summary/CSV and owner-checked capture; displays MAC
  administration bit, RSSI/channel/count/SSID and explicitly unknown OS.
  Reference probe-count OS guesses are not reliable identification. Crowd
  history chart uses the fixed 24-MAC scale and existing 60 windows. No new
  capture buffers. Both wip/unverified. C3 PASS (138.882s),
  `/tmp/x4-p6q-build.log`; image 6,464,672 bytes, OTA free 88,928, reserve warning.
  No deferred suites/device tests run. Vendor Lookup awaits absent external
  dataset versus ledger flash-table choice; Full Sweep/BLE gates stay open.
  Actionable P6 source work checkpointed; P7 next. Usage at prior boundary
  19% five-hour/35% weekly, no artificial usage stop.
  Device: global/local/multicast MACs, repeated/overflow observations, CSV
  escaping/SD errors, chart wrap/orientations, pause/resume and owner release.
  No cache reset. Unrelated work and shipping partitions preserved.

- 2026-09-24 16:09 UTC run, P7 Matrix Rain: reference falling-character
  effect ported with fixed ~3.4 KiB grid/column arrays, runtime safe-area layout,
  cosmetic local PRNG, translated UI, pause/density/speed controls and normal
  auto-sleep. Animation intervals 1/2/3 seconds; no busy-loop override or extra
  framebuffer. Source wip/unverified; wide screens may leave unused columns.
  C3 compile PASS (137.983s), `/tmp/x4-p7a-build.log`; image 6,467,440 bytes,
  OTA free 86,160, reserve warning remains. Usage boundary 36%/weekly 38%.
  No deferred suites/device tests run. PORT_NOTES records orientation, ghosting,
  input, pause, sleep, timing/battery and heap checks; no cache reset.
  P7 remaining ports next. Unrelated work/partitions preserved; no flashing.

- 2026-09-24 21:09 UTC run, P7 Voronoi: fixed 6,000-byte cell cache and
  320-byte points, orientation-aware step size within 100x60 cells, clipped
  edges, 5–40 points, explicit regeneration and dither/boundary rendering.
  No animation or extra framebuffer. Maximum 240,000 distance comparisons
  per generation; no measured performance claim. Source wip/unverified.
  C3 compile PASS (131.944s), `/tmp/x4-p7b-build.log`; image 6,469,536 bytes,
  OTA free 84,064, reserve warning remains. Usage 8% → 21% five-hour,
  41% → 43% weekly. No deferred suites/device tests. Other manual repo work
  not observed; unrelated files preserved. Device checklist in PORT_NOTES:
  both orientations, point-count bounds, repeated generation, clipped edges,
  dither visibility, input latency, auto-sleep and entry/exit heap. No cache
  reset, flashing or partition changes. Remaining P7 ports next.

- 2026-09-25 02:11 UTC run, P7 Chess: reference simplified game and random
  bot ported with 28-pair fixed move lists (228 bytes each), no recursive
  search, and single-move reservoir selection replacing 3,488-byte bot array.
  Rejects king capture, fails closed/logs missing king, serializes loop updates
  with rendering; normal auto-sleep and Back during bot wait. Setup discloses
  omitted castling/en passant/underpromotion/repetition/move-count/material
  draws. Source wip/unverified. C3 PASS (132.183s), `/tmp/x4-p7c-build.log`;
  image 6,476,192 bytes, OTA free 77,408, reserve warning remains. No deferred
  suites/gameplay/device tests run. Initial usage 9% five-hour/45% weekly.
  Device/V1: pins, king adjacency, check escapes, mate/stalemate, captures,
  promotion, human/bot/cancel/new game, orientations, stack/heap and worst-case
  move latency (PORT_NOTES). No cache reset. Unrelated work and partitions
  preserved; no other active repo task observed. Remaining P7 ports next.

- 2026-09-25 02:11 UTC run, P7 Screen Decoy: four translated cosmetic
  views with explicit selection/preview/activation and Back/Confirm exit. No
  lock, encryption, power, radio or storage changes; normal sleep may replace
  the view, disclosed before activation. Scalar state/flash key table only.
  Initial integration missed registry/keys; subsequent compile caught indexed
  tr macro misuse, corrected to I18N.get. Final C3 PASS (78.671s),
  `/tmp/x4-p7d-corrected-build.log`; image 6,478,912 bytes, OTA free 74,688,
  reserve warning remains. Source wip; deferred suites/device tests not run.
  Device: four views, preview/cancel/activate, blank-screen exit, orientations,
  sleep/wake/recovery and unchanged storage/radio/security state (PORT_NOTES).
  No cache reset or flashing. Unrelated files preserved. Remaining P7 next.

- 2026-09-25 07:11 UTC run, P7 Task Manager diagnostics: platform-isolated
  internal/PSRAM total/free/largest/low-water reads, absent/simulator metrics
  explicitly unavailable, five-second refresh, SD/display/boot ticks and
  managed-radio owner/duration. Fixed snapshot/48-byte owner buffer; no task
  termination, memory clearing, radio acquisition or writes. CPU/flash detail
  stays in base Settings. Independent readings/low-water caveats visible.
  Source wip/unverified. C3 PASS (203.701s including dependency refresh),
  `/tmp/x4-p7e-build.log`; image 6,482,144 bytes, OTA free 71,456, reserve
  warning persists. Usage 11% → 36% five-hour, 53% → 57% weekly. Deferred
  suites/device tests not run. No other active repo work observed; unrelated
  files/partitions preserved. Device: compare serial allocator readings,
  C3 absent/S3 separate PSRAM, SD/radio status, refresh/page/orientation/sleep
  and repeated entry/exit heap (PORT_NOTES). No cache reset or flashing.

- 2026-09-25 12:11 UTC run, P7 Network Monitor views: menu reuses owned
  Deauth monitor and WiFi Scanner with new shared-SSID observations. Forty-byte
  group index compares pre-sanitization SSIDs; hidden names stay separate,
  BSSIDs deduplicated within groups, channel/open-protected counts bounded by
  the 40-result snapshot. No rogue/attack attribution. Child allocation checked;
  parent owns no radio. Source wip: source/BSSID aggregation and rate graph next.
  C3 PASS (137.374s), `/tmp/x4-p7f-build.log`; image 6,485,280 bytes, OTA free
  68,320, reserve warning persists. Deferred suites/device/RF tests not run.
  Usage initially 55%/weekly 60%, then reset to 16%/weekly 62%; no usage
  deferral applied. No overlapping active repo task observed; unrelated work
  and partitions preserved. Device checklist in PORT_NOTES covers both modes,
  radio handoff/reuse, hidden/duplicate/same-display names, mixed security,
  capped scans, CSV, orientation and heap. No cache reset or flashing.

- 2026-09-25 17:12 UTC run, P7 Network Monitor summaries: fixed 24-key
  source/BSSID/subtype table with first/last processing uptime, latest metadata,
  saturating counts and untracked-event counter; 40 elapsed-time rate windows
  covering deauth/disassociation frames. Up toggles chart; Down cycles events;
  Page Back saves numbered exclusive CSV and acknowledges burst. Unknown or
  protected reasons export -1. Queue/untracked counts exported; no attribution.
  Fixed summary/rate storage adds approximately 2 KiB to shared monitor.
  Initial C3 compile found uint32_t/std::max mismatch; explicit type corrected.
  Final C3 PASS (84.420s), `/tmp/x4-p7g-final-build.log`; image 6,488,352 bytes,
  OTA free 65,248, reserve warning persists. Source wip; deferred suites,
  device/RF/SD checks not run. Usage 14% → 37% five-hour, 65% → 69% weekly.
  Device: repeat keys, >24 keys, subtype split, protected/short reasons,
  rate wrap/pause/channel hopping, CSV slots/SD failures, queue pressure and
  repeated entry/exit heap. No cache reset, flashing or partition changes.
  No other active repo task observed; unrelated files preserved.

- 2026-09-25 22:14 UTC run, P7 Casino core modes: Coin Flip, Higher/Lower
  and all ten single-zero Roulette bet types, fixed 52-card rank deck, seven
  stakes, widened/capped credit arithmetic and confirmed reset. Play credits
  only, no cash value/purchases/storage writes; session resets disclosed.
  Slots/Blackjack/Loot Box/persistence remain. C3 PASS (596.308s),
  `/tmp/x4-p7h-build.log`; image 6,494,128 bytes, OTA free 59,472, reserve
  warning persists. Source wip; deferred suites/gameplay/device tests not run.
  Initial usage 15% five-hour/72% weekly. No other active repo task observed;
  unrelated files preserved. Device/V1: payout boundaries/zero/ties, deck
  exhaustion, cash-out/Back, caps/insufficient credits/reset cancellation,
  orientation/sleep/heap (PORT_NOTES). No cache reset, flashing or partition
  changes. Continuing related Blackjack work after this checkpoint.

- 2026-09-29 16:40 UTC resumed checkpoint: Blackjack source from the
  interrupted September 25 run retained; temporary build log was gone, so a
  clean C3 compile was rerun. PASS (234.787s), `/tmp/x4-p7i-resume-build.log`;
  image 6,495,968 bytes, OTA free 57,632, reserve warning persists. Two fixed
  12-card hands, fresh deck each round, soft-ace adjustment, natural precedence,
  push/refund and capped payout arithmetic. Dealer stands on 17; no split,
  double, insurance or surrender. Source wip/unverified. Deferred gameplay,
  simulator, soak and device tests not run. Initial usage 19% five-hour/3%
  weekly; no other active repo task observed. Unrelated files and shipping
  partitions preserved; no flashing. Hardware/V1: both/player/dealer natural,
  multi-card 21, soft aces/busts/pushes, odd-stake rounding, caps, hidden dealer
  information and controls (Casino PORT_NOTES). No cache reset. Casino Slots,
  Loot Box and persistence remain actionable.

- 2026-09-29 P7 Classic Slots: three fixed reels, reference Classic payouts,
  translated symbols/rules and session credits integrated (wip). C3 compile
  PASS (133.65s), image 6,497,488 bytes; 56,112 bytes OTA space remains,
  below reserve. No device/gameplay tests claimed; next: Loot Box and remaining
  slot variants/powerups/persistence. Log: firmware-builds/logs/2026-09-29-slots-c3.log.

- 2026-09-29 P7 Loot Box: fixed 50-item collection, single/five draws,
  reference rarity guarantee and duplicate refunds integrated (wip). C3
  compile PASS (134.31s), image 6,503,616 bytes; 49,984 bytes OTA space
  remains below reserve. Gameplay/device tests deferred. Next: explicit saved
  progress, remaining slot machines/powerups. Log: firmware-builds/logs/2026-09-29-loot-c3.log.

- 2026-09-29 P7 Casino persistence: explicit menu save/load of credits and
  collection via two checked 23-byte records; no per-play writes or legacy
  import. C3 compile PASS (141.21s), image 6,505,520 bytes; 48,080 bytes
  OTA headroom below reserve. SD fault/power-loss/device validation deferred.
  Next: remaining slot machines/powerups. Log: firmware-builds/logs/2026-09-29-casino-save-c3.log.

- 2026-09-29 P7 Casino slot variants: all five machine tables/minimum stakes,
  payout browser, bounded free spins, double/wild powerups and Diamond holds
  integrated (wip). C3 compile PASS (133.75s), image 6,508,816 bytes; 44,784
  bytes OTA space remains below reserve. Casino six core modes now source
  complete with static visuals/manual saving; full gameplay/SD/device testing
  remains V1. Usage observed 4% -> 52% five-hour, 10% -> 17% weekly during
  the four coherent Casino batches; no reservation threshold applied.
  Next P7: PIN/duress wiring via SecureStore (do not copy reference unsalted
  PIN hash), then remaining approved defense/comms; product gates stay open.
  Log: firmware-builds/logs/2026-09-29-slot-variants-c3.log.

- 2026-09-30 P7 real/decoy vault: Defense unlock routes authenticated keys
  to separate real/decoy files; authorized setup rejects real-key reuse.
  Existing buffers/crypto/save flow reused, no boot lock or destructive duress
  action. C3 compile PASS (131.50s), image 6,510,208 bytes; 43,392 bytes
  OTA space below reserve. Runtime invocation/crypto/recovery validation remains
  deferred. Next: bounded vault-file deletion, remaining defense/comms.
  Log: firmware-builds/logs/2026-09-30-duress-c3.log.

- 2026-09-30 P7 bounded Quick Wipe adaptation: Delete local vault files
  has nine exact targets, separate timed confirmation and explicit limited
  outcome reporting. No recursion, secure-erasure claim or recovery access.
  C3 compile PASS (136.74s), image 6,512,608 bytes; 40,992 bytes OTA space
  below reserve. Deletion/device/fault tests deferred; no user files deleted.
  Next: bounded per-file encryption. Log: firmware-builds/logs/2026-09-30-vault-delete-c3.log.

- 2026-09-30 P7 small-file encryption: bounded 4 KiB SecureStore copies,
  16-file/512-entry scan, exclusive outputs and explicitly plaintext exports;
  originals preserved, no whole-SD claim. C3 compile PASS (133.60s), image
  6,517,856 bytes; 35,744 bytes OTA headroom below reserve. Crypto/round-trip/
  SD/device tests deferred. No user files processed. Usage observed 10% -> 50%
  five-hour, 20% -> 26% weekly across three defense batches.
  Phone Tether/Contact Exchange confirmed BLE-dependent; Security Sweep shares
  Full Sweep scope/BLE gates. Next actionable P7: Mesh Chat, then AP-based
  Dead Drop/Bulletin Board; Ghost/SOS remain product-gated.
  Log: firmware-builds/logs/2026-09-30-file-crypto-c3.log.

- 2026-09-30 P7 Mesh Chat direct mode: owner-checked RadioManager broadcast
  transport, callback teardown lock, bounded queue/history and explicit public
  channel-1 chat integrated (wip). C3 compile PASS (133.08s), image 6,523,280
  bytes; 30,320 bytes OTA space below reserve. RF/lifecycle/interoperability
  validation deferred; next peer discovery/opt-in bounded relay.
  Log: firmware-builds/logs/2026-09-30-mesh-c3.log.

- 2026-09-30 P7 Mesh Chat peers/relay: 16 expiring claimed identities,
  nominal 10s presence, opt-in TTL-3 forwarding with 1 KiB queue/1s rate limit,
  16-entry expiring duplicate filter and translated controls integrated (wip).
  C3 compile PASS (134.23s), image 6,525,728 bytes; 27,872 bytes OTA space
  below reserve. Core Mesh Chat source complete; RF/compatibility/lifecycle
  validation remains V1. Next actionable P7: AP-based Dead Drop/Bulletin Board.
  Removed stale P6 hint from automation; five-hour cadence unchanged.
  Log: firmware-builds/logs/2026-09-30-mesh-peers-c3.log.

- 2026-09-30 P7 Bulletin Board: fixed-buffer nonblocking HTTP service,
  latest 16 posts, password-required timed AP and text-only browser rendering
  integrated (wip). Service moved into a standalone HAL module so simulator
  replacement of lib/hal cannot hide its unavailable stub. Final C3 compile
  PASS (138.46s), image 6,534,000 bytes; 19,600 bytes OTA space below reserve.
  HTTP/security/AP/heap/device tests deferred. Next: bounded Dead Drop.
  Log: firmware-builds/logs/2026-09-30-board-final-c3.log.

- 2026-09-30 P7 small-file Dead Drop: shared bounded AP/HTTP service now
  supports exclusive 0–4096-byte uploads, 32 fixed slots and exact-path
  downloads under /crossink/drop; completed files persist, no overwrite/delete
  routes. Browser scripts syntax PASS; final C3 compile PASS (135.80s), image
  6,537,312 bytes; 16,288 bytes OTA space below reserve. HTTP/SD/AP/runtime
  verification deferred. Log: firmware-builds/logs/2026-09-30-drop-c3.log.
  Next: revisit P3 Transit Alert (reference BSSID matching is now unblocked by
  owned scanning), then WiFi QR vault gating and remaining scope decisions
  before V1. Do not pause: actionable source/validation work remains.

- 2026-09-30 P3 Transit Alert: fixed 32 checked stop records and owned passive
  top-five matching, 15s scans/30min foreground limit, visual uncertainty
  disclosure. C3 compile PASS (144.45s), image 6,544,640 bytes; 8,960 bytes
  OTA headroom below reserve. SD/RF/device tests deferred. Log:
  firmware-builds/logs/2026-09-30-transit-c3.log. Initial usage 0% five-hour,
  58% weekly; no active overlapping repo task observed. Unrelated files
  preserved; no flashing/partition changes. Next: authenticated WiFi QR Share.

- 2026-09-30 P7 WiFi QR Share: authenticated real-vault read-only mode,
  explicit 10s reveal, auth picker and escaped bounded payload using existing
  buffers. C3 compile PASS (151.70s), image 6,546,912 bytes; 6,688 bytes
  OTA headroom below reserve. Phone/security/device checks deferred. Log:
  firmware-builds/logs/2026-09-30-wifi-qr-c3.log. Actionable ports now source
  complete; V1 started. Initial simulator compile found missing mbedTLS headers
  in vault/TOTP integration; fixing real native crypto linkage next. No fake
  crypto or test pass claimed. Host suite configuring in fresh native directory.

- 2026-09-30 V1 host checkpoint: 251 CTest cases PASS in a fresh Darwin build,
  including five new vault/TOTP tests; 10 budget self-tests and flash-size
  scenarios PASS. Existing budget manifest lacks recent ports: not complete
  resource coverage. Native simulator missing crypto/verified-clock APIs under
  repair; smoke/soaks not yet passed. See verification/V1_2026-09-30.md.

- 2026-09-30 V1 integration repairs: simulator now links real host mbedTLS;
  verified NTP and captive DNS stay explicitly unavailable in native HAL.
  Simulator PASS (127.45s), C3 PASS (46.81s), image 6,546,912 bytes,
  6,688 bytes spare. Registry smoke + five 50-cycle/600000-ms entry
  soaks started; no PASS yet. See V1 record/logs before rerunning. No device,
  flash/partition actions or inferred runtime-memory gate passes.

- 2026-10-01 V1 continuation: prior registry/reader smoke and all five full
  entry-screen soaks PASS (Casino, Chess, FileCrypto, Transit, WiFi QR); locked/
  unavailable screens are not functional crypto/RF coverage. Expanded real-crypto
  storage-fault and loopback HTTP tests: all 263 host cases PASS. P1 game soak
  selectors compile PASS; five new soaks running, not yet passed. Logs/details
  in verification/V1_2026-09-30.md. Usage initially 0% five-hour/74% weekly;
  unrelated files preserved, no overlapping manual repo task observed.

- 2026-10-01 V1 resource checkpoint: extracted 45 actual C3 activity object
  sizes from per-activity DWARF (ELF hash retained), replaced existing manifest
  object estimates, and clarified declared-model PASS wording. Static/transient
  peaks and missing manifest entries remain unverified; no memory-gain claim.
  Budget self-tests PASS. Sanitizer tests and P1 full entry soaks in progress.

- 2026-10-01 08:47 UTC resumed checkpoint: WiFi QR output bounds helper and
  three regression cases verified; 266 host cases PASS, 20 targeted sanitizer
  cases PASS across two runs. C3 PASS (195.33s), simulator PASS (102.43s),
  image 6,546,976 bytes / 6,624 OTA spare. Five P1 full lifecycle
  soaks verified PASS; gameplay/device/resource gaps remain. Continue V1,
  not P1 implementation. Usage 19% five-hour/92% weekly; no old deferral applied.

- 2026-10-01 V1 Sudoku logic: simulator-only harness exercises production
  generation/solving for 32 seeds, clue preservation, empty/invalid/unsatisfiable
  boards. Build PASS (56.24s), runtime explicit PASS/exit 0. No gameplay code
  changed. Next V1: deeper remaining game/UI workflows and remaining lifecycle/
  resource coverage; do not repeat completed host suites without new changes.

- 2026-10-01 V1 Chess logic: actual opening moves, pin/king safety, pawn
  attacks, queen promotion, mate/stalemate checks PASS; combined Sudoku rerun
  PASS. Simulator compile 4.96s. Only simulator test access/harness changed.
  Continue remaining V1 workflows/resources; source implementation remains
  complete for actionable ports, hardware/product gates remain open.

- 2026-10-01 13:48 UTC wakeup deferred: live account reports actual
  rate_limit_reached, 100% weekly / 4% five-hour, no paid credits.
  No reset redeemed. V1 remains active; pending simulator-only Blackjack
  changes preserved. Prior simulator build PASS (4.80s); runtime not yet
  verified, so batch not committed/pushed as complete. Resume runtime check
  and scoped checkpoint when included capacity returns. Five-hour cadence retained.

- 2026-10-03 00:52 UTC V1 resumed with capacity available (4% five-hour,
  1% weekly). Pending Blackjack hand-value checks PASS: natural, multiple
  aces, ace demotion and bust; combined Chess/Sudoku checks PASS, exit 0.
  Prior simulator compile PASS (4.80s). Runtime log:
  firmware-builds/logs/2026-10-03-v1-blackjack-runtime.log.
  Simulator-only test access; no shipping gameplay changes. Payouts, controls,
  device behavior and remaining V1 resource/workflow coverage stay unverified.

- 2026-10-03 05:53 UTC V1 Tetris: production logic checks PASS for 28
  four-cell rotations, spawn/boundary/occupied-cell collision, 1–4 adjacent
  line compaction, four-line score/level transition, speed floor and blocked
  spawn. Combined Sudoku/Chess/Blackjack regression run PASS, exit 0.
  Simulator build PASS; logs: firmware-builds/logs/2026-10-03-v1-tetris-{build,runtime}.log.
  Only simulator test access changed; physical controls/rendering and remaining
  V1 workflow/resource checks remain open. Initial usage 5% five-hour/2% weekly.

- 2026-10-05 06:03 UTC V1 Minesweeper: 96 seeded boards across all three
  difficulties PASS mine counts, first-reveal neighborhood safety, adjacent
  numbers, flood-fill mine exclusion and safe-cell win detection. Full empty
  board flood, flagged-cell protection and invalid coordinates PASS. Combined
  Sudoku/Chess/Tetris/Blackjack regression PASS; simulator build PASS.
  Logs: firmware-builds/logs/2026-10-05-v1-minesweeper-{build,runtime}.log.
  Simulator-only test access; no production behavior changes. Physical button
  timing/rendering and remaining V1 workflows/resources remain unverified.
  Initial usage 7% five-hour/4% weekly; no overlapping active repo task observed.

- 2026-10-05 11:04 UTC V1 Maze: 48 seeded boards across all sizes (through
  40x60) PASS visited-cell coverage, reciprocal/outer walls, tree edge count,
  solver completion, bounded adjacent wall-respecting paths and endpoints.
  Fully blocked exit correctly returns no path. Simulator compile and combined
  six-game logic regression PASS. Logs: firmware-builds/logs/2026-10-05-v1-maze-{build,runtime}.log.
  Simulator-only access; hardware input/rendering, runtime peaks and remaining
  V1 workflows stay open. Initial usage 7% five-hour/6% weekly.

- 2026-10-05 16:05 UTC V1 Snake: movement, growth/score/tail retention,
  moving-tail allowance, wall/body collisions, final free food cell across 32
  seeds and full 1536-cell completion PASS. Simulator compile and combined
  seven-game logic run PASS. Logs: firmware-builds/logs/2026-10-05-v1-snake-{build,runtime}.log.
  Simulator-only access; physical inputs/refresh, runtime peaks and remaining
  V1 app workflows remain open. Initial usage 8% five-hour/9% weekly.

- 2026-10-05 21:05 UTC V1 static analysis: generated simulator compile database
  and ran clang-analyzer checks over 56 app translation units, all exit 0 after
  supplying macOS SDK/C++ include paths. NOT a clean pass: StegoNotes/HabitTracker
  list indexing and Maze zero-width findings require reachability triage;
  Flashcards has three dead stores. Repeated rand warning belongs to simulator
  Arduino stub. See verification/V1_APP_STATIC_2026-10-05.json for findings and
  command arguments; raw logs retained locally. Next: inspect state/index
  invariants before deciding fixes; no false-positive or confirmed-bug claim yet.
  Hardware-only analysis/resource/workflow gates remain open. Usage initially
  8% five-hour/11% weekly. No shipping code changed.

- 2026-10-06 02:06 UTC V1 analyzer triage: traced Stego/Habit list setters,
  validated file counts, deletion/add transitions and Maze size selection.
  No reachable state producing the reported bounds/zero-width warnings found;
  detailed source evidence added to V1_APP_STATIC_2026-10-05.json. Warnings
  retained, not suppressed. Flashcard dead stores are cosmetic and unchanged.
  This is manual reachability review, not hardware analysis or a clean-tool
  PASS. Next actionable V1: remaining app workflows/lifecycle and resource
  coverage. Initial usage 9% five-hour/14% weekly; unrelated work preserved.

- 2026-10-06 07:06 UTC V1 runner isolation: smoke/soak now clear inherited
  game-test settings; smoke also clears inherited soak/options. Two orchestration
  regression tests PASS, including preserved 50-cycle/600000-ms hold and rejection
  of exit-0 output lacking the soak marker. These mocked runner checks are NOT a
  firmware soak pass. Log: firmware-builds/logs/2026-10-06-v1-runner-isolation.log.
  Python-only change; no firmware rebuild needed. Remaining app lifecycle,
  resource and device validation stay open. Initial usage 10% five-hour/17% weekly.

- 2026-10-06 12:06 UTC V1 tools lifecycle checkpoint: added Barcode, Etch,
  Flashcards, Habits and Event Logger selectors. Simulator compile PASS and
  runner isolation tests PASS (2). Full 50-cycle/600000-ms holds launched in
  disposable filesystems, runner PID 36033, log firmware-builds/logs/2026-10-06-v1-tools-soaks.log;
  per-app logs under firmware-builds/logs/v1-tools-soaks-20261006/.
  IN PROGRESS, not passed: inspect final runner exits and SOAK RESULT markers
  next wakeup before rerunning; interrupted holds must not be counted.
  Only entry-screen lifecycle coverage, not file workflows or device peaks.
  Initial usage 11% five-hour/20% weekly; no overlapping active repo task found.

- 2026-10-06 17:07 UTC V1 utility soaks: all five completed with explicit
  PASS and exit 0, 50 cycles and full 600000-ms idle hold. Barcode, Etch,
  Flashcards, Habits and Event Logger returned to baseline after cycling;
  idle deltas +160 bytes except Habits +352, within harness slack. Machine-readable
  results/log hashes: verification/V1_TOOLS_SOAKS_2026-10-06.json. Prior in-progress
  checkpoint is now resolved. Entry screens only: no device-memory, storage
  workflow or zero-leak claim. Remaining V1 app workflows/resource coverage and
  hardware gates stay open. Initial usage 11% five-hour/23% weekly.

- 2026-10-06 22:07 UTC V1 Flashcards file workflow: production loader PASS
  CRLF/blank/final-line parsing, retained comma in answer, 32 cards with
  127-byte sides, score reset, ten invalid/missing/oversized input cases and
  retry after failure. Real simulator filesystem fixtures; no mocked parser.
  Simulator build and combined game/Flashcard runtime PASS, exit 0. Logs:
  firmware-builds/logs/2026-10-06-v1-flashcards-{build,runtime}.log.
  No shipping behavior changed. SD faults and device interactions remain open;
  no repeat of already-passed host suites. Initial usage 12% five-hour/26% weekly.

- 2026-10-07 03:09 UTC V1 Event Logger: real loader/appender PASS 55-record
  input retaining newest 50, append/reload ordering, comma-containing note,
  torn/overflow/negative/empty/CRLF/NUL record rejection, corrupt-file append
  refusal with byte-for-byte preservation, and uint32 maximum timestamp.
  Simulator compile and combined regression PASS. Logs:
  firmware-builds/logs/2026-10-07-v1-event-{build,runtime}.log.
  Native disposable fixtures only; physical SD faults/power loss and UI remain
  unverified. No shipping behavior change. Initial usage 12% five-hour/29% weekly.

- 2026-10-07 C1 first bot increment: capture/promotion/exposure heuristic plus
  small positional bonuses, equal-score random ties. No new heap/persistent
  storage; no multi-ply search claim. Tactical scoring/restoration tests and
  combined simulator regression PASS. C3 build PASS (171.43s), 6,547,312 bytes,
  6,288 OTA bytes spare; unchanged partitions. Logs: 2026-10-07-c1-bot-*.log
  under firmware-builds/logs. Device latency/stack and full rules remain open.
  Next: castling/en passant state and legality, promotion choice/draw handling,
  then deeper bounded search. Usage start 23%/4%, checkpoint 60%/9%.

- 2026-10-07 13:10 UTC C1 en passant implemented: target expires after one
  move, captured pawn participates in king-safety simulation, bot scoring
  restores target/pawn. Simulator tests PASS both-color availability, expiry,
  capture, exposed king and scoring restoration; combined regression PASS.
  C3 PASS 28.64s, image 6,547,728 bytes / 5,872 spare, partitions unchanged.
  Logs: firmware-builds/logs/2026-10-07-c1-ep-{sim,runtime,c3}.log.
  Next: castling, promotion choice, draw rules and deeper bounded search.
  Hardware play/stack/timing still pending. Initial usage 15% five-hour/12% weekly.

- 2026-10-07 18:10 UTC C1 castling prerequisite: fixed pawn attack detection
  on empty squares (diagonals yes, forward no). Both-color/turn-restoration
  tests and combined simulator regression PASS. C3 PASS 26.10s, image
  6,547,824 bytes / 5,776 spare. Logs: firmware-builds/logs/2026-10-07-c1-pawn-*.log.
  Castling implementation still next; no castling PASS claimed. No new heap or
  persistent fields. Initial usage 0% five-hour/19% weekly; hardware unverified.

- 2026-10-07 23:11 UTC C1 castling implemented for both colors/sides with
  permanent move/capture rights, lane clearance and king transit/destination
  safety. Simulation/bot evaluation restores rook and rights. Focused tests
  include rook capture/replacement and moved-returned pieces; combined simulator
  PASS. C3 PASS 26.09s, image 6,548,688 bytes / 4,912 spare. Logs:
  firmware-builds/logs/2026-10-07-c1-castle-{sim,runtime,c3}.log.
  No new heap; one-byte rights field. Device play/latency/stack unverified.
  Next C1: promotion choice, draws and deeper bounded search. Initial usage 17%/24%.

- 2026-10-09 04:45 UTC resumed interrupted C1 material-draw batch. Previous
  builds had no final result; removed /tmp build copy recreated. Simulator
  PASS 117.53s and combined runtime PASS; fresh C3 PASS 338.13s. Image
  6,548,864 bytes / 4,736 OTA spare. Logs: firmware-builds/logs/2026-10-09-c1-material-*.log.
  Conservative draws now cover bare kings, lone minor, same-color bishops;
  tests reject two-knight/opposite-bishop/pawn positions and verify game-over.
  No new heap/history buffer. Promotion choice, repetition/move counts and
  deeper search remain pending; device validation open. Usage initially 18%/38%.

- 2026-10-09 09:46 UTC C1 human promotion picker: Q/R/B/N before turn
  completion, mapped directional selection, Back cancels to target selection.
  Redraw only on change; bot retains queen promotion. Both-color four-piece
  completion tests and combined simulator regression PASS. C3 PASS 236.38s,
  image 6,549,520 bytes / 4,080 spare. Logs: firmware-builds/logs/2026-10-09-c1-promotion-*.log.
  No new heap; device picker interaction unverified. Repetition/move-count
  draws and deeper bounded search remain. Initial usage 18% five-hour/47% weekly.

- 2026-10-09 14:47 UTC C1 automatic 75-move draw implemented with saturating
  150-halfmove counter, pawn/capture reset and mate precedence. Bot probes
  restore counter. Focused/combined simulator checks PASS, C3 PASS 171.42s,
  image 6,549,616 bytes / 3,984 spare. Logs: firmware-builds/logs/2026-10-09-c1-75-*.log.
  No new heap/history buffer. Repetition, 50-move claims and deeper search
  remain pending; device validation open. Initial usage 19% five-hour/56% weekly.

- 2026-10-09 C1 current-position human 50-move claims: hold Confirm for
  500 ms in piece selection after 100 quiet half-moves; eligible prompt shown.
  Premature, target-selection, bot-turn and finished-game claims rejected.
  Simulator build (68.66s) and combined production regression PASS. C3 build
  PASS (163.79s), 6,550,048 bytes / 3,552 OTA bytes spare; partitions unchanged.
  Logs: firmware-builds/logs/2026-10-09-c1-50-{sim,runtime,c3}.log.
  No new allocation or persistent field. Hardware input remains unverified;
  intended-move/bot claims, repetition and deeper search remain pending.
  Usage start 25% five-hour/65% weekly; boundary 35%/66%, no actual limit.

- 2026-10-10 C1 repetition draws: exact 34-byte positions include side,
  castling rights and legal-only en passant. Threefold human claims and
  automatic fivefold implemented; irreversible moves reset bounded history.
  Focused knight-cycle/identity/pinned-en-passant tests and combined simulator
  regression PASS; simulator build 58.60s. C3 PASS 148.95s, 6,551,216 bytes,
  2,384 OTA bytes spare; no partition changes. Compiled ChessActivity object
  measured from C3 DWARF: 5,712 bytes (history array 5,134); no move-loop heap.
  Logs: firmware-builds/logs/2026-10-10-c1-repeat-{sim,runtime,c3}.log.
  Hardware play/heap/stack unverified; intended-move and bot claims and deeper
  search remain. Usage 5%/68% at start, 19%/70% at boundary; no actual limit.

- 2026-10-10 C1 capped two-ply bot: opponent reply evaluation, explicit
  mate/stalemate scoring, one root candidate per loop for input cancellation.
  Caps: 128 roots, 128 pseudo/64 legal replies per root, two-second deadline
  checked between roots (not a hard device latency guarantee). Board restored
  at every yield; no per-node allocation. Native tests PASS hanging-queen
  tactic, mate/stalemate, bounds and yield restoration; combined regression
  PASS. Initial tactical fixture had a competing promotion threat; corrected
  to isolate the intended hanging-piece case. Simulator final build 4.66s;
  C3 PASS 23.34s, 6,551,840 bytes / 1,760 OTA bytes spare. C3 activity object
  5,736 bytes (+24). Logs: firmware-builds/logs/2026-10-10-c1-search-*.log.
  Device stack/latency/strength unverified. Intended-move and bot draw claims
  remain. Usage start 0%/71%, boundary 19%/74%; no actual rate limit.

- 2026-10-10 C1 intended-move and bot claims: held Confirm on a legal quiet
  target probes then restores board/turn/rights/en-passant/counter/history;
  successful claim leaves the move unplayed. Rejected long claims do not move.
  Bot accepts eligible current-position claims before search (fixed policy).
  Focused intended 50-move/threefold, pawn/invalid rejection, restoration and
  bot-claim tests plus combined regression PASS. Simulator build 6.04s; C3
  PASS 24.24s, 6,552,304 bytes / 1,296 OTA spare; partitions unchanged.
  Logs: firmware-builds/logs/2026-10-10-c1-claims-{sim,runtime,c3}.log.
  No new activity fields/heap; probe arrays total 98 stack bytes. Device input,
  heap/stack/latency remain unverified. C1 planned source increments complete;
  V1 resumes with Chess/resource validation. Flash reserve gate remains open.
  Usage start 30%/76%; natural five-hour reset observed, checkpoint 9%/77%.

- 2026-10-10 V1 Chess validation: 768 generated-coordinate fixtures, complete
  search-yield state, deadline/node exits and history-capacity/new-game tests
  PASS; combined simulator regression PASS (build 22.41s). Existing C3 image
  unchanged. Full 50-cycle/600000-ms entry-screen soak PASS, exit 0; cycle
  heap delta 0, idle +160 bytes within 4096 slack. Logs: firmware-builds/logs/
  2026-10-10-v1-chess-{bounds-build,bounds-runtime,static,budget,budget-tests}.log
  and 2026-10-10-v1-chess-soak/chess.log.
  Resource evidence: V1_CHESS_RESOURCES_2026-10-10.json, C3 object 5736 bytes;
  representative nested Chess frames sum 1424 bytes, not a whole-task peak.
  Added measured Chess object to declared RAM manifest; model and 10 self-tests
  PASS. Analyzer completed with rand-stub and board-index warnings; coordinate
  producer review plus fixtures establish no reachable bad index, not a clean
  analyzer pass. Device heap/stack/input and flash reserve gates stay open.
  Automation updated to V1 and current 1296-byte OTA headroom, cadence retained.
  Usage start 21%/79%; natural window reset observed; checkpoint 49%/87%.

- 2026-10-21 V1 Habit Tracker: production loader/saver tests PASS empty
  storage, ten-habit round trip, alternating/newest slot, eight malformed
  record cases with valid-checksum field validation, truncated newest fallback,
  both-corrupt edit blocking with byte preservation, and generation exhaustion.
  Simulator build PASS 6.69s; combined production regression PASS, exit 0.
  Logs: firmware-builds/logs/2026-10-21-v1-habits-{build,runtime}.log.
  Simulator-only friend/tests and runner marker; no shipping behavior change
  or C3 rebuild required. Native disposable filesystem, not SD power-loss,
  sync/close fault injection or device-input validation. Usage start 4%/1%.

- 2026-10-21 V1 Transit saved-stop validation: production loader PASS empty
  storage, sparse 0/7/31 slot mapping, 31-character names/five BSSIDs, full
  32-stop capacity and ignored slot 32. Ten malformed cases cover magic,
  name termination/characters, count bounds, zero/multicast/duplicate BSSIDs
  and checksum; corrupt files preserved byte-for-byte. Truncation rejected,
  repaired fixture reload PASS. Simulator build 5.14s and combined regression
  PASS, exit 0. Logs: firmware-builds/logs/2026-10-21-v1-transit-{build,runtime}.log.
  Simulator-only access/fixtures; no radio calls or shipping behavior changes,
  so no C3 rebuild. Scan matching, device SD/input and radio lifecycle remain
  unverified. Initial usage 1% five-hour/3% weekly.

- 2026-10-21 V1 Casino persistence: production loader/saver PASS empty/default
  state, alternating/newest generation, zero/max credits, all 50 collection
  bits, six invalid/truncated newest-slot fallbacks, both-corrupt write blocking
  with byte preservation, and UINT32_MAX generation refusal. Simulator build
  PASS 4.56s; combined regression PASS, exit 0. Logs:
  firmware-builds/logs/2026-10-21-v1-casino-save-{build,runtime}.log.
  Simulator tests/runner only; no shipping behavior change or C3 rebuild.
  Physical SD faults/power loss, explicit-save UI and broader casino gameplay
  remain unverified. Usage start 2%/5%, checkpoint 14%/7%; no actual limit.

- 2026-10-21 V1 Casino gameplay: production checks PASS 64 seeded deck
  multiplicity/reshuffle cases, unaffordable wager no-op, 256 seeded coin and
  straight-roulette settlements (all 37 outcomes), HighLow equality/loss,
  capped cashout, five held-reel/double payouts, fruit/free-spin accounting,
  and 64 five-pull collection bounds/refunds/guaranteed-rare cases plus rejected
  purchase. Simulator build PASS 23.96s, combined regression PASS exit 0.
  Logs: firmware-builds/logs/2026-10-21-v1-casino-play-{build,runtime}.log.
  Tests/runner only; no shipping behavior change or C3 rebuild. Device input,
  other roulette wager types, Blackjack settlement and statistical fairness
  are not established by these checks. Usage start 2%/8%, checkpoint 14%/10%.

- 2026-10-23 V1 Casino settlement: ten production Blackjack fixtures PASS
  natural/push/loss/bust, dealer draw and soft-17 stand rules; odd-credit
  natural payout rounding and credit cap PASS. Nine roulette outside/dozen
  wagers each cover all 37 pockets with explicit winning-pocket fixtures.
  Simulator build PASS 5.94s; combined regression PASS exit 0. Logs:
  firmware-builds/logs/2026-10-23-v1-casino-settle-{build,runtime}.log.
  Simulator-only tests; firmware unchanged, no C3 rebuild. Device input,
  physical SD faults and statistical fairness remain unverified. On X4,
  verify Tools → Casino → Blackjack/roulette wager, result and return flows;
  no cache reset needed. Continue remaining V1 app workflows/resource coverage.
  Usage checkpoint 13% five-hour/2% weekly; no actual limit observed.

- 2026-10-23 V1 Flashcards directory scanner: production checks PASS filtering
  non-CSV/uppercase/empty-stem/64-byte names and CSV-named directories, unique
  discovered entries, 16-deck capacity and clearing the limit after removal.
  Simulator build PASS 4.92s; combined regression PASS exit 0. Logs:
  firmware-builds/logs/2026-10-23-v1-flash-scan-{build,runtime}.log.
  Test-only changes; no firmware expansion or C3 rebuild. The 512-entry work
  limit, I/O fault injection and physical SD/input remain unverified. On X4,
  check Tools → Flashcards with more than 16 decks, remove extras and reopen;
  expect the limit notice to clear. No cache reset needed. V1 remains active.
  Usage initially 1% five-hour/3% weekly; included usage available.

- 2026-10-28 V1 Flashcards scan boundaries: missing directory clears stale
  count/error/limit state; regular file at directory path is rejected; empty,
  511-, 512- and 513-ignored-file directories report expected limit state.
  Restored valid directory reload PASS. Simulator build PASS 5.78s; combined
  production regression PASS exit 0. Logs: firmware-builds/logs/
  2026-10-28-v1-flash-boundary-{build,runtime}.log. Tests only, firmware unchanged.
  Boundary fixtures verify reported limit behavior, not instrumented I/O counts.
  Physical SD errors and interactive review remain open. Device check: Tools →
  Flashcards with an empty folder and 512 non-CSV files; expect empty state and
  limit notice respectively. No cache reset. Usage 8%/1% → 13%/2%.

- 2026-10-29 V1 Event Logger bounds: exact 64-KiB log loads; full-file append
  rejection preserves every byte; oversized log rejects with no retained entries.
  127-byte note round trip, 128-byte/newline rejection and reload recovery PASS.
  Simulator build PASS 4.76s; combined production regression PASS exit 0.
  Logs: firmware-builds/logs/2026-10-29-v1-event-bounds-{build,runtime}.log.
  Tests only; firmware unchanged. Physical SD write/sync/close failures and
  keyboard/input remain unverified. On X4, Tools → Event Logger: submit a
  maximum-length note, reopen and verify it; a full log must report an error
  without losing existing notes. No cache reset. Usage 11%/10% → 18%/11%.

- 2026-10-29 V1 RAM manifest coverage: added missing Casino (392-byte object)
  and Transit (3180-byte object) from existing C3 DWARF evidence. Fixed buffers
  are in-object; shared HAL/keyboard/SDK allowances remain explicitly estimated
  (1024/24576 bytes), not measured peaks. Updated stale flash snapshot to 1296
  spare bytes. Budget model PASS and all 10 gate self-tests PASS; logs:
  firmware-builds/logs/2026-10-29-v1-budget-{coverage,selftests}.log.
  Manifest-only change; no compile required. Remaining app coverage and device
  memory/recovery gates remain open. On X4 measure free/largest heap and stack
  while saving Casino and enrolling/scanning Transit, including repeated exits.
  No cache reset. Initial usage 35% five-hour/14% weekly; included usage available.

- 2026-11-01 V1 Game of Life: all 512 local 3x3 masks at an interior
  position and wrapped corner PASS (1024 fixtures), including population,
  generation and ping-pong buffer identity checks. Existing rules helper now
  runs in the combined production harness. Simulator build PASS 11.26s;
  post-build combined regression PASS exit 0 with explicit 1024-fixture marker.
  Logs: firmware-builds/logs/2026-11-01-v1-life-{build,runtime}.log.
  Simulator-only change, firmware unchanged. Physical input/rendering remain
  unverified: on X4 open Tools → Game of Life, step/restart/exit and check
  generation resets and display updates. No cache reset. Usage initially 8%/17%.

- 2026-11-01 V1 Dice Roller: 2688 seeded fixtures across seven die types
  and one-to-six dice PASS bounds, count, sum/reset, untouched unused slots
  and repeat-roll totals. Simulator build PASS 4.68s, combined production
  regression PASS exit 0. Logs: firmware-builds/logs/
  2026-11-01-v1-dice-{build,runtime}.log. Simulator-only friend/test/runner;
  no firmware behavior change or C3 rebuild. Statistical fairness and physical
  input/animation remain unverified. On X4, Tools → Dice Roller: select each
  die type, roll six dice, then one; verify displayed sum and return navigation.
  No cache reset. Usage 23%/19% → 33%/21%; V1 remains active.

- 2026-11-01 V1 runner integrity: require Game of Life's 1024-fixture marker
  alongside all other suites; report missing suites explicitly. Previously an
  older binary without that suite could satisfy the runner's marker checks.
  Four runner self-tests PASS, including omission of each of 16 required
  markers and nonzero exits despite complete output. Updated runner passes
  against current simulator, exit 0; log firmware-builds/logs/
  2026-11-01-v1-runner-runtime.log. No C++ changes or rebuild needed.
  This verifies required output, not binary/source freshness; build completion
  must still precede execution. Firmware/device gates unchanged. Initial usage
  2% five-hour/22% weekly. Remaining V1 app workflows/resources stay active.

- 2026-11-01 V1 visual-app RAM coverage: added Matrix Rain (3628 bytes) and
  Voronoi (6576 bytes) from recorded C3 DWARF object evidence. Their fixed
  grids/points reside inside the activity; no extra app-owned heap buffers.
  Zero extra heap is explicitly not a measured whole-screen/shared UI peak.
  Budget model and all 10 self-tests PASS. Logs: firmware-builds/logs/
  2026-11-01-v1-visual-{budgets,budget-tests}.log. Manifest-only, no rebuild.
  On X4, measure free/largest heap and stack while changing Matrix density/
  speed and Voronoi point count, including exits. No cache reset. Device and
  remaining resource/functional validation stay open. Usage initially 12%/24%.

- 2026-11-01 V1 Voronoi: 64 seeded fixtures across all selectable point
  counts PASS point/cache dimensions, nearest-point indices/distances/tie order,
  and untouched inactive cache cells. Current simulator geometry only; orientation
  and physical rendering/input remain unverified. Simulator build PASS 4.77s,
  combined regression and four runner self-tests PASS; new marker required.
  Logs: firmware-builds/logs/2026-11-01-v1-voronoi-{build,runtime}.log.
  Simulator-only access/tests; firmware unchanged. X4: open Tools → Voronoi,
  vary 5–40 points, regenerate and exit; check boundaries and responsiveness.
  No cache reset. Usage initially 0% five-hour/26% weekly; V1 remains active.

- 2026-11-02 V1 Matrix Rain: 6144 production frame updates across eight
  seeds/three densities PASS grid/drop bounds, alphabet, inactive grid bytes
  and counters; explicit slow-drop cadence and offscreen retirement PASS.
  Simulator build PASS 4.65s, combined regression and four runner self-tests
  PASS. Logs: firmware-builds/logs/2026-11-02-v1-matrix-{build,runtime}.log.
  Simulator-only access/tests; firmware unchanged. Current simulator geometry,
  not orientation/display or wall-clock scheduling validation. X4: Tools →
  Matrix Rain, vary speed/density, pause and exit; verify responsive controls
  and bounded display area. No cache reset. Usage initially 16%/28%.

- 2026-11-02 V1 visual orientation coverage: Matrix Rain and Voronoi production
  fixtures PASS in all four renderer orientations (24576 frame updates and
  256 Voronoi generations total). Original orientation restored before other
  suites; dedicated completion marker required. Simulator build PASS 5.73s,
  combined regression and four runner self-tests PASS. Logs:
  firmware-builds/logs/2026-11-02-v1-orientations-{build,runtime}.log.
  Simulator-only change, no firmware expansion. These check computed grids,
  not rendered pixels/touch or physical bezel alignment. X4: open both apps
  in each orientation, inspect borders/controls and exit. No cache reset.
  Initial usage 0% five-hour/30% weekly; remaining V1/device gates stay open.

- 2026-11-02 V1 Etch export: production saves for 160x240 and 240x160
  canvases PASS independent Python checks of BMP signature/size/offset/DIB,
  planes/depth/compression/palette, bottom-up bit ordering, exact pixels and
  zero row padding. Two distinct files required; invalid pixel coordinates
  ignored. Simulator build PASS 5.59s, combined regression and four runner
  self-tests PASS. Logs: firmware-builds/logs/2026-11-02-v1-etch-{build,runtime}.log.
  Simulator-only changes; firmware unchanged. Physical SD failures, filename
  collision exhaustion and input remain unverified. X4: draw/save in portrait
  and landscape, open BMPs on computer and verify orientation. No cache reset.
  Initial usage 18%/33%; V1/device gates remain open.

- 2026-11-02 V1 Etch save recovery: regular-file obstruction at drawings
  directory reports Failed and preserves blocker bytes; restored directory
  permits subsequent Saved result. Independent BMP checks confirm both prior
  and subsequent exports remain correct. Simulator build PASS 5.57s, combined
  regression and four runner self-tests PASS. Logs: firmware-builds/logs/
  2026-11-02-v1-etch-recovery-{build,runtime}.log. Tests only, firmware unchanged.
  Native path failure only, not SD write/sync/close fault injection. On X4,
  verify failed-save indication with an unavailable destination, then retry
  after restoring storage; preserve existing drawings. No cache reset.
  Initial usage 2%/36%; remaining V1 and hardware gates stay open.

- 2026-11-02 V1 BMP validator: extracted exact-fixture checker and added
  independent fixed-offset portrait/landscape fixtures. Header/palette/pixel
  mutations, nonzero padding, truncation and extra bytes all rejected; valid
  exports accepted. Seven runner self-tests PASS; current simulator integration
  PASS exit 0, log firmware-builds/logs/2026-11-02-v1-bmp-validator-runtime.log.
  Python-only change; no compile or firmware change. This validates the test
  oracle, not arbitrary BMP compatibility or physical SD behavior. Remaining
  V1/device gates unchanged. Initial usage 2% five-hour/38% weekly.

- 2026-11-03 V1 flash-gate boundaries: exact 256-KiB reserve passes strict
  mode; one byte below fails. Missing, empty and data-only partition tables
  fail closed. Both test methods PASS (ten table/image scenarios including
  prior cases), log firmware-builds/logs/2026-11-03-v1-flash-gate.log.
  Test-only; no compile, partition or firmware change. Current 1296-byte spare
  image still fails the reserve requirement; these fixtures do not clear it.
  No hardware action needed for this tooling check. Initial usage 2%/42%;
  remaining V1 and hardware/product gates stay open.

- 2026-11-03 V1 Tetris compaction: all 190 pairs of full rows PASS,
  including separated rows and top/bottom boundaries. Unique partial-row
  patterns verify survivor order, empty vacated rows and repeat-clear stability.
  Simulator build PASS 5.715s; combined regression and seven runner self-tests
  PASS. Logs: firmware-builds/logs/2026-11-03-v1-tetris-pairs-{build,runtime}.log.
  Simulator-only test change; shipping firmware and its reserve gap unchanged.
  X4: play Tetris, clear separated lines, verify remaining blocks fall in order
  and continue playing; physical buttons/rendering remain unverified. No cache
  reset. Usage initial 0%/44%, checkpoint 12%/46%; remaining V1/device gates open.

- 2026-11-03 V1 Tetris scoring: 50 fixtures PASS for zero through four
  cleared lines at levels 1/2/9/10/100, with progress at zero and nine lines
  into each level. Checks accumulated score uses the pre-clear multiplier,
  level thresholds, next-piece spawn and exact surviving I-piece cells.
  Simulator build PASS 5.582s and combined regression PASS exit 0. Logs:
  firmware-builds/logs/2026-11-03-v1-tetris-scores-{build,runtime}.log.
  Test-only; firmware/reserve gap unchanged. X4: clear lines across a level
  boundary, verify score and continued play; buttons/rendering still need
  device validation. No cache reset. Usage 17%/47% initially, 19%/47% at
  checkpoint. V1 and hardware/product gates remain open.

- 2026-11-03 V1 Snake capacity: final-food growth through production step()
  PASS on 3x3, 3x48, 32x3 and maximum 32x48 boards. Checks completion state,
  length, score, coverage of every cell and an untouched sentinel immediately
  beyond each board capacity. Simulator build PASS 5.552s; combined regression
  PASS exit 0. Logs: firmware-builds/logs/2026-11-03-v1-snake-capacity-{build,runtime}.log.
  Extra sentinel is native-test-only; shipping memory/image unchanged. Device
  controls/rendering remain unverified: on X4 play Snake, check growth/score
  and game-over restart; no cache reset. Usage 4%/48% initially, 7%/49% at
  checkpoint. Remaining V1, reserve and hardware/product gates stay open.

- 2026-11-04 V1 Maze capacity: a synthetic 40x60 serpentine corridor
  PASS fills the BFS queue and reconstructed path to 2400 entries, verifies
  every path cell in order and completes incremental tracing at exact capacity.
  Simulator build PASS 5.573s; combined regression PASS exit 0. Logs:
  firmware-builds/logs/2026-11-04-v1-maze-capacity-{build,runtime}.log.
  Test-only; shipping firmware unchanged. Synthetic exit is bottom-left to
  exercise the full path; this is not a generated-board or physical UI result.
  X4: open largest Maze, solve and check tracing completes and controls respond;
  no cache reset. Usage 1%/49% initially, 5%/50% at checkpoint. V1, firmware
  reserve and hardware/product gates remain open.

- 2026-11-04 V1 Maze restart: four moved-player starts on the capacity
  corridor PASS, including already at exit. Verifies prior path state resets,
  exact remaining path order/length and tracing completion using reused storage.
  Simulator build PASS 5.496s; combined regression PASS exit 0. Logs:
  firmware-builds/logs/2026-11-04-v1-maze-restart-{build,runtime}.log.
  Test-only; firmware unchanged. X4: move partway through Maze, invoke solve,
  verify trace starts at player and ends at exit; device input/rendering remain
  unverified. No cache reset. Usage 2%/51% initially, 5%/51% at checkpoint.
  Remaining V1, reserve and hardware/product gates stay open.

- 2026-11-04 V1 Minesweeper flags: 96 boards across three difficulties
  PASS preservation of flags set before mine placement, no premature reveal,
  and reveal-all preservation of cell values/flags. Simulator build PASS
  5.532s; combined regression PASS exit 0. Logs: firmware-builds/logs/
  2026-11-04-v1-mine-flags-{build,runtime}.log. Test-only; firmware unchanged.
  X4: flag cells before first reveal, reveal another cell, check flags remain;
  lose a game and inspect board reveal. Device input/rendering unverified;
  no cache reset. Usage 2%/52% initially, 7%/53% at checkpoint. Remaining V1,
  firmware reserve and hardware/product gates remain open.

- 2026-11-04 V1 Sudoku isolation: player board remains byte-identical
  through every unfinished/failed solver step across existing fixtures. A new
  single-cell solve discards stale scratch/index state and restores the exact
  known solution. Simulator build PASS 5.557s; combined regression PASS exit 0.
  Logs: firmware-builds/logs/2026-11-04-v1-sudoku-isolation-{build,runtime}.log.
  Test-only; shipping firmware unchanged. X4: start auto-solve, press Back
  while solving, verify entries preserved, then solve again. Physical cancel
  input/latency remains unverified; no cache reset. Usage 11%/53% initially,
  16%/54% at checkpoint. V1, reserve and hardware/product gates remain open.

- 2026-11-04 V1 Chess opening replies: each of 20 legal initial moves
  leaves 20 legal black replies (400 total) after production move execution
  and explicit turn switch. Simulator build PASS 5.550s; combined regression
  PASS exit 0. Logs: firmware-builds/logs/2026-11-04-v1-chess-replies-{build,runtime}.log.
  Test-only; shipping firmware unchanged. This is opening move-generation
  coverage, not full-game/perft-depth or device proof. X4: play pawn and knight
  openings in two-player mode and verify black selection/highlights; no cache
  reset. Usage 2%/55% initially, 7%/56% at checkpoint. Remaining V1, firmware
  reserve and hardware/product gates remain open.

- 2026-11-05 V1 Chess complete games: two short mating sequences (black
  and white wins, 11 plies total) PASS legal-move checks, human move completion,
  turn switches, selection clearing, no bot activation and exact terminal move.
  Both end in check with no legal reply and translated mate message. Simulator
  build PASS 5.536s; combined regression PASS exit 0. Logs: firmware-builds/logs/
  2026-11-05-v1-chess-games-{build,runtime}.log. Test-only; firmware unchanged.
  X4 two-player verification: f3 e5 g4 Qh4#, then new game e4 e5 Bc4 Nc6 Qh5
  Nf6 Qxf7#; verify terminal message and turn display. Physical input/rendering
  unverified; no cache reset. Usage 1%/0% initially, 6%/1% at checkpoint.
  Remaining V1, firmware reserve and hardware/product gates stay open.

- 2026-11-05 V1 Chess fivefold game: 16 legal knight plies through human
  move completion PASS exact turn/history/quiet-count updates, continued play
  at third/fourth occurrence and automatic draw at fifth. Simulator build PASS
  23.281s; combined regression PASS exit 0. Logs: firmware-builds/logs/
  2026-11-05-v1-chess-fivefold-{build,runtime}.log. Test-only; firmware unchanged.
  X4: repeat Nf3 Nf6 Ng1 Ng8 four times in two-player mode; verify optional
  claim at third occurrence and automatic draw at fifth. Physical controls/
  rendering remain unverified; no cache reset. Usage 2%/2% initially, 9%/3%
  at checkpoint. V1, firmware reserve and hardware/product gates remain open.

- 2026-11-07 V1 Chess threefold claim: repository access restored. Eight
  knight plies through human move completion enable a successful draw claim;
  exact encoded position, history count, quiet count and turn remain unchanged,
  and a duplicate claim is rejected. Shared fivefold fixture still passes.
  Simulator build PASS 4.883s; combined regression PASS exit 0. Logs:
  firmware-builds/logs/2026-11-07-v1-chess-claim-{build,runtime}.log.
  Test-only; firmware unchanged. X4: repeat Nf3 Nf6 Ng1 Ng8 twice, claim draw,
  check terminal message and unchanged pieces. Physical controls/rendering
  unverified; no cache reset. Usage 12%/8% initially, 19%/9% at checkpoint.
  Remaining V1, firmware reserve and hardware/product gates stay open.

- 2026-11-07 V1 Chess history reset: after twelve human knight plies
  produce four occurrences, legal e4 resets quiet count and history to the
  exact current position, changes turn and rejects the obsolete draw claim.
  Simulator build PASS 4.517s; combined regression PASS exit 0. Logs:
  firmware-builds/logs/2026-11-07-v1-chess-history-{build,runtime}.log.
  Test-only; firmware unchanged. X4: repeat Nf3 Nf6 Ng1 Ng8 three times,
  play e4, verify claim is no longer available and black can continue. Physical
  input/rendering unverified; no cache reset. Usage 3%/10% initially, 9%/11%
  at checkpoint. Remaining V1, reserve and hardware/product gates stay open.

- 2026-11-08 V1 Chess castling game: e4 e5 Nf3 Nf6 Bc4 Bc5 O-O O-O
  PASS through legal-move selection/human completion, both king/rook endpoints,
  vacated home squares, revoked rights, quiet counter and continued turns.
  Simulator build PASS 4.615s; combined regression PASS exit 0. Logs:
  firmware-builds/logs/2026-11-08-v1-chess-castle-{build,runtime}.log.
  Test-only; shipping firmware unchanged. X4: replay that sequence in two-player
  mode and inspect king/rook motion and next turn. Physical input/rendering
  unverified; no cache reset. Usage 16%/12% initially, 22%/13% at checkpoint.
  Remaining V1, firmware reserve and hardware/product gates remain open.

- 2026-11-08 V1 Chess en passant game: e4 a6 e5 d5 exd6 PASS through
  legal selection/human completion, captured-pawn removal, vacated source,
  next turn, quiet/history reset and cleared en passant target. Simulator
  build PASS 4.508s; combined regression PASS exit 0. Logs: firmware-builds/logs/
  2026-11-08-v1-chess-ep-{build,runtime}.log. Test-only; firmware unchanged.
  X4: replay sequence in two-player mode, verify d5 pawn disappears and white
  pawn lands on d6. Physical input/rendering unverified; no cache reset.
  Usage 4%/14% initially, 11%/15% at checkpoint. Remaining V1, firmware reserve
  and hardware/product gates remain open.

- 2026-11-08 V1 Black en passant: g3 e5 a3 e4 d4 exd3 PASS legal
  selection, human completion, opposite-direction capture, cleared target and
  turn/history updates. Shared white fixture also passes. Simulator build PASS
  4.515s; combined regression PASS exit 0. Logs: firmware-builds/logs/
  2026-11-08-v1-chess-black-ep-{build,runtime}.log. Test-only; firmware unchanged.
  X4: replay sequence, verify white d4 pawn disappears and black pawn lands
  on d3, with White to move. Physical input/rendering unverified; no cache
  reset. Usage 2%/16% initially, 8%/17% at checkpoint. Remaining V1, reserve
  and hardware/product gates remain open.

- 2026-11-08 V1 en passant expiry: both colors decline a legal capture
  with Nf3/Nf6, then receive the turn again. Target clears immediately, old
  capture is absent from legal moves, both pawns stay put and play continues.
  Simulator build PASS 5.502s; combined regression PASS exit 0. Logs:
  firmware-builds/logs/2026-11-08-v1-chess-ep-expiry-{build,runtime}.log.
  Test-only; firmware unchanged. X4: set up either recorded en passant game,
  play the two knight waiting moves instead of capturing, verify old diagonal
  capture is unavailable. Physical controls/rendering unverified; no cache
  reset. Usage 16%/19% initially, 22%/20% at checkpoint. Remaining V1, reserve
  and hardware/product gates stay open.

- 2026-11-09 V1 diagnostics resource coverage: added ScreenDecoy (236 bytes)
  and TaskManager (312 bytes) from the recorded 2026-10-01 C3 DWARF inventory.
  App source review finds no extra owned heap buffers; TaskManager uses a
  112-byte local formatting buffer. Shared UI/HAL peaks remain unmeasured.
  Budget model and all ten self-tests PASS; logs: firmware-builds/logs/
  2026-11-09-v1-diagnostics-budget{,-tests}.log. Manifest/docs only, no build or
  firmware change. Corrected stale Snake/Chess ledger summaries against recorded
  evidence. Next V1: remaining non-game resource entries and app lifecycle/UI
  coverage; do not extend passed Chess variants without a specific gap.
  X4: cycle Task Manager pages and Screen Decoy select/preview/active/exit while
  observing free/largest heap; physical resource peaks remain unverified.
  No cache reset. Initial usage 2%/21%. Reserve/hardware/product gates stay open.

- 2026-11-09 V1 Vault Delete resource entry: added measured 248-byte C3
  object from 2026-10-01 DWARF inventory. Source uses const exact filenames,
  no extra app-owned heap buffers and a 96-byte local result buffer; shared
  SD/UI peaks unmeasured. Budget model and ten self-tests PASS. Logs:
  firmware-builds/logs/2026-11-09-v1-vault-delete-budget{,-tests}.log.
  Manifest/docs only; no compile, firmware change or deletion operation run.
  X4: inspect Review/Armed/cancel and heap behavior using disposable test data;
  physical SD/error behavior and confirmed deletion remain unverified. No
  cache reset. Initial usage 18%/23%. V1, reserve and recovery/crypto gates open.

- 2026-11-09 V1 Vault Delete scope: disposable runner filesystem verifies
  all nine exact filenames removed and second call reports nine absent files.
  Independent Python checks confirm similarly named, unrelated and nested files
  retain exact bytes. Simulator build PASS 5.563s; combined regression and seven
  runner self-tests PASS. Logs: firmware-builds/logs/2026-11-09-v1-vault-scope-
  {build,runtime}.log. SIMULATOR-only friend/test changes; firmware unchanged.
  No real vault files touched. X4: only on disposable SD fixtures, verify
  Review/Armed/cancel and confirmed deletion scope; physical SD faults, power
  loss and secure erasure are not certified. No cache reset. Usage 4%/25% to
  11%/27%. Remaining V1, reserve and recovery/crypto gates stay open.

- 2026-11-09 V1 Vault Delete failure: nonempty directory obstruction at
  passwords.bin produces one failed/eight absent results, preserves directory
  and exact child bytes, and continues checking other paths. Temporary native
  fixture only; no real vault touched. Simulator build PASS 5.569s, combined
  regression and seven runner self-tests PASS. Logs: firmware-builds/logs/
  2026-11-09-v1-vault-failure-{build,runtime}.log. Firmware unchanged.
  X4: disposable SD fixtures only, verify failure count and preservation on
  an obstructed path. Native obstruction is not physical SD fault/power-loss
  or secure-erasure evidence. No cache reset. Usage 2%/28% to 10%/29%.
  Remaining V1, reserve and recovery/crypto gates stay open.

- 2026-11-09 V1 connected diagnostic resources: added DNS Lookup 536-byte
  and TCP Ping 560-byte C3 objects from recorded DWARF inventory. Both launch
  WiFi selection/keyboard children; provisional 24576-byte shared allowance
  follows TransitAlert's existing model, not measured resolver/socket/scan peaks.
  Budget model and ten self-tests PASS; logs: firmware-builds/logs/
  2026-11-09-v1-network-budget{,-tests}.log. Manifest/docs only; no compile,
  firmware change or network probes. X4 on an authorized test network: exercise
  DNS success/failure and TCP probe success/timeout, cancel child screens and
  exit; measure internal free/largest heap and confirm radio ownership releases.
  These runtime/device checks remain open. No cache reset. Initial usage 4%/31%.
  V1, reserve and hardware/recovery gates remain open.

- 2026-11-10 V1 discovery resources: added Signal Locator (1980 bytes)
  and mDNS Browser (1840 bytes) from C3 DWARF inventory. Fixed result arrays
  are included in those objects; SDK/UI allowances remain provisional (16384
  and 24576 bytes), not measured scan/query/SD peaks. Budget model and ten
  self-tests PASS; logs: firmware-builds/logs/2026-11-10-v1-discovery-budget
  {,-tests}.log. Manifest/docs only; no compile, firmware change or radio use.
  X4 on an authorized test network: repeat Signal Locator measurements and mDNS
  queries/CSV export; check missing-result handling, cancel/exit radio release,
  internal free/largest heap. These device checks remain open; no cache reset.
  Initial usage 2%/33%. Remaining V1, reserve and recovery/crypto gates open.

- 2026-11-10 V1 Host Scanner resource entry: recorded 528-byte C3 object
  (2026-10-01 DWARF), including fixed 256-byte host array. Sequential probes
  reuse results; provisional 24576-byte SDK/picker/UI allowance follows the
  connected diagnostic model, not a measured socket/SD peak. Budget model and
  ten self-tests PASS. Logs: firmware-builds/logs/2026-11-10-v1-host-budget
  {,-tests}.log. Manifest/docs only; no compile, firmware change or probing.
  X4 on an authorized test LAN: scan, cancel, inspect ports and export CSV;
  check internal free/largest heap and radio release on exit. Device checks
  remain open; no cache reset. Usage observed 15%/35% initially, 23%/36% at
  resource review. V1, firmware reserve and hardware/recovery gates remain open.

- 2026-11-10 V1 Host Scanner CSV: disposable simulator fixtures verify
  32 rows, empty/all-14-port masks, exact IPv4/CSV bytes, distinct free slots,
  preservation of 98 existing exports and refusal when all 100 slots are full.
  Simulator build PASS (5.549s), combined regression PASS, seven runner
  self-tests PASS. Logs: firmware-builds/logs/2026-11-10-v1-host-csv-
  {build,runtime}.log. Simulator-only access/test changes; shipping firmware
  unchanged. No network probes. X4: on disposable SD, export known results,
  repeat without overwrites and verify full-directory error; physical SD faults,
  radio behavior and heap peaks remain unverified. No cache reset. Initial
  usage 1% five-hour / 37% weekly. V1 and release gates remain open.
  HTTP resource review: fixed 1024/512-byte SDK I/O buffers exclude TLS/client
  allocations; do not treat the connected-tool allowance as a measured TLS peak.

- 2026-11-10 V1 mDNS CSV: eight fixed records validate quoted/comma/empty
  fields, 64 quote characters, all four formula prefixes (including leading
  space), IPv4/IPv6 scope strings, port 65535 and service labels through an
  independent Python CSV parser. Two exports use distinct slots and preserve
  existing bytes. Simulator build PASS (5.553s), combined regression and seven
  runner self-tests PASS. Logs: firmware-builds/logs/2026-11-10-v1-mdns-csv-
  {build,runtime}.log. SIMULATOR-only friend/tests; firmware unchanged, no radio
  queries. X4 on disposable SD: export discovered services with punctuation,
  verify CSV fields and repeat-export preservation. Live discovery, physical SD
  faults and heap/stack peaks remain open; no cache reset. Usage 2%/39% to
  5%/39%. V1, firmware reserve and recovery/crypto gates remain open.

- 2026-11-10 V1 mDNS export failures: blocked directory returns failure,
  preserves obstruction bytes and recovers after fixture removal; exhausted
  100-slot directory rejects export while preserving all 98 preexisting files
  and two new exports. Disposable native fixtures only, no radio use.
  Simulator build PASS (5.468s), combined regression and seven runner tests
  PASS. Logs: firmware-builds/logs/2026-11-10-v1-mdns-failure-{build,runtime}.log.
  Firmware unchanged. X4 with disposable SD: confirm export failure with an
  obstructed path/full slots and successful retry after clearing obstruction;
  physical SD fault/power-loss behavior remains unverified. No cache reset.
  Initial usage 9%/40%. Remaining V1, reserve and recovery/crypto gates open.

- 2026-11-11 V1 Host Scanner recovery: disposable file obstructing the
  export directory causes failure, remains byte-exact, and successful exports
  resume after restoring the directory. Simulator build PASS (5.484s), combined
  regression and seven runner tests PASS. Logs: firmware-builds/logs/
  2026-11-11-v1-host-recovery-{build,runtime}.log. Tests only; firmware unchanged,
  no network probes. X4 with disposable SD: obstruct /crossink/hosts with a
  file, verify export failure and preservation, then restore the directory and
  retry. Physical SD faults/power loss remain unverified; no cache reset.
  Usage 2%/41% to 6%/42%. Remaining V1, reserve and recovery/crypto gates open.

- 2026-12-07 V1 Network Monitor resource entry: recorded measured 232-byte
  parent menu plus 18492-byte provisional child overlap (max of WifiScanner
  2108+16384 and PassiveMonitor 7016+2048). Parent remains allocated while a
  child runs; shared callback/UI/radio peaks still unmeasured. Budget model
  and ten self-tests PASS. Logs: firmware-builds/logs/2026-12-07-v1-network-menu-
  budget{,-tests}.log. Manifest/docs only; no compile or firmware change.
  X4: enter/exit both menu children, verify return navigation and radio release,
  measure free/largest internal heap before/during/after. Device checks remain
  open; no cache reset. Initial usage 6%/18%. V1 and release gates remain open.

- 2026-12-17 V1 Network Monitor budget gate now rejects missing, C3-incompatible
  or underfunded children. One-byte regression reproduced before fix. All 11
  self-tests and shipped model passed. Python only, firmware unchanged.
  X4 child navigation and internal free/largest heap measurements remain open.

- 2026-12-17 V1 flash check rejects empty images and negative or malformed
  reserves before reporting a fit. Three new cases reproduced and corrected.
  All three Python test methods passed. No firmware or partition change.
  Actual C3 reserve and device checks remain open.

- 2026-12-17 V1 flash gate now detects one-byte overflow in smaller APP,
  0 and 0x00 slots. All three failed before the fix. Four Python test methods
  pass. Shipping CSV and firmware unchanged. Compare the X4 build size with
  both 0x640000 slots before device testing. Reserve and device gates open.

- 2026-12-17 V1 Barcode host checks passed against 5ad294b7 in isolation
  (tools/port/test_barcode_tables.py). Checked 107 Code 128 symbol structures,
  Code 39 alphabet, guard and width counts, and EAN-13 digits and parity.
  Firmware unchanged. X4 Tools → Barcode: scan known values in each format
  and compare decoded text. Rendering and device decoding remain open.

- 2026-12-17 V1 HTTP Client offline host compile/run passed via
  python3 tools/port/test_http_client.py. Device request logic with fake SDK
  covered input limits, partial writes/reads, preview sanitization and truncation,
  stalled reads and cleanup failures. Firmware unchanged. X4 HTTP Client still
  needs controlled HTTPS GET/POST, certificate rejection, timeout, radio release
  and heap measurements. No cache reset needed.

- 2026-12-18 V1 HTTP offline host compile/run passed (test_http_client.py).
  Upload and download continue at 9999 ms across rollover and stop before
  chunk two at 10000 ms or disconnect. All six cases clean up once.
  Firmware unchanged. X4 still needs controlled delayed transfers and WiFi
  loss to verify real SDK timing, failure UI and retry. No cache reset.

- 2026-12-18 V1 HTTP offline host compile/run passed (test_http_client.py).
  Injected init, header, open, write, fetch and read failures. Each stopped
  at the failed stage, cleaned up acquired handles once and allowed a fresh
  GET with the same result object. Firmware unchanged. X4 controlled HTTPS
  failure/retry, certificate checks and real heap peaks remain open.
