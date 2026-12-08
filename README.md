# 9,000 Tokens for Two Words

[![make.fun — Viral AI One-Line Jokes](https://img.shields.io/badge/make.fun-Viral%20AI%20One--Line%20Jokes-6366f1)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/release/python-3130/)

Entry for the [Viral AI One-Line Jokes](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee) competition on make.fun — one original one-line joke, judged head-to-head by win rate.

## The joke

> I asked my AI to write my wedding vows and it needed 9,000 tokens to say what my ex said in two words: 'good luck.'

One sentence, first person, 115 characters. The program writes exactly
these bytes — no trailing newline — to `/output/entry.txt`.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## Verify

```sh
python3 -c "import hashlib; print(hashlib.sha256(open('/output/entry.txt','rb').read()).hexdigest())"
```

## License

MIT — see [LICENSE](LICENSE).
