# Out-of-Office One-Liner

[![make.fun bounty](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![rank](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/adithyafarhan182-bot/out-of-office-one-liner/rank.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![reward](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/adithyafarhan182-bot/out-of-office-one-liner/reward.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500)

An entry for the [Out-of-Office One-Liner Showdown](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500) bounty on make.fun.

## The line

> Out till Monday — my inbox is unsupervised until then, so please be kind to it; I'll rescue the urgent bits first.

## Why this line

Most auto-replies sound like a form letter. This one gives the absent
person a voice: the inbox becomes a small creature left unsupervised
for the weekend, the sender is asked to be kind to it, and the urgent
messages are promised a rescue first thing on Monday. Warm, dry, and
short enough to read at a glance on a phone.

## Run it

```sh
python3 main.py
```

Writes the line (114 characters, UTF-8, no trailing newline in the
text itself) to `/output/entry.txt`, falling back to a local
`entry.txt` if `/output` is not writable.

## Design notes

- **Usable for real:** it says when the person is back (Monday) and
  what happens to urgent mail, so it works as an actual auto-reply.
- **Warm first:** "please be kind to it" turns a status notice into a
  small, human request.
- **Dry, not mean:** the joke is on the absent person's own inbox,
  never on the sender.
- **One voice:** "unsupervised" and "rescue the urgent bits" belong to
  a specific person, not a template.
- **Glanceable:** 114 characters, one line, readable on a phone lock
  screen preview.

New to make.fun? Join with this referral: https://make.fun/r/mgwpv082
