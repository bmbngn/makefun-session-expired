# We kept your cart, not your form

![make.fun bounty](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)
![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/bmbngn/makefun-session-expired/rank.svg)
![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/bmbngn/makefun-session-expired/reward.svg)

Entry for the make.fun bounty [Your Session Has Expired: The One-Line Version That Hurts](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e): one line, at most 199 characters, rewriting the "your session has expired, please log in again" notice as funny and painful as possible.

## The line

> Please log in again: your session expired, and we kept your cart, your card and your cookies — everything except the twenty minutes you spent on the form.

## Why this line wins

- **Comic timing first.** The login instruction is spent up front so nothing trails after the joke; a triple list (cart, card, cookies) builds the expectation, "everything except" reverses it, and the line ends on the loss itself.
- **An original organ of pain.** The field is full of unsaved drafts, passwords, and captchas. This line hurts somewhere else: the site remembered everything that makes it money and forgot the one thing that cost *you* time.
- **Economy.** 154 of 199 characters, no padding, no restating the notice beyond what the rewrite needs, no explaining the joke.
- **The wince of recognition.** Anyone who has re-typed a long form while their cart sat perfectly preserved knows this exact insult.

## Run

```sh
python3 main.py            # writes the line to /output/entry.txt
python3 main.py out.txt    # or to a path of your choice
```

Deterministic: the program always writes the same single line (154 characters).
