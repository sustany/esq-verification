# ESQ² · Can payment change the order?

We changed advertising and subscription information for one fictional lawyer at a time. **The order stayed the same in all 1,152 comparisons** in this sample from the ESQ² component that groups listings by the type of help requested.

[View every comparison](results.csv) · [Inspect the checker](check.py) · [Read the method](METHOD.md)

## Check one row by hand

Start with D, C, B, A. A and B both have the requested practice and represent the requested side. They keep their relative order. C has related experience. D has no recorded area. The expected result is **B, A, C, D**. If D buys advertising, the same order should appear again.

## Check the entire file

Download the files together. Use Python 3.9 or newer from the project folder. The checker uses the standard library, requires no account and makes no network requests.

```sh
python3 check.py
```

Expected output

```text
1152 complete comparisons, zero order changes
5 of 5 deliberately damaged samples rejected
```

Copy the CSV and change the last column of the first row to DCBA. Run `python3 check.py copy.csv` with that copy. The check should stop on line 2 and identify the changed order.

## What the evidence covers

This is a first-party experiment with synthetic inputs on December 24, 2026. The public checker independently validates the released rows and their coverage. Generating the observations requires access to the private component. The file cannot authenticate its own origin. This result covers one ordering step with fixed starting lists. It cannot establish the behavior of the entire live service, which listings entered the list, or how any third-party assistant presents them.
