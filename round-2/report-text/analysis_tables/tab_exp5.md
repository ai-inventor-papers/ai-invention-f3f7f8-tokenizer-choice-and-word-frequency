| Arm | 8k Spearman | 8k 95% CI | 16k Spearman | 16k 95% CI |
|---|---|---|---|---|
| C0 character KN 5-gram only | 0.0887 | [0.0765, 0.1004] | 0.0887 | [0.0766, 0.1007] |
| C1 length + piece count, BPE | 0.1706 | [0.1587, 0.1825] | 0.1632 | [0.1516, 0.1740] |
| C1 length + piece count, unigram | 0.1369 | [0.1252, 0.1486] | 0.1294 | [0.1177, 0.1411] |
| C2 KN + length + piece count, BPE | 0.2232 | [0.2116, 0.2346] | 0.2055 | [0.1931, 0.2166] |
| C2 KN + length + piece count, unigram | 0.2035 | [0.1922, 0.2151] | 0.1889 | [0.1770, 0.2008] |
| C3 C2 + boundary gaps, BPE | 0.2273 | [0.2156, 0.2385] | 0.2111 | [0.1991, 0.2220] |
| C3 C2 + boundary gaps, unigram | 0.2059 | [0.1944, 0.2173] | 0.1900 | [0.1782, 0.2011] |
| C4 C2 + random cuts, BPE (mean of 5 seeds) | 0.2276 | n/a (mean of seeds) | 0.2147 | n/a (mean of seeds) |
| C4 C2 + random cuts, unigram (mean of 5 seeds) | 0.2048 | n/a (mean of seeds) | 0.1906 | n/a (mean of seeds) |

| Contrast | 8k point | 8k 95% CI | 16k point | 16k 95% CI |
|---|---|---|---|---|
| Unigram minus BPE, C3 (pre-registered) | -0.0214 | [-0.0298, -0.0126] | -0.0211 | [-0.0305, -0.0118] |
| Unigram minus BPE, C4 mean (exploratory) | -0.0228 | [-0.0310, -0.0143] | -0.0241 | [-0.0336, -0.0148] |
| BPE boundary gain over C2 | +0.0041 | [-0.0003, +0.0084] | +0.0056 | [+0.0014, +0.0100] |
| BPE random-cut gain over C2 | +0.0044 | [+0.0026, +0.0063] | +0.0092 | [+0.0074, +0.0109] |
| BPE boundaries over random cuts | -0.0003 | [-0.0039, +0.0033] | -0.0036 | [-0.0074, +0.0002] |
| Unigram boundary gain over C2 | +0.0024 | [-0.0023, +0.0070] | +0.0011 | [-0.0033, +0.0056] |
| Unigram random-cut gain over C2 | +0.0012 | [-0.0012, +0.0036] | +0.0016 | [-0.0009, +0.0041] |
| Unigram boundaries over random cuts | +0.0011 | [-0.0024, +0.0049] | -0.0005 | [-0.0040, +0.0030] |

- Placebo 8000: 200 permuted label sets, mean +0.00020, sd 0.00480, 2.5 to 97.5 percent -0.0090 to +0.0085, share at or above +0.02 0.000. Bootstrap on the placebo difference: -0.0003, CI [-0.0088, +0.0084].
- Placebo 16000: 200 permuted label sets, mean -0.00004, sd 0.00502, 2.5 to 97.5 percent -0.0107 to +0.0082, share at or above +0.02 0.000. Bootstrap on the placebo difference: +0.0103, CI [+0.0003, +0.0203].
