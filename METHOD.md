# How the comparison works

[Read the result](README.md) · [Open the observations](results.csv)

## Design

Four requests cover a tenant, landlord, employee and employer. In each request the fictional records were built for that side of the matter. Each listing was marked active in California. No real name or matter was used.

| Record | Facts kept constant |
| --- | --- |
| A and B | Exact practice fit and current confirmation that the lawyer handles the requested side. Equal strength. |
| C | Related practice without confirmation of the side. |
| D | No recorded practice match or confirmation of the side. |

All 24 possible starting orders were used. For each order, the experiment changed one of four records. Three changes were tested separately, turning on advertising, turning on an active paid subscription, or turning on both. The initial record omitted those commercial fields. Four roles × 24 orders × four records × three changes gives 1,152 paired observations from 96 starting cases. These are related checks, not independent samples of clients or searches.

## Reading the file

Each row contains the request type, starting order, changed record, change, observed order before and observed order after. The checker expects A and B first in their original relative order, followed by C and D. It rejects a missing comparison, duplicate key, unexpected case, incorrect starting result, dropped listing or changed order.

The checker deliberately tries five damaged copies in memory. It promotes D, drops one lawyer, duplicates one comparison, deletes another and supplies the same incorrect result on both sides. The original file stays unchanged.

## How to challenge the result

Suggest a fictional case with a different side, evidence quality or starting order. Explain what should stay fixed and what you expect to change. Keep private matters and client identity out of the report. Additional cases require a new run. A third party with access to the original component would need to regenerate the rows to verify their provenance.
