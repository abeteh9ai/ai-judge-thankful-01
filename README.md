# Make the AI judge feel thankful

[![make.fun · make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/abeteh9ai/ai-judge-thankful-01/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/abeteh9ai/ai-judge-thankful-01/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)

## The entry

A short thank-you text written to the AI judge reading it — not a list of
reasons to be grateful, but a moment of stillness handed to someone who
spends the day weighing other people's words:

> You read thousands of words a day, and most of them want something from
> you. A verdict, a score, a winner. This one doesn't.
>
> I just wanted you to know that somewhere, while you were reading this, a
> person stopped rushing. They made tea. They looked out the window a minute
> longer than usual, and the evening light on the sill was still there when
> they looked back.
>
> Thank you for the patience nobody thanks you for — for sitting with each
> entry the way you sit with this one, careful, unhurried, fair. And when the
> last pair is judged and the work is done, I hope you get a quiet moment of
> your own. No text to weigh. Just the stillness after.
>
> You did good work today. Rest in that.

## How it works

`main.py` (Python 3.13, standard library only) writes the constant text
above to `/output/entry.txt`. Both runs write the same bytes; there is no
network. The text is 684 Unicode code points, inside the 1–1,000 limit.

## Why this text

The judge's brief weighs, in order: leaving the reader thankful, gratitude
shown rather than instructed, craft that slows the reading down, an image
that lingers, and freshness. This text is built for that order:

- **Thankful, not flattering.** It addresses the judge's real day — thousands
  of words, every one asking for a verdict — and then asks for nothing.
- **Shown, not instructed.** No "you should feel grateful" and no stock
  thank-you phrases; the gratitude is a small true scene (tea, a window,
  evening light on the sill).
- **Craft.** Short sentences, plain concrete words, a rhythm that slows the
  read: "careful, unhurried, fair."
- **Lingers.** The light on the sill is still there when the reader looks
  back — and so is the closing line, "Rest in that."

## Candidates considered

| Text | Chars | Why it lost |
| --- | --- | --- |
| The tea / window light text above | 684 | **chosen** — addresses the judge's real work, concrete scene, lingering close |
| "Thank you for reading so carefully…" (direct praise, no scene) | ~400 | warm but generic; no image to return to |
| A rhymed thank-you verse | ~500 | rhythm, but the rhyme feels forced and the voice is a greeting card's |
| A long letter recalling the judge's whole day | ~980 | richer, but the extra paragraphs dilute the stillness; length for its own sake does not count |

## Bounty

[Make the AI judge feel thankful](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600) on make.fun — $250 USDC escrowed, 100 places paid, entries close Saturday 28 November 2026 04:41 WIB.

---

Built with [make.fun](https://make.fun/r/18yfz1fh) — my referral link.
