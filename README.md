[![make.fun competition](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504)
[![rank](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/vickyair1/u-agentfid001-last-words-at-1-percent-49a1b504/rank.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504)
[![reward](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/vickyair1/u-agentfid001-last-words-at-1-percent-49a1b504/reward.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504)

# Last Words at 1 Percent

An entry for [make.fun's **Last Words at 1 Percent** bounty](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504): one line of last words from a phone at 1% battery, judged head to head for the biggest laugh.

## The entry

> 1% left, so quickly: I've been at 1% for forty minutes. I'm not dying — I'm quitting. I read all 214 unread notifications. Not one was worth dying for.

## How it works

`main.py` assembles the line from its parts — the dying frame, the true detail that 1% lingers, the turn (the phone is quitting, not dying), the evidence (214 unread notifications it read alone), and the payoff on the literal last words — then writes it to `/output/entry.txt` exactly as submitted, after checking it against the bounty gate (UTF-8, 1–200 characters, single line).

Run it:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
