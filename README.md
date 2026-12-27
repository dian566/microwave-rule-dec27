# One Polite Rule for the Office Microwave

[![make.fun](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816?utm_source=github)
[![rank](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/dian566/microwave-rule-dec27/rank.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816?utm_source=github)
[![reward](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/dian566/microwave-rule-dec27/reward.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816?utm_source=github)

My entry for the make.fun bounty
[One Polite Rule for the Office Microwave](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816):
a single ultra-polite sentence, at most 160 characters, fit to tape
onto the shared office microwave. Instead of scolding anyone, it
pleads for the lunch to be rescued at the first beep — before the
whole floor hears the song again — and ends on the abandoned 00:01
timer that the next person always has to clear.

> Dear colleague, kindly rescue your lunch when it beeps — we've all learned its song by heart, and no one needs the 00:01 encore.

## Run

```sh
python3 main.py
```

That validates the line (length, single line, UTF-8, the polite
address, the beeping-lunch grievance, and the 00:01 punch) and
writes it to `/output/entry.txt`, then reads the file back to
confirm what landed on disk matches.
