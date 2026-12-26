#!/usr/bin/env python3
"""TOWN CRIER - one announcement, every platform, at a human pace.

You have one thing to say and five places to say it. Every place has
its own limits: a character cap here, a hashtag cap there, one place
that wants the short version. Paste the same long text everywhere and
it gets cut mid-word in the places that cap it - the announcement
arrives broken.

The Crier prepares the announcement for each target BEFORE anything is
posted: it fits the text to each target's cap (cutting at a word
boundary, never mid-word, and saying that it cut), trims the hashtags
to each cap, and lays the targets out on a timetable spaced by the
minutes you set - because a person does not post to five places in the
same second, and a crier who shouts everywhere at once looks like a
machine.

It writes the crier sheet - the exact text for each target and the time
each one goes out. It does not post. The shouting is yours, at the
times on the sheet.

Usage:
  python3 towncrier.py ANNOUNCEMENT.txt TARGETS.json [--start HH:MM]
                       [--gap MINUTES] [--out SHEET.md]

TARGETS.json:
  {"Town Square": {"max_chars": 500, "max_hashtags": 5},
   "Notice Board": {"max_chars": 120, "max_hashtags": 2}}
A limit left out means that target does not restrict it.
Hashtags go on their own last line of ANNOUNCEMENT.txt, each starting
with #.

Exit codes: 0 = sheet written for every target, 1 = a target could not
be fitted at all (cap smaller than one word + hashtags), 2 = NOT-RUN.
Pure standard library. No network. It never posts anything.
"""

import json
import sys
from datetime import datetime, timedelta


def split_announcement(text):
    lines = [line.rstrip() for line in text.strip().splitlines()
             if line.strip()]
    tags = []
    if lines and all(word.startswith("#") for word in lines[-1].split()):
        tags = lines[-1].split()
        lines = lines[:-1]
    return " ".join(lines), tags


def not_run(reason):
    """The NOT-RUN report: header, the reason, the RESULT line.
    Returns the NOT-RUN exit code."""
    print("TOWN CRIER - one announcement, every platform")
    print("NOT-RUN: %s" % reason)
    print("RESULT: NOT-RUN - a checker measuring nothing proves nothing")
    return 2


def fit(body, tags, max_chars, max_tags):
    use_tags = tags[:max_tags] if max_tags is not None else list(tags)
    tag_line = " ".join(use_tags)
    budget = max_chars
    if budget is not None and tag_line:
        budget -= len(tag_line) + 1
    cut = False
    if budget is not None and len(body) > budget:
        if budget < 1:
            return None, use_tags, True
        trimmed = body[:budget].rsplit(" ", 1)[0]
        if not trimmed:
            return None, use_tags, True
        body, cut = trimmed, True
    text = body + ("\n" + tag_line if tag_line else "")
    return text, use_tags, cut


def usage():
    print("usage: towncrier.py ANNOUNCEMENT.txt TARGETS.json "
          "[--start HH:MM] [--gap MINUTES] [--out SHEET.md]")
    return 2


def targets_problem(targets):
    """Name the first thing wrong with the targets sheet, or None.
    The sheet is user-supplied input: a bad cap must read as a named
    problem, never as a crash or a silently wrong fit."""
    if not isinstance(targets, dict):
        return "the targets file does not hold a targets object"
    for name, rules in targets.items():
        if not isinstance(rules, dict):
            return "target %r has rules that are not an object" % name
        for key in ("max_chars", "max_hashtags"):
            value = rules.get(key)
            if value is not None and (not isinstance(value, int)
                                     or isinstance(value, bool) or value < 0):
                return ("target %r has a %s of %r - caps are whole "
                        "numbers, 0 or more" % (name, key, value))
    return None


def flag_value(args, flag):
    """Remove a flag and its value from args and return the value -
    None when the flag is absent; ValueError when it has no value."""
    if flag not in args:
        return None
    i = args.index(flag)
    if i + 1 >= len(args):
        raise ValueError("%s needs a value" % flag)
    value = args[i + 1]
    del args[i:i + 2]
    return value


def main(argv):
    args = list(argv[1:])
    start_s, gap, out_path = "09:00", 20, None
    try:
        start_value = flag_value(args, "--start")
        gap_value = flag_value(args, "--gap")
        out_path = flag_value(args, "--out")
    except ValueError as exc:
        print(exc)
        return usage()
    if start_value is not None:
        start_s = start_value
    if gap_value is not None:
        try:
            gap = int(gap_value)
        except ValueError:
            print("--gap must be a whole number of minutes, not %r"
                  % gap_value)
            return usage()
        if gap < 0:
            print("--gap cannot be negative - a timetable does not "
                  "run backwards")
            return usage()
    if len(args) != 2:
        return usage()
    try:
        step = timedelta(minutes=gap)
    except OverflowError:
        print("--gap of %d minutes is beyond any timetable" % gap)
        return usage()
    try:
        raw = open(args[0]).read()
        targets = json.load(open(args[1]))
    except Exception as exc:
        return not_run("could not read the announcement or the targets "
                       "(%s)" % exc)
    problem = targets_problem(targets)
    if problem:
        return not_run(problem)
    body, tags = split_announcement(raw)
    if not body or not targets:
        return not_run("the announcement is empty, or there are no targets")
    try:
        when = datetime.strptime("2026-01-05 " + start_s, "%Y-%m-%d %H:%M")
    except ValueError:
        return not_run("the start time %r is not an HH:MM time" % start_s)
    print("TOWN CRIER - one announcement, every platform, human pace")
    sheet = ["# CRIER SHEET", ""]
    failed = 0
    for name, rules in targets.items():
        text, used, cut = fit(
            body, tags, rules.get("max_chars"), rules.get("max_hashtags"))
        stamp = when.strftime("%H:%M")
        if text is None:
            failed += 1
            print("%s  %-14s CANNOT FIT - cap %s is smaller than one word "
                  "plus its hashtags" % (stamp, name, rules.get("max_chars")))
            sheet += ["## %s - %s" % (stamp, name), "CANNOT FIT", ""]
        else:
            note = " (fitted: cut at a word boundary)" if cut else ""
            if len(used) < len(tags):
                note += " (hashtags trimmed to this target's cap)"
            print("%s  %-14s ready, %d characters%s"
                  % (stamp, name, len(text), note))
            sheet += ["## %s - %s" % (stamp, name), "", text, ""]
        when += step
    if out_path:
        try:
            open(out_path, "w").write("\n".join(sheet))
        except OSError as exc:
            print("could not write the crier sheet to %s (%s)"
                  % (out_path, exc))
            return 2
        print("crier sheet written to %s (nothing was posted)" % out_path)
    if failed:
        print("RESULT: %d target(s) cannot take this announcement at all"
              % failed)
        return 1
    print("RESULT: sheet ready for every target - post them at the "
          "times shown")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
