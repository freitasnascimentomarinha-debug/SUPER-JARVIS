---
name: duplicate-record-matching
description: Finds duplicate people, companies or products across messy lists using normalisation, blocking keys and fuzzy similarity scores, sorts candidate pairs into auto-merge, human-review and keep-separate bands, and defines survivorship rules for which field values win in the merged record. Use when the user asks to "dedupe this list", "find duplicates in my CRM", "match these two customer files", "merge duplicate contacts" or "fuzzy match names and addresses".
license: MIT
---

# Duplicate Record Matching

Decide which records describe the same real-world person, company or product, without merging things that only look alike. The deliverable is a set of scored candidate pairs in three bands, merged clusters with a golden record each, and the rules that produced them, so the result can be audited and rerun.

## When to use this skill

- A CRM, mailing list, supplier master or product catalogue has duplicates that exact matching misses (`Bob Smith` vs `Robert Smith`, `Acme Inc.` vs `ACME`).
- Two lists must be matched to each other (event sign-ups against customers, a purchased list against the CRM).
- The user needs merge rules for a CRM's dedupe tool or an import.
- Not for: removing exact duplicate rows from a table (one `drop_duplicates` call), or matching transactions for reconciliation (compare datasets on a key instead).

## What you need

1. **The records**, with a unique row ID column. Add one if missing (row number), so every decision is traceable.
2. **The entity and its definition of "same".** Same person? Same household? Same company, or same company site? A head office and its branch can be one account or two; ask.
3. **Available fields** and how reliable each is: email, phone, name, company, address, tax or registration number, SKU, GTIN.
4. **Cost of each error.** A false merge (two customers combined: wrong invoices, privacy exposure) is usually worse than a missed duplicate. This sets the thresholds.
5. **Scale and tools.** Under about 200,000 rows, the bundled script or pandas with a fuzzy library works. Above that, recommend probabilistic linkage tools (such as Splink) or a warehouse job, using the same steps.

## Process

### 1. Normalise every matching field

Create normalised copies; never overwrite the originals. Names: lowercase, strip accents and titles, map common nicknames. Companies: remove legal suffixes (Inc, LLC, Ltd, GmbH), `&` → `and`. Emails: lowercase, drop `+tags`, remove dots only for Gmail addresses. Phones: digits only, compared on national significant digits or E.164. Addresses: standard abbreviations, unit numbers separated. Full rules: [references/normalisation-rules.md](references/normalisation-rules.md).

### 2. Exact pass on strong identifiers

Match on normalised email, phone, tax ID or GTIN first. These pairs are near-certain, except for shared identifiers: generic inboxes (`info@`, `sales@`), switchboard numbers and family phones. Downgrade those to supporting evidence.

### 3. Blocking

Comparing every pair is quadratic (100,000 rows ≈ 5 billion pairs). Build candidate pairs only within blocks: same normalised email, same last 7 phone digits, same first 4 letters of the normalised name, same postcode, same email domain for business lists. Use several blocking rules and take the union, so a typo in one field does not hide a duplicate. Report blocks that are too big (a block of 3,000 `gmail.com` rows is useless) and tighten them.

### 4. Score each candidate pair

Compare field by field with a comparator suited to the field, then combine with weights:

| Field | Comparator | Typical weight |
|---|---|---|
| Name (person) | Jaro-Winkler and token-set (handles order swaps) | 0.30-0.40 |
| Company | token-set similarity after suffix removal | 0.30-0.40 |
| Email | exact after normalisation; partial credit for same domain + same letters | 0.20-0.30 |
| Phone | exact on national digits | 0.20-0.30 |
| Address / city | token similarity | 0.10-0.20 |

When a field is missing on either side, drop its weight and renormalise: missing is not evidence of a difference. Treat these weights as a starting point and calibrate in step 5.

### 5. Set bands and calibrate

Start with: score ≥ 0.92 auto-merge, 0.75-0.92 human review, below 0.75 keep separate. Then sample 30-50 pairs from just above each threshold, label them, and move the thresholds until the auto-merge band has no false merges in the sample. Report the review-band size: if it is thousands of pairs, add evidence fields or blocking, do not just lower the bar.

### 6. Cluster and check for chaining

Group auto-merge pairs into clusters (connected components). Inspect any cluster with more than about five records: A≈B and B≈C does not mean A≈C, and one generic record can chain hundreds together.

### 7. Survivorship rules

For each field, state which value wins in the golden record: most recent non-empty (contact details), most complete (address), source priority (billing system beats web form), or keep all (secondary emails as a list). Never discard the losing values: keep a cross-reference table `{{golden_id}} → {{source_ids}}` so merges can be undone.

## Running it

With code execution, use [scripts/find_duplicates.py](scripts/find_duplicates.py) (standard library only):

```
python find_duplicates.py contacts.csv --id id \
  --field name:name:0.4 --field email:email:0.25 --field phone:phone:0.25 --field city:text:0.1 \
  --block email --block name_prefix --block phone_last7 --auto 0.92 --review 0.75 --out pairs.csv
```

It writes scored pairs and a clusters file that flags oversized clusters. Without code execution, write the normalisation and scoring as pandas with RapidFuzz, or give the user the script to run, then review the output with them.

## Output format

```
## Dedupe result: {{list_name}}
Rows: {{n}} · candidate pairs: {{pairs}} · auto-merge: {{a}} pairs in {{c}} clusters · review: {{r}} · records after merge: {{n_after}}

### Matching rules
Normalisation: {{summary}} · Blocking: {{rules}} · Weights: {{weights}} · Bands: {{thresholds}}

### Review queue (top 20 by score)
| Score | Record A | Record B | Evidence for | Evidence against |

### Survivorship
| Field | Rule | Source priority |

### Risks
- {{risk}} ({{n}} records)
```

## Example

**Input:** 8,240 CRM contacts; sample rows include `Robert Smith, rob.smith@gmail.com, (212) 555-0101` and `Bob Smith, robsmith+news@gmail.com, 212-555-0101`.

**Output (excerpt):**

```
auto-merge 0.94  #1 Robert Smith / #2 Bob Smith
  for: nickname match (bob→robert), same Gmail mailbox after dot and +tag removal, same phone
  against: city "New York" vs "NYC" (0.36)
review 0.75     #7 José Álvarez, jalvarez@example.org / #8 Jose Alvarez, jose.a@gmail.com
  for: same name after accent folding, same phone, same city
  against: two different mailboxes on different domains → confirm before merging
keep separate   #5 Jane Doe / #6 John Doe
  shared info@doeco.com is a generic inbox, phones differ: two people at one company
```

## Common mistakes to avoid

- Merging on name alone. Common names collide; always require a second field.
- Treating shared company inboxes, switchboard numbers or household phones as proof of the same person.
- Lowering thresholds to shrink the review queue instead of adding evidence.
- Overwriting records with no cross-reference table, so a bad merge cannot be reversed.
- Ignoring legitimate changes: married names, moves, people changing jobs (same person, new company record).
- Running fuzzy matching on unnormalised text, so `ACME, Inc.` and `Acme Inc` score lower than two different companies.
