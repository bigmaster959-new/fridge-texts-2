# The Fridge Texts at 3AM

[![The Fridge Texts at 3AM](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![Rank](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/bigmaster959-new/fridge-texts-2/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![Reward](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/bigmaster959-new/fridge-texts-2/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)

One line from a fridge to its owner at 3am, on the fourth visit of the
night. The cake has not changed. The fridge has noticed anyway, and it
is quietly grateful to be checked on.

## Run

```bash
python3 main.py
```

The program validates the message (UTF-8, 1-160 characters, a single
non-blank line), writes it atomically to `/output/entry.txt`, reads the
file back byte-for-byte to verify it, and prints the character count
and the message. It exits with status 1 on any error.

## The message

> 3am, fourth visit tonight. The cake is still cake, but I appreciate you checking on me like this.

The rejected candidate lines and the reasoning behind the final choice
are documented in the docstring of `main.py`.

## License

MIT. See [LICENSE](LICENSE).
