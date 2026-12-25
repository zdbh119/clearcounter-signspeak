# Sign-Speak IRIS 5 — ClearCounter (prototype scaffold, 2026-12-24)

Official: https://www.sign-speak.com/hackathon | Rules: https://www.sign-speak.com/hackathon/rules
Deadline: 2026-12-31 23:59 ET = 2027-01-01 12:59 Beijing. Judging Jan 1–5, winners ~Jan 6 CES 2027.
Prizes $5,000/$1,500/$1,000. Free, no purchase needed. $100 API credit first portal sign-in, one/person, expires 12mo, no charge when exhausted.
Eligibility: 18+, solo/team; excluded Brazil/Crimea/Cuba/Iran/North Korea/Russia (China/Hong Kong not excluded in official rules). Payout wire USD, W-8BEN for non-US winner, affidavit within 1 business day of ~Jan 5 notice — watch Muse mailbox then.
Submission: name/pitch/description, ≤3min YouTube/Vimeo demo, judge-accessible live link/test build free through Jan 5, API-use explanation, technical verification (public repo OK). Entry final once submitted.

## Project: ClearCounter — Deaf-first service counter
Problem: Deaf customers at pharmacy/clinic/transit counters must write notes or rely on staff guessing.
Build: single-page web app. Camera panel (getUserMedia, consent-first, no recording stored) → frames/clips sent to Sign-Speak API (IRIS 5) via local proxy holding key server-side → live transcript in huge type + confidence + "please confirm" state; staff side: tap-to-speak preset replies (price, wait time, ID needed) shown as large text + optional TTS. Offline demo mode with canned transcript so judges can test without camera/API quota. Privacy banner: video processed for translation, not stored by app.
Why it scores: impact 30 (real counter barrier), technical 25 (real API + fallback), innovation 20 (two-sided counter, confirmation loop), accessibility 15 (huge type, high contrast, keyboard), demo 10 (30s counter scenario).

## Registration (live browser, parent)
1. sign-speak.com/hackathon register: name Tony Yue, email zdbh119@muse.ai, country of residence = Tony's actual residence (confirm in main chat if form forces; do not guess), accept Official Rules.
2. client.sign-speak.com sign in same email, accept API terms, verify $100 credit shown, create API key → store ONLY in ~/.config/sign-speak/ (600) via secure flow, never chat/repo.
3. Read API docs in portal (endpoint/auth/payload for IRIS 5), fill proxy TODO in server.py, test with consented sample clip only.
4. Deploy static+proxy free tier or provide local run steps; record ≤3min demo; submit form before deadline (not last hour).

## Status 2026-12-25
Registered; $100/400 credits arrived (exp 2027-12-25); key in custom.signspeak2, GET /v1/models 200, LIVE VERIFIED 2026-12-25 official slr_ios.mp4 conf 0.9778 (evidence/LIVE-EVIDENCE.md). Integration built per official docs (docs.sign-speak.com + homepage curl): POST /v1/sign/translations {model:"iris.5.glance", input:{url}, sign_language:"ase", language:"en"}, 202 background job + poll.
## Files
- index.html — two-sided counter UI, clip-URL translate, offline demo, mock always labeled
- server.py — stdlib proxy: CLEARCOUNTER_LIVE=1 gate; env key direct or custom.signspeak helper; mock fallback on any live error; /api/health
- SUBMISSION.md — paste-ready copy, ≤3min demo script, deployment plan, checklist
- Helper: ~/workspace/custom-connectors/custom.signspeak/bin/translate.py (surrogate credential, spends credits)
Run mock: python3 server.py → http://localhost:8765
Run live: CLEARCOUNTER_LIVE=1 SIGN_SPEAK_API_KEY=... python3 server.py
