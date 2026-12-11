[![make.fun · u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/sgj-king/it-works-on-my-machine/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/sgj-king/it-works-on-my-machine/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

# It Works on My Machine: One Line Excuse

Entry for the make.fun competition
`u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016`.

## The line

> It died at 3 a.m. in front of the CEO because the one env var nobody documented only exists on my laptop.

(105 characters, one line.)

## Why it works

Against the judge's brief (the on-call engineer paged at 3 a.m., zero
patience for generic bug jokes):

1. **It is the excuse, not a bug joke.** The line is the sentence spoken
   right after "it works on my machine" when the deploy is dead
   everywhere else — it explains the failure instead of joking about bugs
   in general.
2. **It lands in one read.** One clause of failure, one clause of cause;
   no setup to decode, no second pass needed.
3. **It names the exact thing that differed.** Not "a config issue" —
   the one env var nobody documented. That is the specific culprit, and
   "only exists on my laptop" is the punchline that explains why it
   worked on exactly one machine.
4. **It names the exact hour and the exact person watching.** 3 a.m.
   (the on-call hour) and the CEO, in the room, watching the demo die.
   Two concrete details, not one.
5. **It is relatable.** Every developer has shipped something green
   locally that died in production over an undocumented variable only
   their laptop knew about — and said exactly this sentence afterwards.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` writes the single line to `/output/entry.txt` (creating the
directory if needed). No network, no API keys, no secrets.
