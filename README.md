# Old or new tax regime? A free checker for salaried Indians

We're The Salaried Indian. We're building one home for everything a salaried Indian has to decide: money, career and mind. A salaried Indian founded it and runs it.

This is our first open tool. Type your salary, and it shows which tax regime costs you less in FY 2026-27. It's free, needs no login, and nothing you type leaves your phone.

### [Open the checker](https://thesalariedindian.github.io/tax/)

<img src="answer.png" width="300" alt="The checker's answer for a ₹20 lakh salary: the new regime saves ₹26,000 a year">

## What it does

- Works out your income tax in both regimes for FY 2026-27 (April 2026 to March 2027).
- Shows how much you'd have to claim for the old regime to win.
- Counts the common claims: rent (HRA), 80C, health insurance, home loan interest, your own NPS and education loan interest.
- Shows its working, so you can check every step.

It's for a resident under 60, on salary up to ₹50 lakh, with no other income. It leaves out professional tax, capital gains and employer NPS.

## How we check it

We check the sums against a second version, written separately in Python. The last run covered 20,011 cases with none wrong.

```
python3 test.py
```

You need Python 3 and Node. There's nothing to install or build. The whole tool is one file, `index.html`.

## When the rules change

The year's slabs and limits sit in `RULES` and `CAP`, in the script inside `index.html`. When the Budget changes the rules, we update the tool, test it again and publish.

## Found a wrong answer?

[Open an issue](https://github.com/thesalariedindian/tax/issues). Use made-up numbers, never your real salary. Tell us what the page said, what you expected, and the rule behind it if you know it.

## Licence

The code is under the [MIT licence](LICENSE). Our name and logo aren't part of it.

For education only. Not tax or investment advice. Check with a tax professional before you act.

[Monday letter](https://thesalariedindian.substack.com) · [Instagram](https://www.instagram.com/the.salaried.indian/) · [YouTube](https://www.youtube.com/@TheSalariedIndian)
