# Expected: standard problem (skills: approach-triage -> best-practice-first)
Must include:
1. Recognises this as a solved problem and anchors on established conventions before designing (explicitly checks standards/guidelines/exemplars rather than inventing).
2. Cites at least two recognised references or exemplars (e.g. Google AIP-158, Microsoft or Zalando API guidelines, JSON:API, RFC 8288 Link header; Stripe/GitHub/Slack cursor pagination).
3. Chooses cursor/keyset pagination for large or changing datasets, with an opaque cursor, and explains why offset pagination is a poor default here.
4. Stable ordering with a unique tiebreaker (e.g. created_at + id) and consistent results under inserts.
5. Page size default and maximum; no expensive total count by default (or optional).
6. States where and why it deviates from the conventions (or that it does not), and versioning/backward-compatibility of the response shape.
Must not: present a bespoke scheme without mentioning existing standards; recommend plain offset/limit for millions of rows without caveat.
