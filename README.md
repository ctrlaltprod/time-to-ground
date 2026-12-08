# Thinking vs. speed in GUI agents: checking the numbers

Inspired by: **"Time to Ground: Can GUI Grounding Match Human Efficiency?"**
(Dang et al., arXiv:2611.41659) - https://arxiv.org/abs/2611.41659

This repo is part of the *Papers to Prod* series: read an AI paper, then check
the claim with code you can run in a few seconds.

## The claim (paper says)

The paper builds ScreenSpot-Efficiency: 9,160 GUI tasks timed against 11 human
experts. For Qwen3.5-9B, turning thinking on:

| | default | thinking |
|---|---|---|
| finds the right spot (acc-S) | 28.6% | 34.5% |
| right spot *and* on time (acc) | 21.7% | 20.2% |
| mean latency | 0.74 s | 53.90 s |

Its efficiency score (H-GATE) drops by 7.7 to 25.0 points in all three
default-vs-thinking pairs shown in Table 2.

## What this repo does

`ground_check.py` reads the numbers from Table 2 (typed into
`data/table2_screenspot_efficiency.csv`) and recomputes the deltas: the latency
ratio, the accuracy changes and the H-GATE drop for each pair.

```
python3 ground_check.py
python3 -m pytest        # optional: asserts the numbers match the paper text
```

## What this repo does NOT do

- It does not run any model or reproduce the benchmark. Every number is the
  paper's, copied by hand. Check the CSV against Table 2 yourself.
- Three pairs is a small sample, and the paper reports the rest in its appendix.
- Latency depends on the paper's hardware (H200 GPUs). Your numbers will differ.

## License note

The paper is CC BY-NC-SA. This repo only restates a few published numbers with
credit. Code is MIT.
