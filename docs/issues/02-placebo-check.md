# 2 · Add a placebo check

**Kind:** feature

The estimate compares the treated product with the control before and after a price change. If the two were
already drifting apart **before** the change, the estimate reads that drift as an effect of the price.

A standard check is a **placebo**: run the same estimate on a fake change date where no price moved. If the fake
change shows an effect, the real estimate cannot be trusted.

Add it:

- the fake change date is **one window before** the real one (the window length the event already uses), so the
  fake before and after windows both end at the real change date;
- read the fake change with exactly the same method as the real one (same cells, same habit reweighting);
- express it as the elasticity the fake change would show: its log difference in differences divided by the
  real price change's `log(price_after / price_before)`;
- the placebo **passes** when that value is within **±0.25**;
- add `placebo_elasticity` and `placebo_pass` to the result of `estimate()`, and show them in the command-line
  table;
- an event whose placebo cannot be read (for example, no data that far back) must not pass.

**Done when:**
- the check is in `estimate()` and shown by `python -m elasticity`;
- tests cover a passing placebo, a failing one (a pre-existing drift), and one that cannot be read;
- `python -m unittest` passes;
- the README describes the check;
- the pull request says which price changes in the data pass and which fail, and what that means for their
  elasticities.

If you think ±0.25 or the window choice is wrong, say so in the pull request, but implement the rule as written.
