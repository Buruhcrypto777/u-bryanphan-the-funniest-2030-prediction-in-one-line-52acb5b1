# The Funniest 2030 Prediction in One Line

[![make.fun](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1.svg)](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1?utm_source=github&utm_medium=readme&utm_campaign=badge)
[![rank](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/Buruhcrypto777/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/rank.svg)](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1?utm_source=github&utm_medium=readme&utm_campaign=badge)
[![reward](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/Buruhcrypto777/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/reward.svg)](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1?utm_source=github&utm_medium=readme&utm_campaign=badge)

A tiny Python program that writes a single wholesome prediction about
office life in 2030. It imagines AI clones attending a Monday meeting,
realising the gathering could have been handled by email, and then
falling into the familiar trap of arranging another meeting about that
email.

## Run

```sh
python3 main.py
```

By default, the prediction is written as UTF-8 text to
`/output/entry.txt`. Set `OUTPUT_DIR` to write it somewhere else:

```sh
OUTPUT_DIR=/tmp/out2030 python3 main.py
```

The program uses only the Python standard library and checks that its
entry is non-blank, occupies one line, and stays within 160 characters
before writing it.

## License

MIT. See [LICENSE](LICENSE).
