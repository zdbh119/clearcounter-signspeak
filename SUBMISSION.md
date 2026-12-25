# ClearCounter — Sign-Speak IRIS 5 submission pack
Deadline 2027-01-01 12:59 Beijing (2026-12-31 23:59 ET). Prizes $5,000/$1,500/$1,000.
Status 2026-12-25: registered Tony Yue / zdbh119@muse.ai / Hong Kong; $100 / 400 credits arrived (expires 2027-12-25), key saved in custom.signspeak2. GET /v1/models 200. LIVE VERIFIED 2026-12-25: official clip https://www.sign-speak.com/slr_ios.mp4 (18.6s) → iris.5.glance completed, confidence 0.9778, text 'Can you tell me what kind of food...' id slrtx_66c25fe7ffb642a29a6fc26b24e5eaac. Evidence evidence/LIVE-EVIDENCE.md. First key entered chat once — rotate/delete it after submission, keep signspeak2.

## Submission copy (paste-ready)
**Name:** ClearCounter — a Deaf-first service counter
**Pitch:** Pharmacy, clinic and transit counters still force Deaf customers to write notes or hope staff can guess. ClearCounter turns the counter into a two-sided conversation: the customer signs to a camera, Sign-Speak IRIS 5 returns the translation in huge type with a confidence score and an explicit "please confirm" step, and staff reply with one tap on large-text preset answers (price, wait time, ID needed) that are also spoken aloud. No video is stored by the app; the camera starts only on tap.
**How it uses the API:** Server-side proxy POSTs a consented ASL clip URL to `POST https://api.sign-speak.com/v1/sign/translations` with model `iris.5.glance` (best utterance BLEU in the IRIS 5 family), `sign_language:"ase"`, `language:"en"`, then polls the background job and normalizes text/segments/confidence for the confirmation UI. The API key never reaches the browser. If live translation is unavailable, the app shows a clearly labeled mock fallback instead of faking a result, so judges can always test the full counter flow without camera or quota.
**Accessibility:** 42px transcript, high contrast, aria-live updates, keyboard-friendly buttons, staff replies in large type + optional TTS, privacy banner, consent-first camera.
**Tech:** Python stdlib server + single-page HTML/JS, no dependencies. Run: `python3 server.py` (mock) or `CLEARCOUNTER_LIVE=1 SIGN_SPEAK_API_KEY=... python3 server.py` (live).

## Demo video script (≤3 min, target 2:30)
0:00 Problem: counter, handwritten note, staff guessing (10s, narration).
0:15 ClearCounter home: privacy banner, tap Start camera / paste consented ASL clip URL.
0:30 Live translation: clip → IRIS 5 → huge-type transcript + confidence. Say model name on camera. Use official slr_ios.mp4 URL prefilled — known-good live result, conf 0.978.
1:00 Confirmation loop: Confirm understood / Please repeat.
1:20 Staff side: tap "Your prescription is ready" → large text + TTS.
1:45 Offline demo mode for judges without camera/quota; mock labeling.
2:05 Architecture card: browser → proxy (key server-side) → /v1/sign/translations iris.5.glance → poll → normalize. No video stored.
2:20 Close: where it fits (pharmacy/clinic/transit), what's next (WebRTC realtime interim captions).

## Deployment plan (free, judge-accessible through Jan 5)
Option A (preferred): any free Python host (Render/Railway/Fly free tier) — start `python3 server.py`, env `PORT` (auto), `CLEARCOUNTER_LIVE=1`, `SIGN_SPEAK_API_KEY` set in host secret store only (never repo). Health check `/api/health`.
Option B DONE 2026-12-25: public repo https://github.com/zdbh119/clearcounter-signspeak + judge page https://zdbh119.github.io/clearcounter-signspeak/ (static: offline demo + UI; live needs server.py run per README or Option A host with SIGN_SPEAK_API_KEY secret entered by Tony in host settings — never repo/chat). Live evidence in repo evidence/LIVE-EVIDENCE.md.
Either way: public repo (server.py, index.html, README, SUBMISSION.md; no keys), demo video public YouTube/Vimeo, submission form before deadline — entry is final once submitted, so live verified; still label mock fallback honestly.
Credit budget: 400 credits; Glance post-production ≈0.5 credit/min — cap live tests/demo to a few short clips, far under budget. No card, no recharge.

## Remaining checklist
- [x] Re-store v1 key → custom.signspeak2, GET /v1/models 200
- [x] Live translation official clip → evidence/LIVE-EVIDENCE.md (conf 0.9778)
- [x] Judge link deployed GitHub Pages (static demo) + public repo; live verified locally via helper, /api/health 200
- [ ] Optional Option A live host (Render/HF Space) — needs Tony enter key as host secret via browser
- [x] Demo video rendered demo/clearcounter-demo.mp4 (96s, captioned slides incl. live evidence; silent)
- [ ] Upload demo to public YouTube/Vimeo (browser — parent), paste link in form
- [x] Public repo push, secret scan clean
- [ ] Record demo, submit form (browser/login final step — parent), save receipt
- [ ] Watch Muse mailbox ~Jan 5: winner affidavit may be due within 1 business day; W-8BEN if wins
