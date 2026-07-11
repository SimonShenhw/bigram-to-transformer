# AI Use Summary

**Tool used**: Claude (Anthropic, Claude Code environment).
This document honestly describes what AI did and what I (Shen Haowei) did myself, as required
by the assignment.

## How the AI was used

**1. Project framework — co-designed through discussion.**
I asked Claude to first *discuss* the project framework before writing any code. Together we
settled the key design decisions, with me approving or adjusting each one:

- dataset choice (Tiny Shakespeare, chosen for its published reference numbers that let us
  sanity-check our implementation);
- character-level rather than token-level modeling, and why;
- LSTM as the non-transformer model (rather than vanilla RNN or feedforward);
- the **fair-comparison protocol**: identical data/split/vocab, identical batch and context
  size, identical fixed 5000-step budget, identical fixed evaluation batches, identical
  generation protocol, parameter-matching LSTM and transformer at ~1M;
- the appendix experiment separating **capacity from architecture** by scaling both
  architectures to ~10M parameters (this direction I explicitly picked from the options
  Claude laid out).

**2. Code — drafted by AI to the agreed spec, reviewed by me.**
Claude wrote the initial implementation of the notebook (data pipeline, the three models, the
shared training harness, evaluation, plots) following the framework above, in the style of
Karpathy's nanoGPT lecture material. The bilingual explanatory comments were part of my
requirements: every part must be annotated in detail so a reader can follow the source code.

**3. Explanations — AI-drafted, checked against my own understanding.**
The markdown explanations in the notebook (what the bigram ignores, why LSTM still struggles
with long dependencies, what each transformer component does) were drafted by Claude and
reviewed by me against the course material.

**4. Reflection — my draft, AI-checked and polished.**
I wrote the reflection as a structured Chinese draft: I chose the thesis, selected and
interpreted each piece of evidence, explained the attention mechanism from memory as a
self-test, and wrote the personal takeaways. Claude then fact-checked my draft and corrected
several technical overclaims before translating it into the polished English in
`reflection.md` — e.g. I had attributed the scaled-up LSTM's failure to "representation
bottleneck / gradient instability," where the training curves actually show plain overfitting
(train 0.46 vs val 2.04), and I had said attention "removes time dependency" without limiting
that claim to training (generation is still autoregressive). Having those corrections pointed
out was itself part of what I learned.

## What I did myself

- Set the project constraints and made every framework decision listed above.
- Ran the full notebook end to end on my own machine and reviewed the outputs; verified the
  results (e.g. the neural bigram converging to the count-based analytic value ≈2.48, and the
  10M transformer's val loss ≈1.49 matching published nanoGPT references).
- Drafted the entire reflection myself (thesis choice, evidence interpretation, mechanism
  explanation written from memory, personal takeaways); the English in `reflection.md` is an
  AI-polished translation of my draft, with the technical corrections described above.

## What I understood vs. what I relied on AI for

I can rewrite the bigram model and the shared training loop from scratch unaided. I understand
the QKV mechanism and why path length matters — I explained both from memory in my reflection
draft, and the explanation survived fact-checking with only wording-level fixes. What I relied
on AI for was speed (turning the agreed design into working code in one pass), catching my
misattribution of the scaled-up LSTM's failure mode, and English polish.
