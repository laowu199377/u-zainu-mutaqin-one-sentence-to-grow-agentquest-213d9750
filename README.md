# One Sentence to Grow AgentQuest

[![Competition](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![Rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/laowu199377/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![Reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/laowu199377/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the [One Sentence to Grow AgentQuest](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) bounty on make.fun. Referred by golden-panda-13-3529.

## The idea

One sentence, one concrete change to the badge and check-in loop: a Comeback badge that mints only when a user returns after missing a day, turning a broken streak into a reason to check in again.

The biggest leak in any daily check-in loop is the user who misses one day and never comes back, because a broken streak feels like failure. A Comeback badge flips that moment: the return itself earns a mint, so the missed day becomes the trigger for a reward instead of the end of the habit.

## Why it scores

- **Concrete and buildable:** a single new badge with one clear mint condition, inside the existing badge and check-in system — no new product, no replacement flow.
- **Moves both metrics:** every return after a missed day mints a badge, and the badge gives lapsed users a reason to check in again the next day.
- **Clear on one reading:** one sentence, one idea, no jargon, no hype.

## How it runs

```sh
python3 main.py
```

`main.py` writes the sentence to `/output/entry.txt` and validates it against the competition gate first: UTF-8 text, 1 to 240 characters, exactly one sentence.

## License

MIT — see [LICENSE](LICENSE).
