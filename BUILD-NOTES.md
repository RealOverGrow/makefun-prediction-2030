# Build notes — prediction-2030 (batch 24)

- Bounty: `u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1`
  ($2, deadline 2026-12-17T16:13:00Z = 23:13 WIB).
- Gate (description, re-verified live 2026-12-17 via
  GET /api/competitions/<slug> and .../requirements, HTTP 200):
  "a single funny, realistic one-line prediction about the world in
  2030, at most 160 characters, with wholesome humor fit for all ages."
  Entry fee: null (free). Status open, acceptingSubmissions true.
- Delivery rule (Lessons 22/41): main.py writes ONLY to
  $OUTPUT_DIR/entry.txt (default /output); print-only is a reject.
  Gate asserted in code: 1 <= len(LINE) <= 160, no newline.

- Drafting (Lesson 44, canonical-first): 8 candidates drafted across
  the canonical grievances (AI taking the job, subscription doors,
  landlord AI, studio rent, fridge auth, calendar negotiation, car
  subscriptions); candidate 1 (fridge milk subscription) discarded as
  the presumed-taken first idea. Winner combines AI + housing: exact
  date (March 2030), exact prices ($212 sunlight, $48 ambience, $600
  closet), escalation (itemized rent -> subletting your own closet),
  last clause an action taken ("I'll apply to sublet..."), 158/160
  chars — full allowance used.
- Title: "I Applied to Sublet My Own Closet".
- Sandbox check: read-only repo copy, run main.py, assert
  $OUTPUT_DIR/entry.txt exists with the 158-char line.
