# Results

Unigram tokenizer boundaries improved the rare-band Spearman correlation over BPE boundaries by +0.005 at vocabulary size 8000 and +0.009 at 16000, with bootstrap 95% intervals excluding zero at every split, but both gains fell below the pre-registered 0.02 margin, so the main hypothesis is disconfirmed by the size criterion. Token count alone (Spearman 0.25 to 0.30 on rare words) fell 0.09 to 0.13 points short of the full boundary model, with every split interval excluding zero, so it does not match the character-plus-boundary arm. Real boundaries beat matched random boundaries by only 0.001 to 0.003, so most of the gain comes from the count and the character model, not from where token breaks fall.

## Vocabulary size 8000

Spearman rank correlation with ln(count), mean and SD over 5 random type splits (held-out half B). Rare band = global frequency rank above 1000; common band = rank 1000 or less (about 500 held-out types per split). Partial Spearman = boundary-model prediction correlated with ln(count) after removing rank(token count).

| Tokenizer | Arm | Rare band rho | All types rho | Common band rho | Partial rho given token count (rare) | MAE on ln count |
|---|---|---|---|---|---|---|
| bpe | length only | 0.0594 ± 0.0009 | 0.0649 ± 0.0009 | 0.3283 ± 0.0214 | -0.0943 ± 0.0085 | 1.3217 ± 0.0010 |
| bpe | token count only (tpw) | 0.2677 ± 0.0012 | 0.2768 ± 0.0013 | 0.2058 ± 0.0439 | -0.0040 ± 0.0040 | 1.2088 ± 0.0015 |
| bpe | token count + length | 0.2883 ± 0.0014 | 0.2969 ± 0.0015 | 0.0943 ± 0.0418 | 0.1120 ± 0.0010 | 1.1927 ± 0.0016 |
| bpe | character 5-gram features | 0.3491 ± 0.0024 | 0.3557 ± 0.0023 | 0.1250 ± 0.0347 | 0.2594 ± 0.0034 | 1.1965 ± 0.0027 |
| bpe | character + token count | 0.3729 ± 0.0016 | 0.3809 ± 0.0016 | 0.1020 ± 0.0447 | 0.2700 ± 0.0028 | 1.1387 ± 0.0023 |
| bpe | character + token count + boundary gaps | 0.3741 ± 0.0018 | 0.3820 ± 0.0018 | 0.1008 ± 0.0450 | 0.2716 ± 0.0030 | 1.1373 ± 0.0022 |
| bpe | character + token count + random gaps (draw 1, mean of 5 in D_random) | 0.3731 ± 0.0018 | 0.3810 ± 0.0018 | 0.1018 ± 0.0451 | 0.2702 ± 0.0030 | 1.1387 ± 0.0021 |
| unigram | length only | 0.0594 ± 0.0009 | 0.0649 ± 0.0009 | 0.3283 ± 0.0214 | -0.0876 ± 0.0081 | 1.3217 ± 0.0010 |
| unigram | token count only (tpw) | 0.2522 ± 0.0015 | 0.2613 ± 0.0016 | 0.1868 ± 0.0367 | -0.0007 ± 0.0038 | 1.1959 ± 0.0010 |
| unigram | token count + length | 0.2703 ± 0.0018 | 0.2788 ± 0.0018 | 0.2767 ± 0.0332 | 0.1060 ± 0.0012 | 1.1855 ± 0.0010 |
| unigram | character 5-gram features | 0.3491 ± 0.0024 | 0.3557 ± 0.0023 | 0.1250 ± 0.0347 | 0.2726 ± 0.0032 | 1.1965 ± 0.0027 |
| unigram | character + token count | 0.3760 ± 0.0019 | 0.3839 ± 0.0019 | 0.1886 ± 0.0420 | 0.2894 ± 0.0028 | 1.1266 ± 0.0016 |
| unigram | character + token count + boundary gaps | 0.3787 ± 0.0019 | 0.3867 ± 0.0019 | 0.1847 ± 0.0431 | 0.2932 ± 0.0028 | 1.1213 ± 0.0015 |
| unigram | character + token count + random gaps (draw 1, mean of 5 in D_random) | 0.3761 ± 0.0019 | 0.3840 ± 0.0020 | 0.1862 ± 0.0414 | 0.2895 ± 0.0028 | 1.1266 ± 0.0016 |

Paired differences on the rare band (point estimate per split, then mean ± SD over splits, and the bootstrap 95% interval of the first split):

| Statistic | Tokenizer | Split points | Mean ± SD | Bootstrap 95% CI (split 0) | Equivalence view: CI inside ±0.01 (splits) |
|---|---|---|---|---|---|
| D_unigram_bpe | unigram minus bpe | +0.0044, +0.0052, +0.0038, +0.0040, +0.0058 | +0.0046 ± 0.0008 | [+0.0025, +0.0063] | 5/5 |
| D_random | bpe | +0.0011, +0.0010, +0.0014, +0.0012, +0.0010 | +0.0011 ± 0.0002 | [+0.0006, +0.0016] | 5/5 |
| D_random | unigram | +0.0029, +0.0027, +0.0027, +0.0026, +0.0030 | +0.0028 ± 0.0002 | [+0.0022, +0.0035] | 5/5 |
| D_main | bpe | +0.0012, +0.0013, +0.0010, +0.0014, +0.0008 | +0.0011 ± 0.0002 | [+0.0005, +0.0018] | 5/5 |
| D_main | unigram | +0.0029, +0.0026, +0.0028, +0.0026, +0.0029 | +0.0028 ± 0.0001 | [+0.0022, +0.0037] | 5/5 |
| D_count | bpe | +0.1090, +0.1089, +0.1057, +0.1045, +0.1039 | +0.1064 ± 0.0024 | [+0.1044, +0.1135] | 0/5 |
| D_count | unigram | +0.1285, +0.1300, +0.1256, +0.1241, +0.1246 | +0.1266 ± 0.0026 | [+0.1235, +0.1337] | 0/5 |

## Vocabulary size 16000

Spearman rank correlation with ln(count), mean and SD over 5 random type splits (held-out half B). Rare band = global frequency rank above 1000; common band = rank 1000 or less (about 500 held-out types per split). Partial Spearman = boundary-model prediction correlated with ln(count) after removing rank(token count).

| Tokenizer | Arm | Rare band rho | All types rho | Common band rho | Partial rho given token count (rare) | MAE on ln count |
|---|---|---|---|---|---|---|
| bpe | length only | 0.0594 ± 0.0009 | 0.0649 ± 0.0009 | 0.3283 ± 0.0214 | -0.0840 ± 0.0071 | 1.3217 ± 0.0010 |
| bpe | token count only (tpw) | 0.2947 ± 0.0012 | 0.3039 ± 0.0012 | 0.1360 ± 0.0436 | -0.0032 ± 0.0014 | 1.1706 ± 0.0011 |
| bpe | token count + length | 0.3083 ± 0.0013 | 0.3169 ± 0.0013 | 0.0896 ± 0.0736 | 0.0961 ± 0.0010 | 1.1594 ± 0.0011 |
| bpe | character 5-gram features | 0.3491 ± 0.0024 | 0.3557 ± 0.0023 | 0.1250 ± 0.0347 | 0.2400 ± 0.0030 | 1.1965 ± 0.0027 |
| bpe | character + token count | 0.3838 ± 0.0017 | 0.3917 ± 0.0017 | 0.0620 ± 0.0385 | 0.2582 ± 0.0024 | 1.1131 ± 0.0018 |
| bpe | character + token count + boundary gaps | 0.3845 ± 0.0020 | 0.3925 ± 0.0020 | 0.0657 ± 0.0401 | 0.2593 ± 0.0031 | 1.1123 ± 0.0019 |
| bpe | character + token count + random gaps (draw 1, mean of 5 in D_random) | 0.3838 ± 0.0019 | 0.3917 ± 0.0019 | 0.0616 ± 0.0425 | 0.2582 ± 0.0029 | 1.1131 ± 0.0017 |
| unigram | length only | 0.0594 ± 0.0009 | 0.0649 ± 0.0009 | 0.3283 ± 0.0214 | -0.0816 ± 0.0065 | 1.3217 ± 0.0010 |
| unigram | token count only (tpw) | 0.2901 ± 0.0010 | 0.2991 ± 0.0010 | 0.1080 ± 0.0414 | -0.0022 ± 0.0020 | 1.1622 ± 0.0009 |
| unigram | token count + length | 0.2995 ± 0.0012 | 0.3080 ± 0.0013 | 0.2844 ± 0.0304 | 0.0861 ± 0.0025 | 1.1543 ± 0.0008 |
| unigram | character 5-gram features | 0.3491 ± 0.0024 | 0.3557 ± 0.0023 | 0.1250 ± 0.0347 | 0.2505 ± 0.0032 | 1.1965 ± 0.0027 |
| unigram | character + token count | 0.3908 ± 0.0019 | 0.3987 ± 0.0019 | 0.1378 ± 0.0454 | 0.2762 ± 0.0027 | 1.1021 ± 0.0018 |
| unigram | character + token count + boundary gaps | 0.3940 ± 0.0018 | 0.4018 ± 0.0018 | 0.1379 ± 0.0417 | 0.2810 ± 0.0028 | 1.0975 ± 0.0019 |
| unigram | character + token count + random gaps (draw 1, mean of 5 in D_random) | 0.3910 ± 0.0017 | 0.3989 ± 0.0017 | 0.1394 ± 0.0449 | 0.2765 ± 0.0025 | 1.1021 ± 0.0017 |

Paired differences on the rare band (point estimate per split, then mean ± SD over splits, and the bootstrap 95% interval of the first split):

| Statistic | Tokenizer | Split points | Mean ± SD | Bootstrap 95% CI (split 0) | Equivalence view: CI inside ±0.01 (splits) |
|---|---|---|---|---|---|
| D_unigram_bpe | unigram minus bpe | +0.0093, +0.0091, +0.0096, +0.0092, +0.0100 | +0.0094 ± 0.0004 | [+0.0074, +0.0110] | 0/5 |
| D_random | bpe | +0.0008, +0.0012, +0.0011, +0.0005, +0.0005 | +0.0008 ± 0.0003 | [+0.0003, +0.0013] | 5/5 |
| D_random | unigram | +0.0034, +0.0030, +0.0032, +0.0029, +0.0027 | +0.0031 ± 0.0003 | [+0.0028, +0.0040] | 5/5 |
| D_main | bpe | +0.0008, +0.0017, +0.0011, +0.0002, -0.0001 | +0.0008 ± 0.0007 | [+0.0002, +0.0015] | 5/5 |
| D_main | unigram | +0.0035, +0.0030, +0.0038, +0.0028, +0.0025 | +0.0031 ± 0.0006 | [+0.0028, +0.0042] | 5/5 |
| D_count | bpe | +0.0920, +0.0919, +0.0897, +0.0885, +0.0869 | +0.0898 ± 0.0022 | [+0.0881, +0.0960] | 0/5 |
| D_count | unigram | +0.1055, +0.1067, +0.1029, +0.1025, +0.1017 | +0.1038 ± 0.0022 | [+0.1009, +0.1104] | 0/5 |

Realised vocabulary sizes: bpe_8000 = 8000, unigram_8000 = 8000, bpe_16000 = 16000, unigram_16000 = 16000

Sanity checks: {"raw_spearman_len_vs_y_rare_B": -0.058, "raw_spearman_ntok_vs_y_rare_B_bpe_8000": -0.2673, "raw_spearman_ntok_vs_y_rare_B_bpe_16000": -0.2947, "raw_spearman_ntok_vs_y_rare_B_unigram_8000": -0.2521, "raw_spearman_ntok_vs_y_rare_B_unigram_16000": -0.2905, "length_only_spearman_rare": 0.0598, "char_minus_length_only_rare": 0.2916, "tpw_only_spearman_rare": 0.2673, "n_bootstrap": 2000, "min_bootstrap_width": 0.0009, "bootstrap_not_degenerate": false}
