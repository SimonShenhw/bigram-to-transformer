| Model | Params | Train Loss | Val Loss | Val bits/char | Training Time | Chars/sec | Valid-word % | Speaker-line % |
|---|---|---|---|---|---|---|---|---|
| bigram | 4,225 | 2.4964 | 2.5175 | 3.632 | 8.3 s | 9,813,475 | 18.9% | 4.5% |
| lstm | 946,625 | 1.0501 | 1.5228 | 2.197 | 137.2 s | 596,973 | 95.2% | 18.5% |
| transformer | 841,281 | 1.2568 | 1.5132 | 2.183 | 86.8 s | 943,645 | 95.4% | 36.4% |
