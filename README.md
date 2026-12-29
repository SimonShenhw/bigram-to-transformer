# From Bigram to Transformer

**Comparing three language-model architectures on next-character prediction**
AAI6620 Midterm Project — Shen Haowei

---

## 1. What NLP task did I solve?

Character-level language modeling: **given previous text, predict the next character.**
All three models are trained on the same data for the same number of steps and evaluated the
same way, so they can be compared directly on this task. Their sizes differ, though, so not
every gap comes from *architecture* alone.

## 2. What dataset did I use?

**Tiny Shakespeare** (~1.1 MB of Shakespeare's plays, public domain, 65-character vocabulary).
It is included at `data/input.txt`; `data/get_data.py` re-downloads it if missing.

Why this dataset: it is small enough to train everything on a laptop or Colab, and it has
well-known published reference numbers (Karpathy's nanoGPT lecture), which let me
**sanity-check my implementation**: my count-based bigram gives val loss ≈ 2.48, and my 10M
transformer's best val loss is 1.4768, close to the 1.4697 in the nanoGPT README.

## 3. What three models did I compare?

| # | Model | Parameters | Context used |
|---|---|---|---|
| 1 | **Bigram** (`nn.Embedding(65, 65)` logit table) | 4,225 | exactly 1 character |
| 2 | **LSTM** (embedding 128 → 2-layer LSTM 256 → head) | 946,625 | 256-char window; carries its state forward when generating |
| 3 | **Small Transformer** (GPT-style: 4 layers × 4 heads, d=128) | 841,281 | 256-char window |

I chose an LSTM and a transformer with **similar parameter counts (~1M each)**.
In the appendix, I scale both up to ~10M parameters to see how the gap changes
under the same training budget (see §8).

## 4. How does each model work?

**Bigram.** The whole model is one 65×65 lookup table: row = current character, row content =
logits for the next character. It uses *only* the identity of the current character and ignores
everything before it — words, syntax, the play's structure. Its loss floor is the conditional
entropy of the bigram distribution itself; no amount of training or parameters can push past
that. I also implemented the classical **count-based** version (n-gram + Laplace smoothing) as
an analytic reference: it scores 2.4819 on the validation set, and the gradient-trained neural
bigram ends close to it, at 2.5175, still improving slightly when training stops.

**LSTM.** Reads text sequentially and maintains a hidden state (h, c): a *learned, fixed-size
summary of the entire prefix*. Gates (forget/input/output) control what to keep, mitigating
vanilla-RNN vanishing gradients. This buys real context — word spellings, local grammar, verse
line structure. It still struggles with long dependencies because (a) all history is squeezed
through a fixed-size bottleneck and old information gets overwritten, (b) information k steps
back must survive k sequential transformations, and (c) time steps cannot be parallelized
during training.

**Transformer.** A GPT-style decoder with all five required components: token embeddings
(*what* each char is), learned positional embeddings (*where* it is), causal multi-head
self-attention, a position-wise feedforward layer, and an output head — with residual
connections and pre-LayerNorm. The key idea: attention gives every position a **direct
connection** to every earlier position (path length 1, vs. up to 256 sequential steps in the
LSTM), and there is **no fixed-size bottleneck** — the whole context window stays addressable
at every layer.

Implementations are in [`Shen_Haowei_AAI6620_Midterm.ipynb`](Shen_Haowei_AAI6620_Midterm.ipynb),
with detailed bilingual (EN/中文) comments on every part.

## 5. Fair-comparison protocol

Identical for all models: same data and contiguous 90/10 split (validation = truly unseen
"future" text), same vocabulary, batch 64 × context 256, AdamW at the same learning rate,
**fixed 5000-step budget** (not train-to-convergence — the loss curves show each model's
plateau), the same fixed evaluation batches (seed 42), the same generation protocol (same
prompt, temperatures 0.8/1.0, 1000 chars, fixed seed), and training time measured excluding
evaluation on the same GPU (RTX 5090).

With NVIDIA CUDA, dropout runs on the GPU while batch sampling runs on the CPU, so resetting
the seed gives each model the same training batches in the same order. On CPU, dropout and
batch sampling share a random number generator, so the models see different training batches.
Evaluation batches stay fixed on both devices.

## 6. Results

Assignment-format summary (full metrics in [`results/results_table.md`](results/results_table.md)):

| Model | Train Loss | Val Loss | Training Time | Generated Text Quality | Notes |
|---|---|---|---|---|---|
| Bigram | 2.4964 | 2.5175 | 8.3 s | Low | matches analytic count-model reference (2.4819) |
| LSTM | 1.0501 | 1.5228 | 137.2 s | Medium | real words & verse lines; format drifts; overfits (train ≪ val) |
| Transformer | 1.2568 | 1.5132 | 86.8 s | High | stable speaker tags & dialogue structure |

![loss curves](results/loss_curves.png)

**Which model performed best?** Under the fixed-budget protocol, the transformer — best final
validation loss at matched parameters (1.5132 vs 1.5228) *and* it got there in ~60% of the
LSTM's training time, because attention parallelizes across the time dimension on GPU while
recurrence is inherently sequential. (On CPU this can flip — attention costs O(T²);
training-time conclusions are hardware-dependent.) One honest caveat the loss curves reveal:
the LSTM's *best-during-training* val loss (1.4810 at step 2500) actually beats the
transformer's final value — it then drifts upward as it overfits, while the transformer never
degrades. On loss alone the two ~1M architectures are close to a tie; the transformer's real
edge at this scale is **stability under continued training, speed, and structure retention**
(and, as §8 shows, scaling behavior).

**Which model trained fastest?** The bigram (≈8 s). Its curve flattens at a much higher loss,
although it was still creeping down at step 5000. That ceiling is architectural, not a training
failure: even the bigram built directly from the counts only reaches 2.48.

**Which model generated the most realistic text?** The transformer. Generated samples for every
model are in [`results/samples/`](results/samples/). Two objective metrics on the T=0.8 samples
back the subjective ratings: *valid-word ratio* (share of generated words that appear in the
corpus) and *speaker-line ratio* (share of nonempty lines that look like `ROMEO:`-style tags; the
odd line of dialogue matches too). The bigram produces English-like letter
salad; the LSTM produces real words and verse-shaped lines; the transformer additionally keeps
the play *format* — speaker tags, dialogue turns, blank lines between blocks.

A short flavor of each (temperature 0.8):

> **bigram**: `I herilly CENThin haXNor o. meritertl outan t hor'lve ale, t dE he?`
>
> **lstm**: `First Citizen: / Here's a widow! O thus he shall sut on my weapon.`
>
> **transformer**: `LUCIO: / You have not a great so seem'd. // VOLUMNIA: / A disdom against the world's life and down. // COMINIUS: / I do not love till me.`

In the transformer's sample, Volumnia, Cominius and Menenius all come from the same play
(*Coriolanus*). The sample also includes `LUCIO:` and `First Keeper:`, so only part of
the cast fits that play.

## 7. What did attention improve?

Two things, and both are visible in this project's artifacts:

1. **Direct access to long-range context.** The transformer keeps structural regularities that
   span far more than a few characters (consistent speaker tags, turn-taking). The attention
   visualization ([`results/attention_map.png`](results/attention_map.png)) makes this concrete:
   early-block heads attend near the diagonal (local n-gram-like behavior), while deeper-block
   heads put weight on structurally meaningful anchors — e.g. looking back at the `ROMEO:`
   speaker tag from much later positions.

2. **Parallel training.** With identical data and budget, the transformer processed ~1.6× more
   characters per second than the LSTM on GPU — attention has no sequential dependency across
   time during training.

![attention map](results/attention_map.png)

## 8. Appendix — was it capacity or architecture?

Scaling **both** architectures ~10× (same 5000-step protocol, lr 3e-4 for both):

| Model | Params | Train Loss | Val Loss | Time | Note |
|---|---|---|---|---|---|
| lstm-8M | 8,344,769 | 0.4594 | **2.0393** | 156.9 s | catastrophic overfitting (best val 1.4677 @ step 1750, then rises) |
| transformer-10M | 10,788,929 | 1.0493 | **1.4906** | 317.4 s | lowest final val loss; best 1.4768 at step 4500 (nanoGPT README: 1.4697) |

![appendix loss curves](results/loss_curves_appendix.png)

The honest, nuanced reading:

- At ~1M params the two architectures are nearly tied on loss. At ~10M under the same fixed
  budget, the gap explodes (+0.55 nats) — but **not** because the big LSTM can't fit the data.
  Its *best-during-training* val (1.4677 at step 1750) matches the big transformer; it then
  overfits catastrophically (train 0.46 vs val 2.04) while the transformer stays stable to the
  end of the budget.
- Part of this is regularization structure — and that *is* architectural: the transformer
  carries dropout at every attention matrix, projection, and FFN, while `nn.LSTM` only offers
  one inter-layer dropout site. The attention architecture scales gracefully on 1 MB of data;
  the recurrent one needs early stopping to survive at that size.
- **Was the improvement worth the added complexity?** On this GPU, yes. The transformer took
  ~60% as long as the LSTM and improved on the bigram's validation loss by ≈0.013 nats
  per extra second of training, vs ≈0.008 for the LSTM. Per *parameter*,
  the two ~1M models are similar. The strongest argument for the added complexity is the
  appendix: attention is the architecture that keeps paying off as you scale.

## 9. What did I learn from this project?

Findings summary (personal reflection in [`reflection.md`](reflection.md)):

- An architecture's ceiling is real: a bigram sees one character at a time, so more training
  could only bring it down to about 2.48 — its limit is information-theoretic, not
  optimization-related.
- Recurrence buys most of the headline loss improvement (2.52 → 1.52); attention's edge at
  equal capacity shows up less in loss than in *structure retention*, *training speed*, and
  *scaling behavior*.
- Attention weights are interpretable: locality emerges in early blocks, structural anchors
  in deep blocks — nobody told the model that `ROMEO:` matters.
- Evaluation protocol design (fixed budget vs early stopping) can change the story a
  comparison tells; reporting both views is the honest choice.

## 10. How did I use Claude/ChatGPT responsibly?

See [`ai_use_summary.md`](ai_use_summary.md). In short: I designed the project framework in an
explicit discussion phase with Claude (making every design decision myself), Claude drafted the
implementation to that agreed spec, and I reviewed, ran, and verified everything — including
checking results against published reference numbers. I drafted the written reflection myself in
Chinese; Claude fact-checked it and polished the English translation.

## Repository structure & how to run

```
bigram-to-transformer/
├── README.md                          ← you are here
├── Shen_Haowei_AAI6620_Midterm.ipynb  ← all code, bilingual comments, executed outputs
├── requirements.txt
├── data/
│   ├── input.txt                      ← Tiny Shakespeare (committed; public domain)
│   └── get_data.py                    ← re-download script
├── results/
│   ├── results_table.md               ← main comparison (3 models)
│   ├── results_table_appendix.md      ← all 5 models
│   ├── loss_curves.png / loss_curves_appendix.png
│   ├── attention_map.png
│   └── samples/                       ← generated text, 2 temperatures per model
├── reflection.md                      ← written reflection
└── ai_use_summary.md                  ← AI-use documentation
```

```bash
pip install -r requirements.txt
jupyter notebook Shen_Haowei_AAI6620_Midterm.ipynb
```

Choose **Run All** to run the notebook from top to bottom, including both appendix models.
For the three main models only, run through the code cell that begins with
`# 5e. Was the improvement worth the complexity?` and stop before
**6. Appendix — capacity vs architecture**. The appendix table and plots need results from
both additional training runs.

The notebook uses an NVIDIA GPU when CUDA is available (~15 min for all five models on an
RTX 5090, including evaluation). Otherwise it runs on CPU, including on Macs with Apple GPUs.
On CPU, going by the time per step, expect tens of minutes for the LSTM and up to an hour or
more for the small Transformer.
