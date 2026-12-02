# Status

## Status

| Package | State | Rating | Lifetime | Dispatch | Notes |
| --- | --- | --- | --- | --- | --- |
| P1 | landed | mechanical | shipped | ses_dcc027c67ffepjvIVyO7D0ksNr |  |
| P2 | landed | expert | shipped | ses_dcbfb24c9ffelIm0awsEUWM2AM | runs after P1: the gate judges the vocabulary P1 lands |
| PR1 | drafted | expert | persistent |  | dispatchable once P2 has landed |
| PB1 | drafted | expert | persistent |  | drafted from the review document |
| P3 | in progress | expert | shipped | ses_dcbe19859ffewfGJhd63bGQSq5 | runs before P4: the address file is their contract |
| P4 | dispatchable | expert | shipped |  | runs after P3, before P5 |
| P5 | dispatchable | mechanical | persistent |  | runs after P4: asserts P4's poll-joined payload |
