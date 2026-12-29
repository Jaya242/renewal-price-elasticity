# Contributing

Thanks for helping. Three issues are open, in `docs/issues/`:

| # | Issue | Kind |
|---|---|---|
| 1 | [The Telugu Quarterly price cut shows a positive elasticity](docs/issues/01-positive-elasticity-on-a-price-cut.md) | bug |
| 2 | [Add a placebo check](docs/issues/02-placebo-check.md) | feature |
| 3 | [Was the Telugu Yearly price rise worth it?](docs/issues/03-telugu-yearly-price-rise.md) | analysis |

## How to work

1. **Fork** this repository to your own account and keep your fork **private** if you can, or at least do not
   open pull requests against this repository.
2. For each issue, create a branch (`fix/positive-elasticity`, `feature/placebo`, `analysis/yearly-rise`) and
   open a **pull request inside your own fork**, from that branch into your fork's `main`. One issue, one pull
   request.
3. Send us the link to your fork when you are done.

## What a good pull request looks like

- **Small and focused**: it changes what the issue needs, nothing else. Do not reformat files you did not need
  to touch.
- **Tested**: a bug fix comes with a test that fails before the fix and passes after it; a feature comes with
  tests for its behaviour, including the edge cases. `python -m unittest` passes.
- **Explained**: the description says what was wrong (or what was asked), what you changed and why, how you
  checked it, and anything you are unsure about or chose not to do.
- **Honest about limits**: if a number could be wrong, say how and why.
- **Readable**: names that say what things are, comments where the why is not obvious, the existing style.

## Using AI tools

You may use any tools, AI assistants included. You are responsible for every line and every claim in your pull
requests, and we will ask you to walk us through them.

## Setup

```bash
pip install -r requirements.txt
python -m unittest
python -m elasticity
```
