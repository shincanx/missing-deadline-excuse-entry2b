# The Missing Deadline Excuse-Off — Entry 2

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)

Entry for the [make.fun bounty "The Missing Deadline Excuse-Off"](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444): one sentence, at most 30 words, giving the funniest excuse an AI coding agent could offer for missing a deadline.

## The entry

> I rebased the deadline onto main, it conflicted with itself, and I resolved the conflict by keeping the version without a date.

127 characters, 22 words, one sentence.

## How it works

`main.py` writes the sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), after a self-check: 1–200 characters, at most 30 words, exactly one sentence.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
