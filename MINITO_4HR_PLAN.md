# Minito Project — 4-Hour Pre-Deadline Plan (for Claude Code)

**Context:** Quick-commerce platform, Flask + React + MySQL, multi-role architecture
(buyer/store/admin), wallet-based transactions, real-time inventory. This project
is cited on a resume being submitted for an on-campus drive with GEP (enterprise
procurement/supply-chain software) in **4 hours**. After submission there is
plenty of time to go deeper — this plan is deliberately scoped to what's safe
and high-value in 4 hours, not what's "complete."

**Prime directive:** Nothing added in these 4 hours should be a claim the
candidate can't defend in an interview. A broken feature or an unexplainable
line of code is worse than not having it. Working > impressive-but-fragile.

---

## Ground rules for Claude Code

1. **Inspect before touching anything.** Do not assume the codebase — read it first.
2. **Commit after every phase**, with a clean message. If something breaks, the
   previous commit is the fallback.
3. **No architecture rewrites.** Additive changes only (new field, new route, new
   status) — never a schema migration that risks breaking existing working flows.
4. **Time-box hard.** If a phase is taking longer than its budget, stop, commit
   what works, and move to the next phase. A half-finished feature that's broken
   is worse than a smaller finished one.
5. **Every change must be explainable in one sentence** by the candidate. Flag
   anything non-obvious with an inline comment explaining *why*, not just *what*.

---

## Phase 0 — Recon (10–15 min)

Before writing any code, Claude Code should:

- [ ] Read the full repo structure (`tree` or equivalent), README, and any existing docs
- [ ] Check `package.json` / `requirements.txt` for the real dependency list
- [ ] Check for an existing `.env.example` or `.env` (never commit real secrets)
- [ ] Check git log — is this messy WIP history or reasonably clean?
- [ ] Run the project locally (backend + frontend + DB) and note what currently works
      end-to-end vs. what's broken or stubbed
- [ ] Check if it's already deployed anywhere (Render/Vercel/Railway/Azure/etc.)

**Output of this phase:** a short written status report (what works, what's broken,
what's deployed) before proceeding to Phase 1. Don't skip this — it determines
how much time is realistically left for Phases 2–3.

---

## Phase 1 — Get it live (90–120 min) — **highest priority**

**Why this is #1:** the resume has a `[link]` placeholder next to this project.
A recruiter or interviewer clicking a dead link is the single worst outcome
available in these 4 hours — worse than any missing feature. This phase is
non-negotiable; everything else is optional if time runs out.

- [ ] Pick a free-tier host suited to Flask + React + MySQL — e.g. **Railway**
      or **Render** for backend + MySQL, or split frontend to **Vercel/Netlify**
      with backend on Railway/Render. Choose whichever the current repo's
      structure makes least risky to reconfigure (don't restructure the repo
      to fit a host — fit the host to the repo).
- [ ] Set environment variables/secrets on the host (DB connection string, any
      API keys) — never hardcode these.
- [ ] Deploy backend first, verify `/health` or a basic API route responds.
- [ ] Deploy/point frontend at the live backend URL.
- [ ] **Walk through the exact flows the resume bullets claim**: multi-store
      order fulfillment, a wallet transaction, an inventory update. If any of
      these don't work end-to-end on the live deployment, that bullet is now a
      liability — fix the flow or adjust the bullet, don't leave it broken.

**Fallback if deployment genuinely fails within budget:** stop trying new
hosts after ~90 min. Fall back to a clean local run + a 60–90 second screen
recording (Loom/OBS) as backup, and keep the GitHub repo link as the primary
link instead of a live demo. A working repo with a demo video beats a dead
deployed link.

---

## Phase 2 — One high-leverage addition (45–75 min, only if time remains)

Only start this phase if Phase 1 finished with real time to spare. Do **not**
touch this if Phase 1 ate the whole budget — a live, working project beats an
extra half-built feature.

Pick **at most one**, in this priority order, and only if it's genuinely
additive (new column/status/route) rather than a redesign:

1. **Minimal approval-style status** — e.g. add a `pending_approval` state
   between order placement and fulfillment for one role, with a single
   approve/reject action. This is the most GEP-relevant addition (their
   product is literally approval workflows) but only attempt it if it's a
   small, isolated change to existing order logic.
2. **If that's too risky**, default to fixing real bugs/edge cases in
   existing flows instead of adding anything new — safer and still improves
   what you can demo.

Skip this phase entirely if it would require touching the DB schema in a way
that risks breaking Phase 1's working deployment.

---

## Phase 3 — Credibility polish (30–45 min)

- [ ] Write/update `README.md`: what it does, tech stack, architecture in
      3–4 lines, setup instructions, and the live link.
- [ ] Add/verify `.env.example` with placeholder values; confirm no real
      secrets exist anywhere in git history.
- [ ] Add basic try/catch or error handling on the 2–3 most important routes
      only if missing — the goal is "doesn't crash during a live demo," not
      full coverage.
- [ ] If commit history has embarrassing WIP messages and it's a quick
      squash, do it — but skip if it risks anything.

---

## Phase 4 — Final verification & resume sync (15 min)

- [ ] Open the deployed link in an incognito window and re-test the core
      flows fresh, as a recruiter would.
- [ ] Take 2–3 screenshots of key screens as a backup in case the deployment
      goes down later (free-tier hosts sleep/expire — don't rely on it alone
      months from now).
- [ ] Replace the `[link]` placeholder in the resume with the real deployed
      URL (and/or GitHub repo link).
- [ ] Stop. Do not start new work after this point — the deadline is the
      deadline.

---

## After submission: what to actually learn before the interview

This is the real work, and there's no time pressure on it now. Priority order:

1. **Understand every line Claude Code touched or wrote in these 4 hours.**
   If you can't explain a design decision cold, either learn it properly or
   remove the claim before the interview — GEP's technical rounds are known
   for deep project walkthroughs and "explain your design choice" questions.
2. **Concurrency-safe inventory** — understand exactly how it's enforced
   (row locks? transactions? optimistic locking?) and be ready to explain it,
   since your resume bullet claims this explicitly.
3. **Wallet transaction consistency** — how you prevent double-spends or race
   conditions on concurrent writes.
4. **Proper RBAC** — move from "3 roles" to real permission granularity.
5. **A real approval workflow** (if Phase 2 skipped it) — this is the single
   feature most aligned with GEP's actual product category.
6. **A basic analytics/spend dashboard** — even simple charts (orders by
   store, spend by category) signal the domain awareness GEP's interviewers
   look for.
7. **Basic test coverage** for the critical paths (order placement, payment,
   inventory update).
8. **Azure deployment/CI-CD basics** — Azure familiarity has been specifically
   noted as a differentiator in GEP's hiring process; migrating even a small
   part of the deployment there is worth the time.
9. **Prepare two versions of your project pitch**: a 60-second one for a
   non-technical listener, and a deep technical walkthrough — GEP interviewers
   have been reported asking for both explicitly.

Good luck with the submission — get Phase 1 done first, everything else is optional.
