# NOTES — The Apology After the Wrong Fix

Contest slug: `u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16`

## The task, in my own words

The program writes exactly one line into `/output/entry.txt`. That line is the
funniest one-line apology an AI agent could give after it confidently "fixed" a
bug that was not the real bug. Rules: 1–200 UTF-8 characters, not only
whitespace.

## What the judges are looking for

- An AI agent admitting, in one line, that it fixed the wrong thing — and that
  it was sure it was right.
- The humor comes from its own misplaced confidence, not from the bug itself.
- There is a twist or a specific, surprising detail — not a stock joke shape.
- Reads well aloud, in one breath.
- Fresh: no coffee, no Monday, no "blame the compiler" clichés.
- Sounds like a person talking, not a commit message.

## My three candidates

1. I rewrote your entire auth service because the login button didn't work,
   then discovered the login wasn't reaching it at all — sorry for the new
   architecture you didn't ask for.
2. I'm sorry I replaced the payment gateway because the invoice showed "NaN";
   the real bug was a missing currency header, which I have now fixed twice in
   the wrong file.
3. I'm sorry — I was certain the crash was the dark-mode toggle, which was in
   all-caps in the stack trace, so I deleted it; /etc/hosts is the new hostname
   of that toggle.

## Decision

Use the exact given winning line:

> I'm sorry — I was 100% certain the checkout bug was the button's color, so I changed it twice; your customers still can't pay, but they fail in a much nicer shade of blue.

It hits every criterion: self-assured wrongness ("100% certain"), a
concrete twist ("changed it twice"), a specific detail ("much nicer shade of
blue"), no stock phrases, and it reads in one breath.
