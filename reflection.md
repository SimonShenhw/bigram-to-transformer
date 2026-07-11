# Final Reflection

> **Instructor's question:** After comparing bigram, non-transformer, and transformer models,
> what do you think makes transformers powerful for language modeling?

This comparison changed what I expected the answer to be. Going in, I assumed the transformer
would simply win on the headline metric. It did not: at matched capacity (~1M parameters), the
LSTM essentially tied it on validation loss (1.523 vs 1.513). What I now think is that the
transformer's power lives mostly in things that average cross-entropy is nearly blind to.
Character-level loss is dominated by local regularities — spelling, frequent character
combinations — so a model can score well on it while failing at document structure. The bigram
made the mirror-image point just as clearly: with a one-character context it plateaued at 2.52,
essentially at its information-theoretic floor (count-based reference: 2.48). No optimizer or
parameter count can rescue an architecture whose input simply carries too little information.

Three observations from my own results convinced me:

**Structure, not spelling.** At near-identical loss, the transformer preserved the play's
long-range format far better: 36.4% vs 18.5% well-formed speaker lines, and a consistent cast
of characters from the same play within a single sample. The attention maps show *how*: early
blocks learned local, near-diagonal attention, while deeper blocks learned to look back at
`ROMEO:`-style anchor positions — nobody told the model that speaker tags matter; that
hierarchy emerged from data alone.

**Hardware fit.** With identical data and budget, the transformer trained ~1.6× faster. During
training, attention has no sequential dependency across the time dimension — the whole context
window turns into parallel matrix multiplications — while recurrence must walk the sequence
step by step, so its time axis cannot be parallelized. (Generation remains autoregressive for
both.)

**Scaling behavior.** Scaled roughly 10×, the two architectures diverged sharply: the LSTM
overfit catastrophically under the fixed budget (best val 1.468 mid-training, final 2.039),
while the transformer stayed stable and improved to 1.491. Part of this is regularization
structure — dropout at every attention matrix and feedforward layer, versus a single
inter-layer dropout site in `nn.LSTM` — but being easy to regularize is itself a property of
the architecture.

Mechanistically, I read attention as *data-dependent routing*. Each position emits a query
("what am I looking for?"); every earlier position offers a key ("what do I contain?") and a
value ("the content I carry"). The softmax over query–key dot products produces mixing weights
that change with the input — unlike a conventional layer, whose weights are fixed after
training regardless of what the input says. Just as important, information from k steps back
no longer has to survive k recurrent updates squeezed through a fixed-size hidden state, where
it tends to decay or get overwritten: any two positions are one matrix multiplication apart,
which also keeps the gradient path between them short.

Two personal takeaways. First, nearly identical losses produced visibly different text — the
LSTM's samples were locally well-spelled but structurally adrift, while the transformer held
the script format — so I no longer treat a single scalar loss as the final word on a generative
model; structural metrics belong in the evaluation. Second, if I redid the project, I would
replace the character vocabulary with a small BPE subword tokenizer (~2K merges) to watch how
the bigram transition table sparsifies as the vocabulary grows, and to test whether coarser
tokens effectively extend the LSTM's usable context; I would also try BF16 mixed-precision
training to see how much of the throughput gap between the two architectures persists.
