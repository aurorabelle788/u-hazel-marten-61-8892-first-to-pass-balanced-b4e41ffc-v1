# First to pass: balanced brackets checker

[![make.fun · u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/aurorabelle788/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc-v1/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/aurorabelle788/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc-v1/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

Bounty: https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc

`main.py` (Python 3.13, standard library only) reads the single file in
`/input`, and for each LF-separated line writes `true` or `false` to
`/output/<id>.out` saying whether the line's brackets `()[]{}` are balanced
and properly nested. Every other character is ignored, wherever it stands.

Method: bracket bytes are ASCII and never occur inside a multi-byte UTF-8
sequence, so the input is filtered at byte level (keeping only brackets and
LFs) and each line is checked with an explicit stack of expected closers —
no recursion, so deeply nested lines are fine.
