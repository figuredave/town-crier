# TOWN CRIER — one announcement, every platform, at a human pace

*Technical name: Cross-platform syndication with per-channel rate limiting.*

![Town Crier](town-crier.png)


Part of **The Jacket** (David Morales, 2026).

**The family — one system, every piece on its own page:**

- [The Jacket](https://github.com/figuredave/the-jacket-muse) — the whole system these pieces came from
- [Grid Judge](https://github.com/figuredave/grid-judge) — see the exact thumbnail tile phones serve, pass or fail, before you post
- [Never-Twice Bank](https://github.com/figuredave/never-twice-bank) — a content bank that refuses duplicates by record — nothing the same twice
- [Proof Pack Builder](https://github.com/figuredave/proof-pack-builder) — packs the screenshot proof behind a claim, stamped with address and time
- [Profile Doctor](https://github.com/figuredave/profile-doctor) — reads a public profile with cold eyes and flags what a stranger cannot find
- [Receipt Checker](https://github.com/figuredave/receipt-checker) — checks a listing's claims against the source record before money moves
- [Marketplace Runner](https://github.com/figuredave/marketplace-runner) — one product to every marketplace, each venue's own rules, at a human pace
- [Listing Coldscan](https://github.com/figuredave/listing-coldscan) — the cold eye for sale listings — the gaps a stranger bounces off
- [Served-Page Checker](https://github.com/figuredave/served-page-checker) — reads the page the public is actually served, never the settings copy
- [Handover Diary](https://github.com/figuredave/handover-diary) — the never-trimmed honest record a replacement inherits

## The law it comes from

One clear thing, fitted to the place it lands, at a pace a person
would keep.

An announcement written once and pasted everywhere arrives broken in
half the places: cut off mid-word where the cap is shorter, stripped
of its hashtags where the cap is smaller, and stamped with the same
second on five platforms — which no human has ever done. The Crier's
law: fit the words to each place BEFORE anything is posted, and lay
the places out on a timetable with real minutes between them.

## What it does

You give it the announcement (plain text; hashtags on their own last
line) and a sheet of targets, each with its own character cap and
hashtag cap. For every target it produces:

- the **fitted text** — cut at a word boundary, never mid-word, when
  the target's cap demands it, with the cut declared,
- the **hashtags trimmed** to that target's cap, also declared,
- a **time on the timetable**, spaced by the gap you set (20 minutes
  by default),

and writes it all to a crier sheet: the exact words for each target
and the time each one goes out. A target whose cap cannot hold even
one word plus its hashtags is reported CANNOT FIT — never force-fed.

## How to run it

You need Python 3. Nothing to install.

```sh
python3 towncrier.py ANNOUNCEMENT.txt TARGETS.json [--start HH:MM] [--gap MINUTES] [--out SHEET.md]
```

Samples ship in this folder, including the sheet they produce.
Example output:

```
09:20  Notice Board   ready, 116 characters (fitted: cut at a word boundary) (hashtags trimmed to this target's cap)
```

Exit codes: `0` = sheet ready for every target, `1` = a target cannot
fit the announcement at all, `2` = NOT-RUN.

## What it does NOT do

- **It does not post.** It prepares the sheet; the shouting is yours,
  at the times shown.
- **It does not rewrite your announcement.** It fits the words you
  wrote. If the fitted version reads badly, the announcement needs a
  shorter draft from you — the Crier will not invent one.
- **It does not hurry.** The gap between targets is the point. Set it
  to zero and you have built a machine gun out of a town crier; the
  sheet will still work, and it will still be on you.

## Where it sits in the Jacket

The Runner family carries one thing to many places under each place's
rules. The Town Crier is its voice: one announcement, honestly fitted,
humanly paced — the opposite of the blast.
