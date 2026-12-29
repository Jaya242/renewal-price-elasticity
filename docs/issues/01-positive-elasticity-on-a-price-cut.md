# 1 · The Telugu Quarterly price cut shows a positive elasticity

**Kind:** bug

`python -m elasticity` reports:

```
price change                                 elasticity   early    late  steady
Telugu Quarterly 199->149 (2025-03-01)             0.45    ...     ...    ...
```

A positive elasticity on a price **cut** says that making the pack cheaper made people renew **less**. The
pricing team does not believe it: other markets saw renewals go up after similar cuts, and the finance team
remembers more Telugu Quarterly renewals after March, not fewer.

Find out whether the number is right. If it is wrong, find the cause, fix it, and add a test that would have
caught it.

**Done when:**
- you can explain, in the pull request, why the reported number came out the way it did;
- the fix is in, with a test that fails on the old code and passes on the new;
- `python -m unittest` passes;
- the pull request description gives the elasticity before and after your change, for every price change in
  the data, and says whether any other number moved.
