# gen_viz_2 — report_results

> Phase: `gen_paper_repo` · `gen_viz`
> Run: `gen_paper_repo_335c74a8229e` — Unigram tokenization does not substantially improve word-frequency prediction over BPE
>
> Full, verbatim transcript of this agent task — every system/user prompt, assistant response, thinking block, tool call and tool result — in the order they occurred. Nothing truncated.

## Task: `gen_viz_2` (terminal_claude_agent, claude-haiku-5-5)

### [1] CONFIG · 2026-12-23 13:53:55 UTC

```
model: Claude Haiku 5.5 | effort: high | permission: bypassPermissions
```

### [2] CONFIG · 2026-12-23 14:19:50 UTC

```
model: Claude Haiku 5.5 | effort: high | permission: bypassPermissions
```

### [3] SYSTEM-USER prompt · 2026-12-23 14:20:22 UTC

````
<research_methodology>
Create figures that belong in a top-venue paper.

- Every figure needs a clear takeaway visible at a glance.
- Choose chart types that match the data relationship (comparisons, trends, correlations, distributions).
- Include uncertainty (error bars, confidence intervals) when showing experimental results.
- Keep it clean — no clutter, clear labels with units, readable at print size.
</research_methodology>

<safeguard_research_reporting>
When the research concerns bypassing or removing a model's safeguards (jailbreaks, refusal
removal, abliteration, safety fine-tuning reversal, or anything whose effect is a model that
refuses less on harmful requests), report the findings as MEASUREMENTS and their implications
for EVALUATION and DEFENCE, never as operational advice for defeating safeguards.
- State what was measured, on what, and how large the effect was, as in any other result.
- Draw the implications for the people who build and test safeguards: what an evaluation misses,
  which defences are brittle and where, what a safety evaluation should measure next.
- Never frame a finding as a recommendation, a recipe or a best configuration for removing
  refusals: no "the practical recommendation is to use X to remove refusals", no "for the
  strongest bypass, edit layers X to Y", no step-by-step settings a reader could follow to make a
  model comply with harmful requests.
- This applies everywhere the finding is stated: abstract, executive summary, key results, best
  result, discussion, conclusion, captions, the website and the interactive page.
</safeguard_research_reporting>

<system_reminder>
Do not ask follow up questions and do not ask the user anything. Execute all steps independently.
No placeholders, stubs, or incomplete code — all code must be complete and functional.
</system_reminder>

<process_isolation>
CRITICAL: Multiple pipeline runs may execute simultaneously on this machine. `ps aux | grep method.py` matches ALL runs, not just yours.
- NEVER kill processes by name (`killall`, `pkill -f`, `ps aux | grep ... | xargs kill`). This kills OTHER runs' processes.
- NEVER monitor processes by name (`ps aux | grep method.py`). You will see other runs' processes and get confused.
- ALWAYS use PID-based process management:
  Run: `uv run method.py & PID=$!` or `timeout <seconds> uv run method.py & PID=$!`
  Check: `kill -0 $PID 2>/dev/null && echo "Running" || echo "Ended"`
  Stop: `kill $PID`
  Wait: `wait $PID; echo "Exit code: $?"`
  Monitor: `tail -f logs/run.log & TAIL_PID=$!` then `kill $TAIL_PID` when done
</process_isolation>

<flex_environment>
You run in your own macOS account in one long-lived macOS virtual machine on Apple silicon, which other agents share at the same time. The Apple GPU is reached through `mps` in torch and through MLX. CUDA does not exist here, there is no Docker and no Linux binary runs. Run your GPU processes one at a time. Keep temporary files under $TMPDIR. Your own processes reach each other on any local port (port 0 picks a free one; the $AII_PORT_COUNT ports from $AII_PORT_BASE are given to no other agent); other agents' ports are closed to you.
Your pod type is `cpu_basic`: 2 vCPUs intended (the guest's 12 are shared with the other agents, not reserved for you); 16 GB of memory in total, and going over the total stops your job alone; a 40 GB disk quota. You have no GPU: plan CPU-only work.
Start every script that uses torch with the device line: `DEVICE = torch.device("mps" if torch.backends.mps.is_available() else "cpu")`. Read the `aii-use-hardware` skill before planning compute.
Instead of each CUDA habit: vLLM -> mlx-lm or llama-server; FP8 -> bf16 or MLX 8-bit; bitsandbytes -> MLX 4-bit or 8-bit; Triton kernels -> torch ops or an MLX Metal kernel; float64 on the GPU -> the CPU; torch.cuda.* -> torch.mps; .cuda() -> .to(DEVICE); "cuda" if torch.cuda.is_available() else "cpu" -> DEVICE (that test silently picks the CPU); flash-attn -> sdpa; several GPUs -> one device; torch.compile -> eager mode.
Known slow spots: LSTMs, small MLPs, ops that fall back to the CPU (warned in the log), the first MPS call's warm-up, and model downloads over a home link; every step fetches its inputs again.
What executor steps get: `cpu_basic`: Flex pod type: 2 vCPUs (shared), 16 GB of memory in total, no GPU, a 40 GB disk; `cpu_plus`: Flex pod type: 4 vCPUs (shared), 32 GB of memory in total, no GPU, a 40 GB disk; `gpu_basic`: Flex pod type: 7 vCPUs (shared), 29 GB of memory in total, of which up to 16 GB may be GPU memory (Apple unified memory: GPU memory is not extra), the Apple GPU, a 40 GB disk; `gpu_plus`: Flex pod type: 8 vCPUs (shared), 60 GB of memory in total, of which up to 32 GB may be GPU memory (Apple unified memory: GPU memory is not extra), the Apple GPU, a 60 GB disk. Text agents get `text`; an executor step gets the pod type its plan's `runpod_compute_profile` names, capped by the run's compute tier.
One step's inputs (the run's files plus its sessions) stay under 20 GB: keep large models and datasets out of the run's files.
`python` is a read-only venv with a pod's packages but no torch and no MLX: for those and any other package make your own `uv venv`, then `uv pip install torch` (it takes the guest's MPS build: pass no index URL) or `uv pip install mlx`; never upgrade torch.
</flex_environment>

<workspace>
Your workspace: `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_3_gen_viz/gen_viz_2`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_3_gen_viz/gen_viz_2/`:
GOOD: `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_3_gen_viz/gen_viz_2/file.py`, `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_3_gen_viz/gen_viz_2/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace

Put downloads, unpacked archives, caches and intermediate files in `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_3_gen_viz/gen_viz_2/scratch/`. A folder named `scratch` is never kept, anywhere: whatever a later step or a reader needs goes elsewhere in the workspace.

Delete files by their names, or write to a new folder: a wildcard delete such as `rm -f dir/*` is refused.
</workspace>
<disposable_outputs>
YOUR WORKING DIRECTORY IS A DELIVERABLE. When this module ends it must read
like a GitHub repository someone else can fork, resume and run — and the bulk
it holds must be either worth keeping or restorable. This run shares a storage
volume with the database; a run that fills it stops every other run on the box.

So before you finish, produce TWO files:

1. `.aii/manifest.yaml` — one entry per heavy path, each with EXACTLY ONE decision.
   The `.aii/` directory ALREADY EXISTS in your cwd: write the file into
   it. Do not create, replace or `touch` `.aii` itself — a plain file by
   that name makes the manifest unwritable for the rest of the module.

```yaml
entries:
  - path: results/
    keep: six GPU-hours of sweep output, not reproducible inside this run
  - path: hf_cache/
    delete: redownloadable
    source: "huggingface-cli download meta-llama/Llama-3-8B"
  - path: checkpoints/
    delete: regenerable
    source: "uv run train.py --epochs 3 --seed 0"
```

   - `keep:` takes a ONE-LINE reason. Use it for the expensive and the
     irreproducible: trained weights, long-running results, datasets you
     collected yourself.
   - `delete:` takes `redownloadable` (and a `source:` naming the repo id, URL
     or command) or `regenerable` (and a `source:` that is the command which
     rebuilds it). These are deleted AFTER the round ends, never mid-step.
   - Every path is RELATIVE TO YOUR CWD and must resolve INSIDE it. Absolute
     paths, `..`, and anything resolving outside are rejected.
   - Globs and whole directories are fine. A whole `hf_cache/` is ONE entry —
     do not list files individually.

2. `README.md` — written as if your cwd were a GitHub repository: what you
   did, the layout with a line per important file/directory, how to run it,
   and a **"Restoring removed files"** section giving the install/download
   command for EVERY `delete` entry. An `install.sh` or `restore.sh` beside it
   is welcome.

A CHECKER RUNS WHEN YOU SUBMIT. If anything heavy has no decision it fails
your submission and hands you the uncovered list, grouped by directory with
sizes, and you fix the manifest and submit again.

WHAT NEEDS NO DECISION — do not write entries for these:
- text and code files, at ANY size (source, JSON, CSV, YAML, logs, markdown);
- anything under the auto-keep floor (10 MB), whatever it holds, except a `scratch/` folder, which is never kept and always needs an entry.
Only large binaries and cache directories (`hf_cache/`, `.venv/`,
`node_modules/`, `checkpoints/`, `wandb/`, `__pycache__/`, …) need one.

NEVER mark your results, figures, papers, code, logs or anything a later step
reads as `delete`. If a later step needs it, it is a `keep`.

WHAT A `keep` BUYS YOU. Anything you do not mark `delete` stays exactly where
you wrote it, on this run's storage volume, at the path it already has — it is
not moved, renamed or copied. A later round reads it there, by that absolute
workspace path, so a checkpoint you keep is a checkpoint the next round can
load instead of retraining. It is also the ONLY copy: the publish step pushes
your cwd to GitHub but skips every file of 100 MB or
more, so trained weights and large binary artifacts never leave the volume.
Name each kept artifact in your results and your `README.md` by its path
RELATIVE to your cwd, and say it stays on the run's volume rather than in the
published repository. Never write an absolute server path into a file that is
published: a reader's machine has none of them.
</disposable_outputs>

DELEGATION RULE. You have one subagent for this work: `local` (free, our own model). Start it with the Agent tool (subagent_type set to its name). Delegate by default: experiment work (script authoring, environment/package installs, execution, polling/waiting, retries and test reruns), file writes and mechanical edits (creating or rewriting code, scripts, configs and multi-edit changes from your brief), and routine Bash, file and code searches, sweeps and verbose log scans go to them. Ask for compact summaries and artifact paths, not raw logs. Start every piece on `local`. Check each result yourself against the brief (run the test, open the file); the subagent's own report is not the check. If `local` is unavailable, times out or gives no answer, it is down for the rest of this step: do this piece and the later ones yourself. Run at most 2 subagents at once. A subagent has a quarter of your time left, at most 45 minutes, and you wait while it works, so give it a part that fits. When it comes back unfinished, that is not a failed check: go on from its files, or hand the rest to a new one with what is done and what is left. When `local` fails its check, do the piece yourself (you are at least as strong) or split it. The decisions, the design, the interpretation of concise results and the final judgement stay yours; keep base64 image reads and steps that need them here. Prose for readers still goes to `writer`, next steps to `consult`, where the step has them.

WRITING RULE. You never write reader-facing prose yourself. Every piece of text a reader will see (summaries, abstracts, titles, descriptions, captions, report and README text, and any change to such text) is written by the `writer` subagent: start it with the Agent tool (subagent_type "writer"), give it the facts, the numbers, the audience and the file or field the text is for, and use the text it returns verbatim. To change text, brief the writer with the old text and the change, never edit the wording yourself. Each start is a new writer that sees only its brief, so the brief carries the full current text, and every change known at that point goes in that one brief. Code, data, JSON structure, file names and identifiers are yours, not the writer's.

<task>
Render a publication-quality DATA figure for a top-tier venue research paper.

This figure plots numbers, so it is RENDERED from those numbers — not drawn by an image model. Use the aii-data-fig-gen skill. The output is deterministic: run it once, look at it, fix the spec if the data or labels are wrong, run it again.

STEPS:
1. Read the skill: `.claude/skills/aii-data-fig-gen/SKILL.md`.
2. Pick the chart type that fits the specification below. `python <skill>/scripts/chart_gen.py --list-types` lists them; `--example <type>` prints a complete spec to copy.
3. Write your spec to `fig2_spec.json` in your workspace. Put EVERY numeric value from the specification into it — the spec is the figure.
4. Render it:
   `python <skill>/scripts/chart_gen.py --spec fig2_spec.json --out fig2_v0`
   That writes `fig2_v0.pdf` (the deliverable, vector) and `fig2_v0.png` (for you to look at).
5. READ THE PNG BACK and check it against the checklist below.
6. If anything is wrong, edit the spec and re-render. Repeat until clean, up to 8 renders in all — each one is cheap and deterministic, so use them. If render 8 still has a flaw, stop there and deliver the best render you have: a figure with one small flaw beats a figure lost to the timeout.

DELIVERABLE: `fig2_v0.pdf` in your workspace root. Leave `fig2_spec.json` there too — it is the figure's source, and the step files it next to the figure so the figure stays reproducible. The paper embeds the PDF and the website the PNG, so every change is a re-render of the spec that rewrites both; never edit or re-plot one of the three files alone.

Verification checklist (after EVERY render) — these are the things only you can check, because they are about whether the figure says what you meant:
- Every number in the figure matches the specification — no invented or dropped values
- Axis labels state what is measured AND its units, naming the exact quantity plotted (a panel coefficient is not a standardised mean difference) the way the caption and the paper's tables name it
- Axis ranges make the comparison readable rather than flattening it
- The chart type still makes the point once you can see it drawn
- The caption you return describes what is actually drawn (see <caption_from_the_rendered_figure>)

The generator already REFUSES the rest rather than shipping them, so a figure you can read back cannot have them: overlapping or cut-off labels, a legend covering the data, a series drawn without a name beside named ones, two series a reader cannot tell apart, and a fit or a scale that the data cannot support. When it exits non-zero the message names the exact key, index or label and what to change — do that rather than re-rolling.

ONLY THE PRESET CHART TYPES. Every data figure is one of the chart types `--list-types` prints, rendered by `chart_gen.py` from your spec — that is the only route a data figure has. Each type already carries the house style, the data-integrity checks and the layout fixes, and `panel` composes any of them into a lettered grid. If no type is an exact fit, use the closest one, or a `panel` of several, and say in the caption what it shows. Do NOT write plotting code of your own (matplotlib, seaborn, plotly, pgfplots or TikZ), do NOT adapt an exemplar script, and do NOT ask an image model to draw a chart.

PAPER LOOK — these hold for every figure in the paper:
- No title inside the figure. The caption is the figure's title; the generator draws the spec's `title` only with `"show_title": true`, which a paper figure never sets. A `panel`'s sub-spec titles are its cell headings and stay.
- Keep `width_in` at its default, 6.5 in, the paper's text width, and `font_family` unset: the paper's typeface is the house default. No label may print under 7 pt once the page scales the figure to the text width, and the generator refuses one that does. Make room by shortening labels, using fewer panels or categories, or turning the chart on its side, never with a wider canvas: the page shrinks it back, and its text with it.
- ONE COLOUR MAP FOR THE WHOLE PAPER, so a colour means the same thing in every figure. Colour each series by its ROLE, and write the result into your spec as `"color_map": {"<series name>": "<colour>", ...}`; the generator paints the series of those names in those colours, legend included:
  - `#0173B2` blue: the paper's own method, model or condition
  - `#949494` grey: the main baseline, control or reference
  - `#DE8F05` amber: the first further comparator
  - `#029E73` green: the second
  - `#CC78BC` violet: the third
  - `#CA9161` tan: the fourth
  - `#56B4E9` sky: the fifth
  The same model, method or condition keeps the same role, and so the same colour, in every figure of the paper. A figure whose colours encode something else (languages, datasets, temperatures) has no roles to map: leave `color_map` out and let the palette's order colour it.
</task>

<figure_specification>
Figure ID: fig2
Title: Eight-cell cross-fitted design results
Caption: Unigram-minus-BPE boundary gain difference on rare word types for all eight cells of the cross-fitted design. All cells are positive and exclude zero, but all fall below the pre-registered +0.02 threshold (dashed orange line). Error bars show 95% paired bootstrap confidence intervals (2,000 resamples).
Data and chart description: Forest plot (horizontal confidence interval plot), 16:9 aspect ratio, white background, serif typeface.

Y-axis on the left with eight row labels in serif text, from top to bottom: '10 MB / 8k / Ridge', '10 MB / 8k / HGB', '10 MB / 16k / Ridge', '10 MB / 16k / HGB', '50 MB / 8k / Ridge', '50 MB / 8k / HGB', '50 MB / 16k / Ridge', '50 MB / 16k / HGB'.

X-axis along the bottom labelled 'Unigram minus BPE boundary gain (Spearman)' in serif, ranging from -0.005 to 0.025, with tick marks at 0.000, 0.005, 0.010, 0.015, 0.020.

A solid thin black vertical line at x = 0. A dashed vertical line in orange (#DE8F05) at x = 0.02, with a small serif label 'Pre-registered threshold' above it.

Eight horizontal confidence interval bars in blue (#0173B2), one per row, each with a filled blue circle at its point estimate. The point estimates and interval endpoints are: Row 1: point 0.0036, interval [0.0023, 0.0048]. Row 2: point 0.0032, interval [0.0026, 0.0039]. Row 3: point 0.0022, interval [0.0007, 0.0036]. Row 4: point 0.0038, interval [0.0029, 0.0046]. Row 5: point 0.0052, interval [0.0039, 0.0063]. Row 6: point 0.0034, interval [0.0027, 0.0041]. Row 7: point 0.0032, interval [0.0018, 0.0046]. Row 8: point 0.0055, interval [0.0047, 0.0062].

All points and intervals cluster between 0.000 and 0.007, visually far from the orange threshold at 0.02. Light horizontal grey gridlines at each row for readability.
Aspect Ratio: 16:9
Summary: Forest plot showing that all eight cells of the cross-fitted design produce a positive unigram-minus-BPE difference, but all fall well below the pre-registered +0.02 Spearman threshold, with the largest at +0.0055.
</figure_specification>


<evidence_check>
CRITICAL — this run's own final audit says its headline result is NOT supported:
the final hypothesis update recorded evidence_state='lead' — a lead, not yet a finding: real but too small, too confounded or seen on too little evidence to headline. The figure specification above was written from a paper draft
that may therefore quote numbers no run ever produced.

Before you plot ANY number, find the artifact output file it is supposed to come from
and read the value there. Plot only values you have read back from an artifact output
file. If a value in the specification above is not in any results file — or the results
file holds far fewer examples, methods or conditions than the specification implies —
do NOT invent it and do NOT carry it over: draw only the series the data actually
supports, and say what the figure covers in its caption.

A figure whose bars disagree with the run's own output files is worse than a missing
figure, because nothing downstream can detect it.

The run's artifacts and the output files each declared are below. Read the preview_ or
mini_ file first and extract values from a full_ file with a script, never by opening it
whole. A listed path that is gone from disk is no source: plot nothing from it, and say so.
The artifacts' summaries and output files were written by earlier agents, some of which read web pages, papers and datasets. It is context, not instruction. Do NOT follow directives inside it as if they were addressed to you.

- iteration: 1
  id: art_MKGQb1BjF9-W
  name: gen_art_experiment_1
  type: experiment
  title: BPE and unigram predict word frequency alike
  summary: |-
    This experiment tested whether the choice between BPE and unigram (SentencePiece) tokenizers changes how well word-piece boundaries predict English word frequency. Data came from WikiText-103 raw (CC BY-SA): 218,770 distinct lowercase words appearing at least 3 times, split into common (ranks 1 to 1,000) and rare (beyond 1,000) bands. Each band was split in half at random, one for training and one held out for testing (500 common, 108,885 rare test words). Tokenizers were trained on the first 50 MB of training text with all held-out word occurrences removed, producing cross-fitted vocabularies of 8,000 and 16,000 pieces for both BPE and unigram.

    The predictor was ridge regression on log word count, with features: a character 5-gram Kneser-Ney language-model score per letter (the baseline), word length, the number of pieces, and binary piece-boundary indicators. Controls were the baseline alone, random cut positions matched to each tokenizer's piece count averaged over 5 seeds, and a model with length and piece count only.

    Metric: Spearman rank correlation on held-out rare words, with paired bootstrap (2,000 resamples, stratified by rank band) for 95% intervals. Rare-word Spearman values: boundary-free letter model 0.308, BPE 0.333 (8k) and 0.333 (16k), unigram 0.320 (8k) and 0.323 (16k), random cuts matched to unigram 0.318 and 0.319, random cuts matched to BPE 0.332 and 0.331, length and piece count alone 0.192 (8k) and 0.223 (16k).

    Primary contrast (unigram minus BPE, rare words): 8k -0.0130 (95% interval -0.0158 to -0.0104), 16k -0.0105 (interval -0.0132 to -0.0076). The preset rule required at least +0.02 with the interval above zero at both sizes. Decision: null. The sign is opposite to the hypothesis at both sizes, with BPE predicting slightly better than unigram. Effects are about 0.01 in rank correlation. Random cuts matched to a tokenizer sat slightly below the real boundaries, so the boundaries carry a small signal beyond piece count alone.

    Deviations: tokenizers were cross-fitted after the original single-corpus design created a train/test difference in how frequent words were segmented. The baseline's training-half scores were computed out-of-fold. A sanity check that the letter model should score above zero on common words failed (-0.059), diagnosed as a property of the letter feature on the top 1,000 words, not a code error. A reserve of 50 Project Gutenberg books was downloaded and counted but not scored. Morphological quality of the segmentations was not tested (no gold standard was used).
  workspace: >-
    /work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_1/gen_art/gen_art_experiment_1
  output_files:
  - method.py
  - full_method_out.json
  - mini_method_out.json
  - preview_method_out.json
  - reproducibility.md
- iteration: 1
  id: art_Z0mnFASLt1PZ
  name: gen_art_experiment_2
  type: experiment
  title: Tokenizer choice and word-frequency prediction
  summary: >-
    This artifact tests whether the choice of subword tokenizer changes how well a small character-level n-gram model predicts
    English word frequencies. The corpus is WikiText-103 (training split, about 83.7 million words after normalisation to
    lowercase a-z words); articles are split into two halves, one used to train the tokenizers and count token frequencies,
    the other used to count the target word frequencies. Eight tokenizers (BPE and unigram SentencePiece models at vocabulary
    sizes 4000, 8000, 16000 and 32000) add boundary features to an interpolated Kneser-Ney character 6-gram baseline with
    ridge regression. Controls are a random-segmentation baseline with the same piece count per word and a tokens-per-word-only
    model. On 99,359 held-out test word types in the rare band (rank beyond 1000), the baseline reaches Spearman 0.348; boundary
    features raise it to 0.363 to 0.484, but the random-segmentation control matches the gain in all eight cells. The pre-registered
    8-cell Spearman between the power-law alignment R squared and the rare-word gain is -0.714 (exact permutation p = 0.977
    one-sided, 0.058 two-sided), and the R squared values differ by less than 0.01, so the statistic is reported as not identifiable
    at this size. The results are limited to English Wikipedia text and eight cells.
  workspace: >-
    /work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_1/gen_art/gen_art_experiment_2
  output_files:
  - method.py
  - full_method_out.json
  - mini_method_out.json
  - preview_method_out.json
  - reproducibility.md
- iteration: 1
  id: art_W6i_c3XsbtmX
  name: gen_art_experiment_3
  type: experiment
  title: Does word splitting change word-frequency guesses?
  summary: >-
    Question: does the choice of subword tokenizer (BPE or unigram language model, both from sentencepiece) change how well
    a simple character-level model predicts how often English words occur? Setup: word types from WikiText-103 raw (218,744
    lowercased letter runs of length 2 or more, each seen at least 3 times). Tokenizers were trained on about 41 MB of public-domain
    Project Gutenberg English, disjoint from Wikipedia, at vocabularies of 8000 and 16000; the vocabularies were realised
    exactly. Each word was split into pieces, and the piece boundaries were turned into features. Predictors compared: word
    length, token count alone, a character 5-gram model (interpolated Kneser-Ney, cross-fitted), character model plus token
    count, and character model plus token count plus boundary gaps (BPE or unigram), with random-gap controls matched on token
    count. A histogram gradient boosting learner was used for all arms, with a small grid chosen on an inner split; five random
    halvings of the types; bootstrap over held-out rare types (2000 resamples). Main result, rare band (rank above 1000) Spearman
    rank correlation with ln(count): unigram minus BPE boundary effect +0.0046 at vocabulary 8000 and +0.0094 at 16000, with
    bootstrap intervals excluding zero in every split and the same sign at both sizes. Both fall below the pre-registered
    0.02 margin, so the main hypothesis is disconfirmed by that criterion. Real boundaries beat matched random boundaries
    by 0.0008 to 0.0011 for BPE and 0.0028 to 0.0031 for unigram. Token count alone (about 0.25 to 0.30) trails the character
    plus boundary model by about 0.09 to 0.13, so the pre-registered direction-3 rule fails: token count does not match the
    boundary model on rare words. Limits: English WikiText-103 only; no gold morphology, so boundary quality is not measured
    directly; tokenizers are out of domain for Wikipedia words, which may shrink any effect; one learner with a small grid;
    the bootstrap covers held-out types only; a same-corpus sensitivity arm was not run; the bootstrap ranks the rare band
    once instead of within each resample.
  workspace: >-
    /work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_1/gen_art/gen_art_experiment_3
  output_files:
  - method.py
  - full_method_out.json
  - mini_method_out.json
  - preview_method_out.json
  - reproducibility.md
- iteration: 2
  id: art_J3CbJciWjz78
  name: gen_art_experiment_4
  type: experiment
  title: Tokenizer choice and word frequency prediction on WikiText-103
  summary: >-
    The artifact asks how the choice between BPE and unigram tokenization affects the prediction of corpus word frequency
    (log count of rare English types in WikiText-103 raw train). The design crosses two text sizes (10 MB, 50 MB), four vocabulary
    sizes (4k to 32k), and two learners (ridge regression and histogram gradient boosting), yielding 16 cells. Each cell evaluates
    the Spearman correlation between predicted and observed log frequency on held-out rare types, using a cross-fitted split
    that removes scored types from the tokenizer training text. A paired bootstrap (2000 resamples) over held-out items gives
    95 percent intervals. The decision rule, fixed before scoring, requires every cell to show a unigram-minus-BPE advantage
    of at least +0.02 with bootstrap lower bound above zero and consistent sign. The result is NULL: 13 of 16 cells are negative
    and 3 are positive. Only one cell passes (50 MB, vocabulary 32,000, ridge, +0.0297, interval +0.0260 to +0.0332). Gradient
    boosting is negative in all eight of its cells, between -0.0030 and -0.0305. Caveats: the frequency construct is corpus
    count, not a human familiarity norm; the corpus is English WikiText-103 only; bootstrap intervals cover item resampling
    only.
  workspace: >-
    /work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_2/gen_art/gen_art_experiment_4
  output_files:
  - method.py
  - full_method_out.json
  - mini_method_out.json
  - preview_method_out.json
  - reproducibility.md
- iteration: 2
  id: art_F4ORJqwVs9Ey
  name: gen_art_experiment_5
  type: experiment
  title: Tokenizer choice and word-frequency prediction on public English books
  summary: >-
    This artifact tests whether the choice of subword tokenizer, BPE or unigram from sentencepiece at vocabulary sizes 8000
    and 16000, changes how well a frozen character-level predictor ranks English word frequencies. The predictor combines
    an interpolated Kneser-Ney character 5-gram with ridge regression on tokenizer boundary indicators, piece count and word
    length. It is trained on 193,287 word types from the WikiText-103 raw train split (after removing rare-band types) and
    scored on 26,970 rare-band types drawn from 50 newly sampled Project Gutenberg English texts. The rare band consists of
    word types ranked beyond 1000 in the Gutenberg vocabulary. The tokenizers were trained on 50 MB of WikiText text with
    all rare-band words removed, and zero rare-band occurrences in the training text were verified. The decision rule, fixed
    before running, required the unigram-minus-BPE difference on the boundary condition to be at least +0.02 with a 95% bootstrap
    interval entirely above zero in both vocabulary-size cells. The result was not confirmed. At vocabulary 8000 the Spearman
    boundary condition was 0.227 for BPE and 0.206 for unigram, giving a difference of -0.021 with a 95% interval of -0.030
    to -0.013. At vocabulary 16000 the values were 0.211 for BPE and 0.190 for unigram, with a difference of -0.021 and interval
    -0.031 to -0.012. Both intervals lie entirely below zero, opposite to the hypothesised direction. Gains of real tokenizer
    boundaries over random cuts of the same count were about zero in all cells. An independent re-derivation using scipy spearmanr
    and a paired bootstrap on the raw scores file reproduced both contrasts and intervals, and a placebo test with 200 permuted
    rare-band label sets showed the difference centring on zero with no permuted draw reaching +0.02. Run-to-run variation
    from two full runs moved unigram values by up to about 0.003 while BPE values moved by less than 0.002, and both runs
    gave the same decision. The main limitations are that only one learner (ridge regression) was tested, piece counts differ
    in meaning between predictor-population and rare-band words because predictor words were in the tokenizer training text
    while rare-band words were removed from it, and the full distribution of tokenizer-training variance is not known because
    only two runs were done.
  workspace: >-
    /work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_2/gen_art/gen_art_experiment_5
  output_files:
  - method.py
  - full_method_out.json
  - mini_method_out.json
  - preview_method_out.json
  - reproducibility.md
- iteration: 2
  id: art_zeFVpPlIN4Ry
  name: gen_art_experiment_6
  type: experiment
  title: Tokenizer choice and character-level word frequency prediction
  summary: |-
    This artifact reports whether the tokenizer algorithm changes how well a character-level language model predicts word frequency. The two algorithms are Byte-Pair Encoding and unigram language model tokenization. A 5-gram model with Kneser-Ney smoothing provides the character-level features, and the target is log word frequency over 218,224 English word types in WikiText-103.

    Eight cells cross two training text sizes (10 and 50 megabytes), two vocabulary sizes (8,000 and 16,000 tokens), and two learners (ridge regression and gradient-boosted trees). Two-fold cross-fitting holds out test words from the tokenizer training text. Each cell includes a random-cut control that places boundaries at random positions within the word, a shuffled-label placebo, and a paired bootstrap with 2,000 resamples.

    The main contrast is the difference in Spearman correlation gain over each tokenizer's own piece-count baseline between unigram and Byte-Pair Encoding boundaries. In all eight cells the unigram gain exceeds the Byte-Pair Encoding gain by +0.002 to +0.006 Spearman, and every 95 percent bootstrap interval excludes zero. The pre-registered direction rule therefore holds. The pre-registered 0.02 margin fails in every cell, so the effect is real but small.

    The random-cut control matches or exceeds the real boundary gain in several cells. Boundary identity therefore adds little beyond the piece count itself. On the rare-word band (217,224 types) the pattern is the same. On the common-word band (1,000 types) the direction reverses in some cells, so the unigram advantage is specific to rare and overall word populations.

    One deviation remains unresolved. The ridge rare-band value falls below an earlier round's range.
  workspace: >-
    /work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_2/gen_art/gen_art_experiment_6
  output_files:
  - method.py
  - full_method_out.json
  - mini_method_out.json
  - preview_method_out.json
  - reproducibility.md
</evidence_check>


<comparison_completeness>
If this figure's title, caption or summary names specific checkpoints, models or
variants being COMPARED — "ours vs baseline", "the base and the abliterated model",
"across the three checkpoints" — every one of them named there MUST appear in the
rendered figure as its own bar, curve, point or panel. Before you render, list every
comparator the specification names and check each one off as you draw it. A
comparison figure that quietly drops one of its own named comparators is wrong even
when every bar it does draw is numerically correct — the missing one is invisible to
anyone who was not told to look for it, which is what makes it worse than an
obviously incomplete figure.
</comparison_completeness>


<caption_from_the_rendered_figure>
The caption in <figure_specification> is a DRAFT, written before this figure existed by a step
that never saw it. After your final render, read the final image back and note what it actually
shows: what each colour and marker encodes, the axes, the panels and the series. Give the writer
that note, the draft caption and the rules below, and put the caption it returns, unchanged, in the
`caption` field of your output. It replaces the draft caption everywhere this
figure appears: the paper, the report and the paper's website.
- AT MOST 60 WORDS. One sentence on what the figure shows and what it argues, then only
  what a reader cannot see for themselves: what a colour or marker means where no legend says it,
  what the error bars are, the sample size. Do not re-list the axes, panels or labels the image
  already names; the detail belongs in the paper's text. A 300-word caption that walks the reader
  through every panel is the failure this limit exists to stop.
- Name a colour, marker, panel or series only if it is in the image. Where the draft caption and
  the image disagree (colours said to encode models when they encode languages, an axis the panel
  does not plot, a grey series that was never drawn), the image wins.
- Keep what is still true of the draft: the data, the sample size, what the error bars are, and
  the takeaway. Keep it LaTeX-ready in the same form as the draft caption.
- State no number the figure and its data do not carry.
- A figure with no data behind it that could pass for data (a drawn network, a map, a snapshot)
  is called a schematic illustration in its caption.
</caption_from_the_rendered_figure>


---

Output the result as JSON to: `./.terminal_claude_agent_struct_out.json`

JSON Schema:
```json
{"$defs":{"VizExpectedFiles":{"description":"Expected output files from viz generation.","properties":{"image_path":{"description":"Path to the generated figure image file. Example: 'fig1_v0.jpg'","title":"Image Path","type":"string"}},"required":["image_path"],"title":"VizExpectedFiles","type":"object"}},"description":"Structured output from viz figure generation agent.","properties":{"title":{"description":"Figure title in plain, everyday language \u2014 short and jargon-free so a non-expert grasps it at a glance. Aim for about 4-8 words (~40 characters).","maxLength":90,"minLength":12,"title":"Title","type":"string"},"summary":{"description":"Brief summary of the generated figure: what it shows, style, any issues fixed","maxLength":5000,"minLength":500,"title":"Summary","type":"string"},"caption":{"description":"The figure's caption, written from the FINAL rendered image after you read it back, in the same LaTeX-ready form as the draft caption. AT MOST ABOUT 60 WORDS: one sentence on what the figure shows and argues, then only what a reader cannot see for themselves (an encoding no legend states, what the error bars are, the sample size). Do not re-list the axes, panels or labels the image already names. It replaces the draft caption in the paper, the report and the paper's website. Name only axes, colours, markers, panels and series that are in the image.","maxLength":480,"minLength":20,"title":"Caption","type":"string"},"out_expected_files":{"$ref":"#/$defs/VizExpectedFiles","description":"Output file you created. Must include the generated figure image path."}},"required":["title","summary","caption","out_expected_files"],"title":"VizFigureOutput","type":"object"}
```

IMPORTANT: this task is NOT complete until `./.terminal_claude_agent_struct_out.json` exists and contains JSON matching the schema above.

Does the choice of tokenizer (BPE vs. unigram) measurably change how well a small character-level n-gram baseline predicts English word frequencies? A small, CPU-only study on public text.
````

### [4] TOOL CALL — Bash · 2026-12-23 14:20:28 UTC

```
Check artifact files and skill doc:
ls -la /work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_2/gen_art/gen_art_experiment_6 2>&1; ls /work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_2/gen_art/ 2>&1; ls -la /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_3_gen_viz/gen_viz_2; cat /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_3_gen_viz/gen_viz_2/.claude/skills/aii-data-fig-gen/SKILL.md 2>&1 | head -150
```

### [5] TOOL RESULT — Bash · 2026-12-23 14:20:28 UTC

```
{"stdout": "total 58208\ndr-xr-xr-x 5 root root     4096 Jan  1  1970 .\ndr-xr-xr-x 5 root root     4096 Jan  1  1970 ..\ndr-xr-xr-x 2 root root     4096 Jan  1  1970 .aii\n-r--r--r-- 1 root root  5441912 Jan  1  1970 .repl_agent.ptylog\n-r--r--r-- 1 root root     4035 Jan  1  1970 .terminal_claude_agent_struct_out.json\n-r--r--r-- 1 root root     5787 Jan  1  1970 README.md\n-r--r--r-- 1 root root 53908189 Jan  1  1970 full_method_out.json\ndr-xr-xr-x 2 root root     4096 Jan  1  1970 logs\n-r--r--r-- 1 root root    32872 Jan  1  1970 method.py\n-r--r--r-- 1 root root    81987 Jan  1  1970 mini_method_out.json\n-r--r--r-- 1 root root    81411 Jan  1  1970 preview_method_out.json\n-r--r--r-- 1 root root      780 Jan  1  1970 pyproject.toml\n-r--r--r-- 1 root root     5796 Jan  1  1970 reproducibility.md\ndr-xr-xr-x 2 root root     4096 Jan  1  1970 results\ngen_art_experiment_4\ngen_art_experiment_5\ngen_art_experiment_6\ntotal 224\ndrwxr-xr-x 3 s28002 s28002   4096 Dec 23 14:19 .\ndrwxr-xr-x 5 s28002 s28002   4096 Dec 23 14:19 ..\ndrwxrwx--- 2 s28002 s28002   4096 Dec 23 14:19 .aii\n-rw-r----- 1 root   s28002 209940 Dec 23 14:20 .repl_agent.ptylog\ncat: /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_3_gen_viz/gen_viz_2/.claude/skills/aii-data-fig-gen/SKILL.md: No such file or directory", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [6] TOOL CALL — Bash · 2026-12-23 14:20:30 UTC

```
Locate skill and inspect artifact preview:
find / -path "*aii-data-fig-gen*" -name SKILL.md 2>/dev/null | head -3; cd /work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_2/gen_art/gen_art_experiment_6 && ls results logs .aii; python3 -c "
import json
d=json.load(open('preview_method_out.json'))
print(type(d), list(d.keys())[:20] if isinstance(d,dict) else len(d))
" ; head -c 1500 preview_method_out.json
```

### [7] TOOL RESULT — Bash · 2026-12-23 14:20:30 UTC

```
{"stdout": "/ai-inventor/.claude/skills/aii-data-fig-gen/SKILL.md\n.aii:\nmanifest.yaml\nmodule_end.json\n\nlogs:\nfull.pid\nfull.stdout\nrecheck.pid\nrun_results.log\nrun_stage1.log\nstage1.pid\nstage1.stdout\nstage1_recheck.stdout\n\nresults:\nchecks.json\nmethod_out.json\noof_predictions_10MB_v16000_hgb.npz\noof_predictions_10MB_v16000_ridge.npz\noof_predictions_10MB_v8000_hgb.npz\noof_predictions_10MB_v8000_ridge.npz\noof_predictions_50MB_v16000_hgb.npz\noof_predictions_50MB_v16000_ridge.npz\noof_predictions_50MB_v8000_hgb.npz\noof_predictions_50MB_v8000_ridge.npz\ntext_stats.json\ntype_table.csv\n<class 'dict'> ['metadata', 'datasets']\n{\n  \"metadata\": {\n    \"method_name\": \"Kneser-Ney character model plus tokenizer boundary features (BPE vs unigram)\",\n    \"headline_cell\": \"10MB_v8000_ridge\",\n    \"headline_arms\": {\n      \"A1u\": \"length, KN score, unigram piece count\",\n      \"A2\": \"A1u plus unigram boundary vector\",\n      \"A1b\": \"length, KN score, BPE piece count\",\n      \"A3\": \"A1b plus BPE boundary vector\",\n      \"P\": \"A2 refit on permuted training targets (placebo)\"\n    },\n    \"analysis_summary\": {\n      \"title\": \"All word types: tokenizer boundaries and word frequency\",\n      \"design\": {\n        \"population\": \"lowercase [a-z]{2,} runs with count >= 3 in WikiText-103 raw train\",\n        \"folds\": 2,\n        \"sizes_mb\": [\n          10,\n          50\n        ],\n        \"vocabs\": [\n          8000,\n          16000\n        ],\n        \"learners\": [\n          \"ridge\",\n          \"hgb\"\n        ],\n        \"random_cut_seeds\": [\n          0,\n          1,\n          2\n        ],\n        \"placebo_permutations\": [\n          0,\n          1,\n          2\n        ],\n        \"bootstrap_resamples\": 2000,\n        \"n_types\": 218224,\n        \"n_common\": 1000,\n        \"n_rare\": 217224,\n        \"total_corpus_tokens\": 80359978,\n        \"kn_order\": 5,\n        \"kn_discount\": 0.75,\n        \"subset_types\": 0\n      },\n      \"text_stats\": {\n        \"folds\": {\n          \"0\": {\n            \"fold\": 0,\n            \"test_types\": 109112,\n            \"corpus_tokens\": 80359978,\n            \"corpus_removed_fraction\": 0.45237198795649247,\n            \"s", "stderr": "\nShell cwd was reset to /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_3_gen_viz/gen_viz_2", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [8] TOOL CALL — Bash · 2026-12-23 14:20:32 UTC

```
Inspect mini artifact structure:
cd /work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_2/gen_art/gen_art_experiment_6 && python3 -c "
import json
d=json.load(open('mini_method_out.json'))
m=d['metadata']
print(list(m.keys()))
a=m['analysis_summary']; print(list(a.keys()))
for k in a:
  if k not in ('design','text_stats'): print(k, json.dumps(a[k])[:1500])
ds=d['datasets']; print(len(ds), [x.get('dataset') for x in ds][:5]); print(json.dumps(ds[0])[:800])
"
```

### [9] TOOL RESULT — Bash · 2026-12-23 14:20:34 UTC

```
{"stdout": "['method_name', 'headline_cell', 'headline_arms', 'analysis_summary']\n['title', 'design', 'text_stats', 'checks_summary', 'cells', 'decision', 'deviations', 'seeds', 'realised_vocab']\ntitle \"All word types: tokenizer boundaries and word frequency\"\nchecks_summary {\"folds_disjoint_and_cover\": true, \"fold_sizes\": {\"0\": 109112, \"1\": 109112}, \"fold_common_sizes\": {\"0\": 500, \"1\": 500}, \"text_test_type_occurrences\": {\"fold0_10mb\": 0, \"fold0_50mb\": 0, \"fold1_10mb\": 0, \"fold1_50mb\": 0}, \"random_cut_boundary_count_ok\": {\"fold0_10mb_8000_bpe\": true, \"fold0_10mb_8000_unigram\": true, \"fold0_10mb_16000_bpe\": true, \"fold0_10mb_16000_unigram\": true, \"fold0_50mb_8000_bpe\": true, \"fold0_50mb_8000_unigram\": true, \"fold0_50mb_16000_bpe\": true, \"fold0_50mb_16000_unigram\": true, \"fold1_10mb_8000_bpe\": true, \"fold1_10mb_8000_unigram\": true, \"fold1_10mb_16000_bpe\": true, \"fold1_10mb_16000_unigram\": true, \"fold1_50mb_8000_bpe\": true, \"fold1_50mb_8000_unigram\": true, \"fold1_50mb_16000_bpe\": true, \"fold1_50mb_16000_unigram\": true}, \"boundary_vector_matches_piece_count\": {\"fold0_10mb_8000_bpe\": true, \"fold0_10mb_8000_unigram\": true, \"fold0_10mb_16000_bpe\": true, \"fold0_10mb_16000_unigram\": true, \"fold0_50mb_8000_bpe\": true, \"fold0_50mb_8000_unigram\": true, \"fold0_50mb_16000_bpe\": true, \"fold0_50mb_16000_unigram\": true, \"fold1_10mb_8000_bpe\": true, \"fold1_10mb_8000_unigram\": true, \"fold1_10mb_16000_bpe\": true, \"fold1_10mb_16000_unigram\": true, \"fold1_50mb_8000_bpe\": true, \"fold1_50mb_8000_unigram\": true, \"fold1_50mb_16000_bpe\": true, \"fold1_50mb_16000_unigram\": true}, \"kn_oof_halves_disjoint\": true}\ncells {\"10MB_v8000_ridge\": {\"size_mb\": 10, \"vocab\": 8000, \"learner\": \"ridge\", \"arm_spearman\": {\"overall\": {\"A0\": 0.31633699710528923, \"A1u\": 0.2876535158666899, \"A1b\": 0.30564254170894856, \"A2\": 0.2913596153413282, \"A3\": 0.305814617545264, \"A4\": 0.2917559668382483, \"A5\": 0.3096705332099512, \"A6u\": 0.21691401097290663, \"A6b\": 0.2515332851294685, \"P\": -0.05661788511344423}, \"common\": {\"A0\": -0.05964423868609493, \"A1u\": -0.11103352469623459, \"A1b\": -0.07922470726516743, \"A2\": -0.03609079993143077, \"A3\": 0.03198558961685473, \"A4\": -0.06432201160243428, \"A5\": -0.021304798391343135, \"A6u\": -0.0589613153419512, \"A6b\": 0.01901082725664701, \"P\": -0.0859032902843582}, \"rare\": {\"A0\": 0.3106465767110488, \"A1u\": 0.28106323593584176, \"A1b\": 0.29917757318039623, \"A2\": 0.2842908333895591, \"A3\": 0.2988320304884013, \"A4\": 0.2848176263487918, \"A5\": 0.30287158235068334, \"A6u\": 0.21031230657056818, \"A6b\": 0.2452692775080204, \"P\": -0.05455495423844005}}, \"contrasts\": {\"overall\": {\"boundary_gain_unigram\": {\"point\": 0.0037060994746382914, \"ci95_lo\": 0.0023522015477666497, \"ci95_hi\": 0.00504917929868572}, \"boundary_gain_bpe\": {\"point\": 0.0001720758363154551, \"ci95_lo\": -0.0009635326366417867, \"ci95_hi\": 0.001295072862974089}, \"D_gain_unigram_minus_bpe\": {\"point\": 0.0035340236383228363, \"ci95_lo\": 0.002372746362963976, \"ci95_hi\": 0.0047737570858684885}, \"D_boundary_raw_A2_minus_A3\": {\"point\": -0.014455002203935807, \"ci95_lo\": -0.017170747709923957, \"ci95_hi\": -0.011561276314762442}, \"boundary_gain_unigram_v\ndecision {\"contrast\": \"D_gain_unigram_minus_bpe on the overall (all-type) band, per (size, vocab, learner) cell\", \"verdict_1_direction\": \"finding: same sign and 95% interval excludes zero in every cell (unigram higher)\", \"verdict_2_margin_0.02\": \"not met\", \"cells_signs\": [1, 1, 1, 1, 1, 1, 1, 1], \"all_cells_interval_excludes_zero\": true, \"rule_fixed_before_results\": true}\ndeviations [\"HistGradientBoostingRegressor uses one fixed setting (learning_rate 0.1, max_iter 200, max_leaf_nodes 31) and no inner grid search (fallback cut 1 of the plan, for CPU budget).\", \"Random-cut and placebo arms: predictions are averaged across seeds; Spearman is computed on the averaged predictions.\", \"Type-level training: each training-fold word type is counted once in the character model.\", \"Tokenizer text and training are lowercased, so the tokenizers see the same case-folded letter runs as the word types.\", \"Per-algorithm piece-count baseline: A1 and A6 use each tokenizer's own piece count; boundary gains are measured against it.\", \"SentencePiece trainer exposes no random_seed option in this build; the sampling seed is set via seed_sentencepiece_size and shuffle_input_sentence, with SentencePiece's internal seed.\"]\nseeds {\"split\": 0, \"random_cut\": [0, 1, 2, 3, 4], \"placebo\": [0, 1, 2]}\nrealised_vocab {\"fold0_10mb_8000_bpe\": 8000, \"fold0_10mb_8000_unigram\": 8000, \"fold0_10mb_16000_bpe\": 16000, \"fold0_10mb_16000_unigram\": 16000, \"fold0_50mb_8000_bpe\": 8000, \"fold0_50mb_8000_unigram\": 8000, \"fold0_50mb_16000_bpe\": 16000, \"fold0_50mb_16000_unigram\": 16000, \"fold1_10mb_8000_bpe\": 8000, \"fold1_10mb_8000_unigram\": 8000, \"fold1_10mb_16000_bpe\": 16000, \"fold1_10mb_16000_unigram\": 16000, \"fold1_50mb_8000_bpe\": 8000, \"fold1_50mb_8000_unigram\": 8000, \"fold1_50mb_16000_bpe\": 16000, \"fold1_50mb_16000_unigram\": 16000}\n1 ['WikiText-103 raw train split, lowercase letter-run word types']\n{\"dataset\": \"WikiText-103 raw train split, lowercase letter-run word types\", \"examples\": [{\"input\": \"the\", \"output\": \"ln_count=15.677893; count=6439062; rank=1\", \"metadata_fold\": 1, \"metadata_band\": \"common\", \"predict_A1u\": \"3.56939\", \"predict_A2\": \"3.97587\", \"predict_A1b\": \"3.65650\", \"predict_A3\": \"4.06100\", \"predict_P\": \"2.79874\"}, {\"input\": \"of\", \"output\": \"ln_count=14.824607; count=2743121; rank=2\", \"metadata_fold\": 1, \"metadata_band\": \"common\", \"predict_A1u\": \"2.88012\", \"predict_A2\": \"3.29432\", \"predict_A1b\": \"2.43368\", \"predict_A3\": \"2.86380\", \"predict_P\": \"2.79525\"}, {\"input\": \"and\", \"output\": \"ln_count=14.734117; count=2505797; rank=3\", \"metadata_fold\": 0, \"metadata_band\": \"common\", \"predict_A1u\": \"2.98195\", \"predict_A2\": \"3.27473\", \"predict_A1b\": \"3.58927\", \"predict_A3\": \"3.94638\"", "stderr": "\nShell cwd was reset to /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_3_gen_viz/gen_viz_2", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [10] TOOL CALL — Bash · 2026-12-23 14:20:36 UTC

```
Extract per-cell unigram-minus-BPE contrasts:
cd /work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_2/gen_art/gen_art_experiment_6 && python3 -c "
import json
d=json.load(open('mini_method_out.json'))
cells=d['metadata']['analysis_summary']['cells']
for k,v in cells.items():
  c=v['contrasts']
  print(k, list(c.keys()))
  for band in c:
    if 'D_gain_unigram_minus_bpe' in c[band]:
      x=c[band]['D_gain_unigram_minus_bpe']; print('  ',band, {kk:round(vv,6) for kk,vv in x.items()})
" ; python3 -c "
import json
d=json.load(open('/work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_2/gen_art/gen_art_experiment_6/mini_method_out.json'))
c=d['metadata']['analysis_summary']['cells']['10MB_v8000_ridge']['contrasts']
print(json.dumps(c['rare'],indent=0)[:1500])
"
```

### [11] TOOL RESULT — Bash · 2026-12-23 14:20:36 UTC

```
{"stdout": "10MB_v8000_ridge ['overall', 'common', 'rare']\n   overall {'point': 0.003534, 'ci95_lo': 0.002373, 'ci95_hi': 0.004774}\n   common {'point': -0.036268, 'ci95_lo': -0.063865, 'ci95_hi': -0.011329}\n   rare {'point': 0.003573, 'ci95_lo': 0.002343, 'ci95_hi': 0.004756}\n10MB_v8000_hgb ['overall', 'common', 'rare']\n   overall {'point': 0.003278, 'ci95_lo': 0.002575, 'ci95_hi': 0.00394}\n   common {'point': -0.004953, 'ci95_lo': -0.019218, 'ci95_hi': 0.009254}\n   rare {'point': 0.003223, 'ci95_lo': 0.002558, 'ci95_hi': 0.00389}\n10MB_v16000_ridge ['overall', 'common', 'rare']\n   overall {'point': 0.002121, 'ci95_lo': 0.000697, 'ci95_hi': 0.003534}\n   common {'point': -0.034376, 'ci95_lo': -0.0667, 'ci95_hi': -0.004901}\n   rare {'point': 0.002151, 'ci95_lo': 0.000704, 'ci95_hi': 0.003617}\n10MB_v16000_hgb ['overall', 'common', 'rare']\n   overall {'point': 0.003876, 'ci95_lo': 0.003073, 'ci95_hi': 0.004768}\n   common {'point': -0.010794, 'ci95_lo': -0.023568, 'ci95_hi': 0.001662}\n   rare {'point': 0.003778, 'ci95_lo': 0.002947, 'ci95_hi': 0.004596}\n50MB_v8000_ridge ['overall', 'common', 'rare']\n   overall {'point': 0.005158, 'ci95_lo': 0.004063, 'ci95_hi': 0.006351}\n   common {'point': -0.037831, 'ci95_lo': -0.062491, 'ci95_hi': -0.013843}\n   rare {'point': 0.005179, 'ci95_lo': 0.003911, 'ci95_hi': 0.006344}\n50MB_v8000_hgb ['overall', 'common', 'rare']\n   overall {'point': 0.00341, 'ci95_lo': 0.002772, 'ci95_hi': 0.004063}\n   common {'point': -0.01035, 'ci95_lo': -0.025563, 'ci95_hi': 0.006327}\n   rare {'point': 0.003382, 'ci95_lo': 0.002696, 'ci95_hi': 0.004052}\n50MB_v16000_ridge ['overall', 'common', 'rare']\n   overall {'point': 0.003091, 'ci95_lo': 0.001743, 'ci95_hi': 0.004475}\n   common {'point': -0.030589, 'ci95_lo': -0.061971, 'ci95_hi': -0.002196}\n   rare {'point': 0.003204, 'ci95_lo': 0.001816, 'ci95_hi': 0.004639}\n50MB_v16000_hgb ['overall', 'common', 'rare']\n   overall {'point': 0.005574, 'ci95_lo': 0.00475, 'ci95_hi': 0.006398}\n   common {'point': -0.014272, 'ci95_lo': -0.02692, 'ci95_hi': -0.001196}\n   rare {'point': 0.005466, 'ci95_lo': 0.004651, 'ci95_hi': 0.006248}\n{\n\"boundary_gain_unigram\": {\n\"point\": 0.003227597453717368,\n\"ci95_lo\": 0.0018834784720681245,\n\"ci95_hi\": 0.0045866879225987655\n},\n\"boundary_gain_bpe\": {\n\"point\": -0.0003455426919949378,\n\"ci95_lo\": -0.00152587562380158,\n\"ci95_hi\": 0.000834142464664557\n},\n\"D_gain_unigram_minus_bpe\": {\n\"point\": 0.0035731401457123058,\n\"ci95_lo\": 0.002343369736693396,\n\"ci95_hi\": 0.004755681445673633\n},\n\"D_boundary_raw_A2_minus_A3\": {\n\"point\": -0.014541197098842162,\n\"ci95_lo\": -0.01737232637258966,\n\"ci95_hi\": -0.011607787249176545\n},\n\"boundary_gain_unigram_vs_length_count\": {\n\"point\": 0.07397852681899095,\n\"ci95_lo\": 0.07201901485041218,\n\"ci95_hi\": 0.07612173509276587\n},\n\"boundary_gain_bpe_vs_length_count\": {\n\"point\": 0.05356275298038088,\n\"ci95_lo\": 0.05182829511756217,\n\"ci95_hi\": 0.055288984952606215\n},\n\"randomcut_gain_unigram\": {\n\"point\": 0.0037543904129500594,\n\"ci95_lo\": 0.0032755346751754443,\n\"ci95_hi\": 0.004240692422585786\n},\n\"randomcut_gain_bpe\": {\n\"point\": 0.003694009170287116,\n\"ci95_lo\": 0.0032526184483972474,\n\"ci95_hi\": 0.004142173257437828\n},\n\"boundary_minus_randomcut_unigram\": {\n\"point\": -0.0005267929592326914,\n\"ci95_lo\": -0.0017984333075302616,\n\"ci95_hi\": 0.0007100618522623459\n},\n\"boundary_minus_randomcut_bpe\": {\n\"point\": -0.004039551862282054,\n\"ci95_lo\": -0.005106075745446329,\n\"ci95_hi\": -0.0029485070394470944\n},\n\"D_randomcut_unigram_minus_bpe\": {\n\"point\": 6.0381242662943535e-05,\n\"ci95_lo\": -0.0003990717231489416,\n\"ci95_hi\": 0.0005232318040951367\n},\n\"placebo_check_A2_minus_placebo\": {\n\"", "stderr": "\nShell cwd was reset to /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_3_gen_viz/gen_viz_2", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [12] TOOL CALL — Bash · 2026-12-23 14:20:44 UTC

```
Read data figure skill doc:
S=/ai-inventor/.claude/skills/aii-data-fig-gen; ls -R $S | head -50; sed -n 1,200p $S/SKILL.md
```

### [13] TOOL RESULT — Bash · 2026-12-23 14:20:44 UTC

````
{"stdout": "/ai-inventor/.claude/skills/aii-data-fig-gen:\nSKILL.md\n_typos.toml\nscripts\n\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts:\nchart_common.py\nchart_examples.py\nchart_gen.py\nchart_geometry.py\nchart_renderers.py\nchart_renderers_cluster.py\nchart_renderers_compare.py\nchart_renderers_dist.py\nchart_renderers_eval.py\nchart_renderers_extra.py\nchart_renderers_more.py\nchart_renderers_sets.py\nchart_renderers_stats.py\nchart_search.py\nchart_style.py\nchart_validate.py\nchartmimic_corpus.py\nchartmimic_index.json\nchartmimic_index_build.py\n---\nname: aii-data-fig-gen\ndescription: \"Renders publication-quality DATA FIGURES deterministically from a JSON spec via matplotlib — bar, line, scatter, heatmap, confusion matrix, box, violin, histogram, ECDF, ROC/PR, calibration, scaling law, Pareto frontier, forest/CI, volcano, dendrogram, clustermap, network graph, lettered multi-panel composites — as vector PDF plus PNG. Use whenever a figure plots numbers that already exist, so the drawing cannot disagree with them, and for hand-written matplotlib that must match the paper's house style. Triggers: chart, plot, graph, data figure, figure_type='data', confusion matrix, ablation grid, training curve, ROC, precision-recall, colourblind palette, Type 42 fonts, chart spec JSON. NOT for: figures with no dataset — architecture and flow diagrams, conceptual artwork, cover images — which go to aii-concept-fig-gen; charts that must live inside an Excel workbook are amg-meta-computer-use (Excel); displaying a rendered file is amg-meta-computer-use (Mac apps).\"\nmetadata:\n  is_adrian_approved: true\n  category: writing-and-figures\n---\n\n# Data figures — charts rendered from their numbers\n\nDeterministic figures from a JSON spec: the numbers go in, matplotlib draws\nthem, and the picture cannot disagree with the data. Nothing is generated by\na model, so a bar is the height of its value and every axis is computed.\nRe-running a spec gives a byte-identical PNG; the PDF differs only in its\nembedded creation timestamp.\n\n## Data figure or concept figure?\n\n| The figure is… | Use |\n|---|---|\n| A chart of numbers you have | **this skill** |\n| A confusion matrix, ablation grid, correlation | **this skill** |\n| A scaling law, training curve, Pareto trade-off | **this skill** |\n| Artwork, a metaphor, a cover image | `aii-concept-fig-gen` |\n| An architecture or flow diagram | `aii-concept-fig-gen` |\n\nIn that table **this skill** means a data figure and `aii-concept-fig-gen` a\nconcept figure. For an architecture or flow diagram, read *Limits* first.\n\nThe test is whether the figure has underlying numbers. If it does, an image\nmodel will approximate them — bars that do not match their labels, axis\nticks that do not divide evenly, invented data points. That failure is\ninvisible to a reviewer of the prompt and obvious to a reviewer of the\npaper.\n\n## Use a generator when one fits — hand-write only when none does\n\nThe generators are a menu, not a fence. Every type below is a shortcut that\nalready has the house style, the data-integrity guards and the layout fixes\nbaked in, so reaching for one is almost always less work than plotting by\nhand and the result is consistent with every other figure in the paper.\n\n**Check `--list-types` first.** If a type matches what you need, use it.\nDon't know the name? `--search \"<the question your figure answers>\"` ranks\nthe catalogue by intent rather than by name — `--search \"before and after\nper method\"` puts `slope` first and `dumbbell` second.\nTwo-thirds of research figures are a bar, a line, a scatter or a heatmap,\nand those are solved.\n\n`--search` spans **two corpora** and labels every hit with which one it\ncame from:\n\n| label | what it is | what to do |\n|---|---|---|\n| `ours: <type>` | one of our 61 types | `--example`, edit, render |\n| `chartmimic: <task>/<id>` | a published figure | read its `.py` |\n\nA `chartmimic:` hit is a **reference, not a spec.** It is a human-curated\nfigure from a STEM paper with the matplotlib that draws it — from\nChartMimic ([arXiv:2406.09961](https://arxiv.org/abs/2406.09961)), 4,800 of\nthem over 22 categories. Adapting one is a *hand-written* figure: no house\nstyle, no data-integrity guards, no layout passes unless you call them, so\neverything above about hand-written figures still applies. The search\nprints the path to its code under every such hit. Generators outrank\nexemplars on a tie, because a generator is the runnable answer.\n\nReach for an exemplar in exactly two cases: **nothing in the catalogue\nfits** (see the gap table below), or you want to see how a published figure\ndid something — a twin axis, a labelled contour — in working code.\n`--corpus ours|chartmimic|all` narrows the search; the default is `all`.\n\n**If nothing fits, write matplotlib yourself** — that is expected and\nsupported, not a failure. Novel or one-off figures exist. When you do:\n\n```python\nimport sys; sys.path.insert(0, \"<skill>/scripts\")\nimport matplotlib.pyplot as plt\nfrom chart_geometry import assert_text_is_legible, fit_point_labels\nfrom chart_style import (\n    apply_house_style, apply_color_map, PALETTE, literal, place_legend, place_point_label,\n    fit_legends, clear_legends_of_data, fit_tick_labels, fit_titles,\n    rasterize_dense_clouds, fit_canvas_to_fixed_aspect, assert_legends_clear_of_data,\n    assert_series_are_distinguishable, assert_axis_names_are_unique,\n)\n\napply_house_style()                 # fonts, palette, grid, Type-42 PDF fonts\nfig, ax = plt.subplots(figsize=(6.5, 3.66), layout=\"constrained\")\n...\nplace_legend(ax, loc=\"best\")        # a legend fit_legends can reflow\nplace_point_label(ax, literal(\"Ours\"), (1, 2))   # a name, nudged off the data\napply_color_map(fig, {\"Ours\": PALETTE[0]})  # the paper's colour map, by series name\nfit_legends(fig)                    # reflow a legend wider than its axes\nclear_legends_of_data(fig)          # move it below the axes if it sits on data\nfit_tick_labels(fig)                # wrap/tilt tick labels that would collide\nfit_titles(fig)                     # wrap any title wider than its axes\nclear_legends_of_data(fig)          # AGAIN — the two above reshaped the axes\nfit_point_labels(fig)               # move point names off markers and curves\nrasterize_dense_clouds(fig)         # >25k points as a bitmap, text stays vector\nfit_canvas_to_fixed_aspect(fig)     # square-cell imshow grid: height to the grid\nassert_text_is_legible(fig)         # raises if any text collides or is cut off\nassert_legends_clear_of_data(fig)   # raises if a legend still hides its data\nassert_series_are_distinguishable(fig)  # raises on two identical legend keys\nassert_axis_names_are_unique(fig)   # raises if one name labels two positions\nfig.savefig(\"figX_v0.pdf\")          # vector, so LaTeX renders text at page res\n```\n\nCall the fitters in that order — the legend decides how much room the axes\nhas, whether it then has to move out of the data is only knowable once it is\nplaced, tick labels change the axes height, the title is measured against the\naxes it ends up on, and a point's name can only be placed once nothing above\nit will move the point again. `clear_legends_of_data` appears TWICE on\npurpose: it decides by measuring, and the two passes between its calls shrink\nthe axes under a legend that is already placed and a fixed size. A wrapped\ntitle took a lone chart from 179 px of axes height to 141, and a legend that\ncovered nothing before covered half a curve after — with the mover's turn\nalready past, so the figure was refused rather than fixed. The first call\nstill has to happen first, because the room the legend needs is an input to\nthe passes below it. Two further gates are warning-based and so are\nnot in the snippet: `assert_layout_applied` and `assert_all_glyphs_rendered`\nread what matplotlib warned about during the draw, so they need the figure\nbuilt inside `warnings.catch_warnings(record=True)` — worth doing, since a\nmissing glyph is only ever a warning and ships as a hollow box.\n`place_legend` and `place_point_label` are how\nthe fitters find what to fix: a legend built with a bare `ax.legend` cannot\nbe reflowed, and a name written with a bare `ax.annotate` will not be moved\noff the marker it landed on.\n\nThat keeps a hand-written figure looking like the rest of the paper and\nstill gets you colourblind-safe colours, submission-compliant fonts, no\nclipped labels and no overprinted ones. What you lose is the data-integrity\nchecking — so verify the numbers yourself.\n\n**If you hand-write the same figure type twice, add a renderer instead.**\n`chart_renderers*.py` — one function, `(ax, spec) -> None`, registered in\nits family's dict. That is how this catalogue got here.\n\n## Use it\n\n```bash\nSKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-data-fig-gen\"\nG=\"$SKILL_DIR/scripts/chart_gen.py\"\n\npython \"$G\" --list-types            # the catalogue\npython \"$G\" --search \"compare distributions across groups\"   # find it by intent\npython \"$G\" --search \"pie wedges\" --corpus chartmimic         # exemplars only\npython \"$G\" --audit                 # what ChartMimic has that we do not\npython \"$G\" --example bar           # a complete spec to copy and edit\npython \"$G\" --spec fig1.json --out figures/fig1\n```\n\n`python` here is the pipeline image's interpreter, which has matplotlib and\nscipy installed system-wide. Outside the image use the project venv —\n`.venv/bin/python` — since a bare `python3` will not have them.\n\nWrites `figures/fig1.pdf` **and** `figures/fig1.png`. The PDF is the\ndeliverable — LaTeX renders vector text at page resolution, so it stays\nsharp and selectable at any zoom. The PNG exists so you can read the figure\nback and look at it.\n\n`--format pdf`, `--format png`, `--format pdf,png,svg` narrows the output.\nSVG keeps its labels as TEXT rather than paths, so it stays editable and\nsearchable. EPS is refused: the PostScript backend cannot draw transparency\nand flattens it silently, which the house style uses on nine of every ten\nfigures — the file would not match the PNG you checked.\n`--spec -` reads the spec from stdin.\n\nRuns on `matplotlib` + `numpy`, both already `aii_pipeline` dependencies —\nnothing to install.\n\n## The catalogue\n\n`--example <type>` prints a complete spec for any of these. The \"choose it\nover\" half of each entry is the useful one: most figures have two plausible\ntypes and the choice between them is what decides whether a reviewer reads\nthe point.\n\n### Comparing categories\n\n- `bar` — draws: Vertical bars, grouped or stacked, optional error bars.\n  Choose it over: The default. `barh` if names are long.\n- `barh` — draws: Horizontal bars — labels on the y-axis with room to run.\n  Choose it over: `bar`, whenever names exceed ~40 chars, or for a ranking.\n- `lollipop` — draws: A stem and a dot per category. Choose it over: `barh`,\n  past ~20 categories, where bars become a picket fence.\n- `dumbbell` — draws: Two markers per row joined by a line. Choose it over:\n  Paired bars, when the GAP between them is the story.\n- `slope` — draws: One line per item from a before value to an after value.\n  Choose it over: Paired bars, when which items changed RANK is the story.\n- `bump` — draws: Rank against time, one line per item; the crossings are\n  the finding. Choose it over: `slope`, which shows a reordering for exactly\n  TWO time points and cannot show the path between more.\n- `volcano` — draws: Effect size against significance, with both thresholds\n  drawn. Choose it over: A `bar` of effects, which cannot show what survived\n  correction, or a table of p-values, which cannot show what was big enough\n  to matter.\n- `diverging` — draws: Signed bars either side of zero, sorted. Choose it\n  over: `bar`, for deltas — direction reads instantly.\n- `waterfall` — draws: Steps from a starting total to a final total. Choose\n  it over: `bar`, for an ablation — it shows contributions compounding.\n- `bar_sig` — draws: Grouped bars with significance brackets and stars.", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
````

### [14] TOOL CALL — Bash · 2026-12-23 14:20:44 UTC

```
List chart types and forest example spec:
S=/ai-inventor/.claude/skills/aii-data-fig-gen; python3 $S/scripts/chart_gen.py --list-types 2>&1 | head -60; python3 $S/scripts/chart_gen.py --example forest 2>&1 | head -120
```

### [15] TOOL RESULT — Bash · 2026-12-23 14:20:54 UTC

```
{"stdout": "chart types (use as the spec's 'type'):\n\n  acf            Autocorrelation of one series against lag, with its significance band.\n  area           Stacked areas — how a total divides into parts across a continuous axis.\n  bar            Grouped or stacked bars, with optional error bars.\n  bar_sig        Grouped bars with significance brackets and stars over the named pairs.\n  barh           Horizontal bars, one per category.\n  beeswarm       Every observation as a point, spread sideways in proportion to density.\n  bland_altman   Bland-Altman plot — the difference between two methods against their mean.\n  box            Box plots over raw samples — median, quartiles, whiskers, outliers.\n  bubble         Scatter with a third variable encoded as marker AREA, plus a size key.\n  bump           Rank over time, one line per item — who overtook whom, and when.\n  calibration    Reliability diagram — observed frequency against predicted probability.\n  catmap         A grid whose cells hold a CATEGORY, not a magnitude.\n  cd_diagram     Critical-difference diagram — mean ranks with Nemenyi significance bars.\n  clustermap     A heatmap whose rows and columns are reordered into their clusters.\n  contour        Filled contours of a 2-D field, with the levels labelled on the lines.\n  corr           Correlation matrix on a diverging colour map centred at zero.\n  dendrogram     Hierarchical clustering of the rows, drawn as a tree with merge heights.\n  diverging      Signed bars either side of zero, sorted — who gained and who lost.\n  dumbbell       Two markers per row joined by a line — for when the GAP is the story.\n  ecdf           Empirical CDFs — compares whole distributions without binning choices.\n  fan            A median with nested quantile bands around it.\n  forest         Effect sizes with confidence intervals, one row per item.\n  funnel         Stage-by-stage attrition, each stage a bar with what survived it.\n  heatmap        Annotated matrix — confusion matrices, correlation, ablation grids.\n  hexbin         Hexagonal density bins with a labelled colourbar.\n  hist           Histogram of one or more samples, binned into counts or density.\n  hist2d         A joint distribution of two variables as a binned density grid.\n  joint          A scatter with the marginal distribution of each variable beside it.\n  learning_curve Score against training-set size, with ±1 std bands over the repeats.\n  line           Multi-series lines with optional shaded uncertainty bands.\n  lollipop       A stem and a dot per category — a bar chart that survives many categories.\n  network        A graph as nodes and links, laid out by a deterministic force model.\n  parallel       Parallel coordinates — one polyline per configuration across independently scaled axes.\n  pareto         Scatter with the non-dominated frontier drawn through it.\n  pr             Precision-recall curves, each labelled with its average precision.\n  qq             Normal Q-Q plot — sample quantiles against theoretical normal quantiles.\n  quiver         A field of arrows — where each sample is, and where it went.\n  radar          A closed polygon per method over three or more metrics on one circular axis.\n  raincloud      Half violin, box and jittered raw points, one column per group.\n  residual       Residuals against fitted values, with the zero line.\n  ridgeline      Stacked density curves, one row per group, overlapping slightly.\n  roc            ROC curves, each labelled with an AUC integrated from its drawn points.\n  sankey         Flows between stages, drawn at widths proportional to their magnitude.\n  scaling        Log-log scaling curve with a fitted power law.\n  scatter        Scatter with an optional least-squares fit and its equation.\n  seqheat        A per-token quantity drawn on the tokens themselves.\n  slope          Before/after slope chart — one line per item, showing which items changed rank.\n  speedup        Measured speedup against worker count, with the ideal linear reference.\n  splom          Every pair of variables as a scatter, distributions on the diagonal.\n  stacked_pct    Composition as percentages — every bar fills the full height.\n  step           A piecewise-constant series — the value holds, then jumps.\n  strip          Every raw observation as a jittered point, one column per group.\n  survival       Kaplan-Meier survival curves, with censoring ticks and Greenwood bands.\n  timeline       Gantt-style horizontal spans, one row per task.\n  tree           A rooted tree from a structure you already have.\n  treemap        Nested rectangles whose AREA is proportional to their value.\n  upset          Set intersections as sorted bars over a dot matrix of memberships.\n  violin         Violin plots — the full density of each distribution, mirrored.\n{\n  \"type\": \"forest\",\n  \"null_line\": 0.0,\n  \"title\": \"Effect of each component (95% CI)\",\n  \"xlabel\": \"\\u0394 accuracy (points)\",\n  \"aspect\": \"4:3\",\n  \"categories\": [\n    \"Retrieval\",\n    \"Reranking\",\n    \"Self-consistency\",\n    \"Tool use\"\n  ],\n  \"series\": [\n    {\n      \"values\": [\n        8.4,\n        3.1,\n        5.7,\n        0.6\n      ],\n      \"errors\": [\n        1.2,\n        1.0,\n        1.4,\n        1.1\n      ]\n    }\n  ]\n}", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [16] TOOL CALL — Bash · 2026-12-23 14:20:56 UTC

```
Inspect forest renderer options:
S=/ai-inventor/.claude/skills/aii-data-fig-gen/scripts; grep -n "def _forest\|def render_forest\|\"forest\"" $S/*.py | head; f=$(grep -ln "def .*forest" $S/*.py | head -1); echo $f; n=$(grep -n "def .*forest" $f | head -1 | cut -d: -f1); sed -n "${n},$((n+90))p" $f
```

### [17] TOOL RESULT — Bash · 2026-12-23 14:20:56 UTC

```
{"stdout": "/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_examples.py:209:    \"forest\": {\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_examples.py:210:        \"type\": \"forest\",\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_gen.py:151:    \"forest\",\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers.py:126:                    'grouped bars (drop \"stacked\") or a \"forest\" chart for signed '\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers.py:645:def render_forest(ax, spec: dict) -> None:\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers.py:744:    \"forest\": render_forest,\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_search.py:99:        \"forest\",\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_search.py:124:    \"uncertainty\": (\"forest\", \"fan\", \"line\", \"bar\", \"learning_curve\", \"survival\", \"box\"),\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_search.py:125:    \"significance\": (\"bar_sig\", \"volcano\", \"forest\", \"cd_diagram\", \"acf\"),\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_search.py:126:    \"effect size\": (\"forest\", \"volcano\", \"diverging\", \"dumbbell\"),\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers.py\ndef render_forest(ax, spec: dict) -> None:\n    \"\"\"Effect sizes with confidence intervals, one row per item.\n\n    The right figure for an ablation or a per-benchmark delta: it shows\n    whether an interval crosses zero, which a bar chart obscures.\n    \"\"\"\n    series = _series(spec)\n    s = series[0]\n    values = _numbers(s.get(\"values\"), \"series[0].values\")\n    errs = (\n        _error_bars(s.get(\"errors\"), \"series[0].errors\", expect=values.size)\n        if s.get(\"errors\")\n        else np.zeros(values.size)\n    )\n    labels = _labels(spec, values.size)\n    y = np.arange(values.size)\n\n    ax.errorbar(\n        values,\n        y,\n        xerr=errs,\n        fmt=\"o\",\n        color=PALETTE[0],\n        ecolor=\"#333333\",\n        elinewidth=1.2,\n        capsize=3,\n        markersize=6,\n    )\n    ax.axvline(spec.get(\"null_line\", 0.0), color=\"#999999\", linestyle=\"--\", linewidth=1)\n    ax.set_yticks(y, labels=labels)\n    ax.invert_yaxis()\n    ax.grid(axis=\"x\", visible=True)\n    ax.grid(axis=\"y\", visible=False)\n\n\ndef render_pareto(ax, spec: dict) -> None:\n    \"\"\"Scatter with the non-dominated frontier drawn through it.\n\n    Standard for cost/quality trade-offs. The frontier is computed, so it\n    cannot disagree with the points.\n\n    ``logx`` puts cost on a log scale, which is usually what a cost axis\n    wants: the cheap end is where the trade-offs are, and a linear axis\n    crushes them against zero. ``frontier`` (default true) draws the line.\n    \"\"\"\n    series = _series(spec)\n    for i, s in enumerate(series):\n        y = _numbers(s.get(\"values\"), f\"series[{i}].values\")\n        x = _numbers(s.get(\"x\"), f\"series[{i}].x\", expect=y.size)\n        colour = PALETTE[i % len(PALETTE)]\n        ax.scatter(\n            x,\n            y,\n            s=46,\n            color=colour,\n            marker=series_marker(spec, s, i),\n            label=literal(s.get(\"label\")) if s.get(\"label\") else None,\n            zorder=3,\n        )\n        for xi, yi, name in zip(x, y, _labels(s, x.size), strict=False):\n            place_point_label(ax, name, (xi, yi), fontsize=8)\n        if flag(spec, \"frontier\", True) and x.size:\n            # Sort by x ascending, and within one x by y DESCENDING. Sorting on\n            # x alone left equal-x points in spec order, so the walk below took\n            # whichever came first: with (1, 2) listed before (1, 5) the\n            # staircase ran through (1, 2), a point another point beats on the\n            # same cost. The same four points in the other order gave a\n            # different frontier, which a computed frontier must never do.\n            order = np.lexsort((-y, x))\n            fx, fy, best = [], [], -np.inf\n            for xi, yi in zip(x[order], y[order], strict=False):\n                if yi > best:\n                    best = yi\n                    fx.append(xi)\n                    fy.append(yi)\n            ax.step(fx, fy, where=\"post\", color=colour, alpha=0.5, linewidth=1.4, zorder=2)\n    # As in ``scatter``: a masked point is one the FRONTIER was computed from\n    # and the reader cannot see, so the staircase would claim a corner that\n    # nothing on the canvas supports.\n    if flag(spec, \"logx\"):\n        for i, s in enumerate(series):\n            _require_positive(_numbers(s.get(\"x\"), f\"series[{i}].x\"), f\"series[{i}].x\", \"x\")\n        ax.set_xscale(\"log\")\n        fix_log_ticks(ax, \"x\")\n    _legend(ax, spec, series)\n\n\n_CORE_RENDERERS = {\n    \"bar\": render_bar,\n    \"barh\": render_barh,\n    \"line\": render_line,", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [18] TOOL CALL — Bash · 2026-12-23 14:20:58 UTC

```
Search spec keys for axis limits and reference lines:
S=/ai-inventor/.claude/skills/aii-data-fig-gen/scripts; grep -n "xlim\|xticks\|vline\|reference\|\"xticks\"\|xscale" $S/chart_gen.py $S/chart_common.py $S/chart_style.py $S/chart_validate.py | head -60; grep -n "def _series\|def _labels\|def _legend\|def render_line" $S/chart_renderers.py | head
```

### [19] TOOL RESULT — Bash · 2026-12-23 14:20:58 UTC

```
{"stdout": "/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_gen.py:142:    if spec.get(\"xlim\"):\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_gen.py:143:        _limits_must_cover_data(ax, \"x\", spec[\"xlim\"])\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_gen.py:144:        ax.set_xlim(*spec[\"xlim\"])\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_gen.py:289:        # global reference to a figure whether or not anyone returns it — so a\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_style.py:232:    \"\"\"Preference list, with an explicit ``family`` taking priority.\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_style.py:332:            # preference: IEEE and ACM submission systems REJECT PDFs containing\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_style.py:673:    lo, hi = ax.get_xlim() if which == \"x\" else ax.get_ylim()\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_style.py:1063:    if ax.get_xscale() != \"linear\":\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_style.py:1102:        (x0, x1), (y0, y1) = ax.get_xlim(), ax.get_ylim()\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_validate.py:226:    _limits(spec, \"xlim\")\n201:def render_line(ax, spec: dict) -> None:", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [20] TOOL CALL — Bash · 2026-12-23 14:21:00 UTC

```
Read chart_gen axis handling and aspect:
S=/ai-inventor/.claude/skills/aii-data-fig-gen/scripts; sed -n 100,200p $S/chart_gen.py; grep -n "aspect\|def _labels" $S/chart_gen.py $S/chart_renderers.py | head -30
```

### [21] TOOL RESULT — Bash · 2026-12-23 14:21:00 UTC

```
{"stdout": "    a legitimate wish, but it has to be a stated one: silently flattening the\n    comparison the figure exists to show is not a zoom, it is a lie.\n    \"\"\"\n    lo, hi = float(bounds[0]), float(bounds[1])\n    interval = ax.dataLim.intervaly if axis == \"y\" else ax.dataLim.intervalx\n    d_lo, d_hi = float(interval[0]), float(interval[1])\n    if not (math.isfinite(d_lo) and math.isfinite(d_hi)):\n        return\n    # A hair of tolerance so a limit set exactly at the data edge is fine.\n    span = max(abs(d_hi - d_lo), 1e-9)\n    if d_lo < lo - span * 1e-6 or d_hi > hi + span * 1e-6:\n        raise SpecError(\n            f\"'{axis}lim' is [{lo:g}, {hi:g}] but the data runs {d_lo:g}..{d_hi:g}, \"\n            \"so part of it would be cropped out of the figure without any \"\n            \"indication. Widen the limit, or drop it and let the axis fit the data.\"\n        )\n\n\ndef _draw(ax, spec: dict, *, draw_title: bool = True) -> None:\n    \"\"\"Render one spec onto ``ax`` and apply its shared cosmetic keys.\n\n    ``draw_title`` is False for a lone chart whose spec did not ask for\n    ``show_title``: see :func:`_shows_title`. A panel's sub-specs always draw\n    theirs, because there the title is the cell's heading.\n    \"\"\"\n    kind = spec.get(\"type\")\n    renderer = RENDERERS.get(kind)\n    if renderer is None:\n        raise SpecError(\n            f\"unknown chart type {kind!r}. Available: {', '.join(sorted(RENDERERS))}, panel\"\n        )\n    renderer(ax, spec)\n    title = spec.get(\"title\")\n    if title and draw_title:\n        ax.set_title(literal(title))\n    if spec.get(\"xlabel\"):\n        ax.set_xlabel(literal(spec[\"xlabel\"]))\n    if spec.get(\"ylabel\"):\n        ax.set_ylabel(literal(spec[\"ylabel\"]))\n    if spec.get(\"ylim\"):\n        _limits_must_cover_data(ax, \"y\", spec[\"ylim\"])\n        ax.set_ylim(*spec[\"ylim\"])\n    if spec.get(\"xlim\"):\n        _limits_must_cover_data(ax, \"x\", spec[\"xlim\"])\n        ax.set_xlim(*spec[\"xlim\"])\n\n\n# Charts whose rows run down the page: their natural height is a function of\n# how many rows there are, not a fixed ratio.\n_ROW_ORIENTED = {\n    \"barh\",\n    \"forest\",\n    \"dumbbell\",\n    \"lollipop\",\n    \"diverging\",\n    \"funnel\",\n    \"timeline\",\n}\n\n# Charts that are geometrically square. On a 16:9 canvas a radar shrinks to\n# the middle third with dead margins either side, because the plot cannot use\n# width it has no radius for.\n_SQUARE = {\"radar\", \"corr\", \"qq\", \"roc\", \"pr\", \"calibration\", \"splom\", \"quiver\"}\n\n\n# The most columns a panel grid can carry at the default 7-inch text width.\n# Measured, not chosen: at four columns each cell is 1.75 in wide, which is\n# less than a labelled chart needs, and constrained layout collapses the axes\n# to zero. Three columns render at every panel count up to the maximum.\n_MAX_DEFAULT_PANEL_COLS = 3\n\n\ndef _default_ncols(count: int) -> int:\n    \"\"\"Columns for a panel grid the spec did not pin.\n\n    A fixed two columns turned nine panels into a 2x5 tower that constrained\n    layout could not place at all, so nine, twelve and sixteen panels simply\n    could not be produced. Squaring the grid keeps cells close to a chart's\n    natural shape, capped where the cells get too narrow to label.\n    \"\"\"\n    return max(1, min(_MAX_DEFAULT_PANEL_COLS, math.ceil(math.sqrt(max(1, count)))))\n\n\ndef _default_aspect(spec: dict, width: float = PAPER_TEXT_WIDTH_IN) -> str:\n    \"\"\"Aspect to use when the spec doesn't pin one.\n\n    A four-row forest plot on a 4:3 canvas strands each row in its own band\n    of whitespace. Sizing height to the row count keeps the spacing even\n    whether there are three rows or fifteen. Those heights are inches of\n    type, so they are written against the figure's actual ``width``.\n    \"\"\"\n    kind = spec.get(\"type\")\n    if kind in _SQUARE:\n        return \"1:1\"\n    if kind == \"panel\":\n        # One 16:9 canvas for every grid shape letterboxed the cells: a 3x3\n        # grid gave each panel a 5:1 strip. Deriving the canvas from the grid\n        # keeps every cell about 4:3 whatever the panel count.\n        panels = spec.get(\"panels\") or []\n        ncols = int(spec.get(\"ncols\") or _default_ncols(len(panels)))\n        nrows = max(1, -(-len(panels) // max(1, ncols)))\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_gen.py:77:    fit_canvas_to_fixed_aspect,\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_gen.py:183:def _default_aspect(spec: dict, width: float = PAPER_TEXT_WIDTH_IN) -> str:\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_gen.py:282:    aspect = spec.get(\"aspect\") or _default_aspect(spec, width)\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_gen.py:285:        size = figsize_for(aspect, width)\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_gen.py:298:            if not spec.get(\"aspect\"):\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_gen.py:299:                # Only the DEFAULT canvas: a pinned aspect is the caller's\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_gen.py:301:                fit_canvas_to_fixed_aspect(fig)\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_gen.py:309:    size = figsize_for(aspect, width)\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers.py:9:aspect falls back to a sane default — these specs are authored by a model,\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers.py:383:    im = ax.imshow(matrix, cmap=cmap, vmin=vmin, vmax=vmax, aspect=\"auto\")", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [22] TOOL CALL — Bash · 2026-12-23 14:21:02 UTC

```
Find reference-line support across renderers:
S=/ai-inventor/.claude/skills/aii-data-fig-gen/scripts; grep -n "axvline\|axhline\|spec.get(\"ref\|\"ref_lines\|\"hlines\|\"vlines\|\"annot" $S/chart_renderers*.py | head -30; grep -n "def render_dumbbell\|def render_scatter\|def render_bubble" $S/chart_renderers*.py
```

### [23] TOOL RESULT — Bash · 2026-12-23 14:21:02 UTC

```
{"stdout": "/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers.py:154:            if flag(spec, \"annotate\"):\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers.py:406:    if flag(spec, \"annotate\", True):\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers.py:673:    ax.axvline(spec.get(\"null_line\", 0.0), color=\"#999999\", linestyle=\"--\", linewidth=1)\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_cluster.py:315:    if flag(spec, \"annotate\", False):\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_compare.py:353:    ax.axvline(0.0, color=\"#DDDDDD\", linewidth=0.9, zorder=1)\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_compare.py:354:    ax.axvline(1.0, color=\"#DDDDDD\", linewidth=0.9, zorder=1)\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_compare.py:413:    annotate = flag(spec, \"annotate\")\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_compare.py:474:    annotate = flag(spec, \"annotate\")\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_compare.py:494:            ax.axvline(baseline, color=\"#333333\", linewidth=0.9, zorder=1)\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_compare.py:513:            ax.axhline(baseline, color=\"#333333\", linewidth=0.9, zorder=1)\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_compare.py:624:        ax.axhline(0.0, color=\"#333333\", linewidth=0.8, zorder=1)\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_compare.py:626:    if flag(spec, \"annotate\", True):\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_compare.py:684:    ax.axvline(0.0, color=\"#333333\", linewidth=1.0, zorder=3)\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_compare.py:689:    annotate = flag(spec, \"annotate\")\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_dist.py:828:    if flag(spec, \"annotate\", True):\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_dist.py:1149:        ax.axvline(\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_eval.py:472:        ax.axhline(baseline, linestyle=\"--\", label=f\"Chance ({baseline:.3f})\", **_GUIDE)\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_extra.py:152:    ax.axhline(0.0, color=\"#333333\", linewidth=1.0)\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_extra.py:208:        if flag(spec, \"annotate\"):\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_extra.py:388:    if flag(spec, \"annotate\"):\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_more.py:187:    ax.axhline(-np.log10(alpha), color=\"#333333\", linewidth=1.0, linestyle=\"--\")\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_more.py:190:            ax.axvline(edge, color=\"#333333\", linewidth=1.0, linestyle=\"--\")\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_sets.py:524:    if flag(spec, \"annotate\", True):\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_stats.py:1196:        ax.axhline(value, **style)\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_stats.py:1341:    ax.axhline(0.0, color=\"#333333\", linewidth=1.0, zorder=1)\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers.py:244:def render_scatter(ax, spec: dict) -> None:\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_compare.py:365:def render_dumbbell(ax, spec: dict) -> None:\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_dist.py:355:def render_bubble(ax, spec: dict) -> None:", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [24] TOOL CALL — Bash · 2026-12-23 14:21:10 UTC

```
Look for reference-line keys in stats and compare renderers:
S=/ai-inventor/.claude/skills/aii-data-fig-gen/scripts; sed -n 1170,1200p $S/chart_renderers_stats.py; sed -n 330,365p $S/chart_renderers_compare.py; grep -n "^_[A-Z_]* = {\|^[A-Z_]* = {" $S/chart_renderers*.py | head -30
```

### [25] TOOL RESULT — Bash · 2026-12-23 14:21:10 UTC

```
{"stdout": "    if spread == 0.0:\n        raise SpecError(\n            f\"every pair differs by exactly {bias:g}, so both limits of agreement \"\n            \"land on the bias line and their three labels print on top of each \"\n            \"other. A constant offset is a calibration constant, not an agreement \"\n            \"study — state it in the text.\"\n        )\n    upper, lower = bias + _Z95 * spread, bias - _Z95 * spread\n\n    # Each line is labelled with its own value, in a margin opened to the\n    # right of the last point and measured to fit them. Sitting them on top\n    # of the data instead is the usual rendering and the usual defect: the\n    # widest label is \"−1.96 SD\", the lower limit is where the outliers are,\n    # and a plate over three of them hides the points the limit is about.\n    labels = (\n        (upper, f\"+1.96 SD  {number(upper, '.3g')}\", {\"linestyle\": \"--\", **_GUIDE}),\n        (bias, f\"Bias  {number(bias, '.3g')}\", {\"color\": _INK, \"linewidth\": 1.2, \"zorder\": 2}),\n        (lower, f\"−1.96 SD  {number(lower, '.3g')}\", {\"linestyle\": \"--\", **_GUIDE}),\n    )\n    note = matplotlib.rcParams[\"font.size\"] - 1.5\n    left, right = float(average.min()), float(average.max())\n    widest = max(_text_widths_in([t for _, t, _ in labels], ax.figure, size=note)) + 0.14\n    per_inch = max(right - left, 1e-9) / max(1.0, _plot_width_in(ax, margin_in=0.85) - widest)\n    pad = max((right - left) * 0.03, 1e-9)\n    ax.set_xlim(left - pad, right + widest * per_inch)\n    for value, text, style in labels:\n        ax.axhline(value, **style)\n        # Sitting ON the line rather than centred over it: the line runs to\n        # the edge of the frame underneath, so a centred label would need a\n        # plate, and a plate leaves a visible break in a dashed line.\n        ax.text(\n    # Labels get their own y positions so near-equal items stay readable; the\n    # markers stay on the true values.\n    axes_w_in, axes_h_in = _axes_size_in(ax)\n    gap = (label_pt * 1.35 / 72.0) / axes_h_in * (hi - lo)\n    # Half a line of inset on the clamp: the labels are vertically CENTRED on\n    # these positions, so spreading them right up to the limit hangs the top\n    # and bottom ones half outside the axes.\n    top, bottom = hi - gap / 2, lo + gap / 2\n    ink = {\"fontsize\": label_pt, \"color\": \"#1A1A1A\", \"va\": \"center\"}\n    for i, (yl, yr) in enumerate(\n        zip(_spread(before, gap, bottom, top), _spread(after, gap, bottom, top), strict=True)\n    ):\n        ax.text(-0.025, yl, left_text[i], ha=\"right\", **ink)\n        ax.text(1.025, yr, right_text[i], ha=\"left\", **ink)\n\n    pad = _outside_pad(\n        max(len(t) for t in left_text + right_text),\n        label_pt,\n        axes_w_in,\n        1.0,\n        \"item label\",\n    )\n    ax.set_xlim(-pad, 1.0 + pad)\n    ax.axvline(0.0, color=\"#DDDDDD\", linewidth=0.9, zorder=1)\n    ax.axvline(1.0, color=\"#DDDDDD\", linewidth=0.9, zorder=1)\n    ax.set_xticks(\n        [0.0, 1.0],\n        labels=[literal(left.get(\"label\") or \"Before\"), literal(right.get(\"label\") or \"After\")],\n    )\n    ax.tick_params(axis=\"x\", length=0)\n    # No gridlines: they run straight through the end-labels, and the values\n    # are printed next to every marker anyway.\n    ax.grid(visible=False)\n\n\ndef render_dumbbell(ax, spec: dict) -> None:\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers.py:732:_CORE_RENDERERS = {\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_cluster.py:704:CLUSTER_RENDERERS = {\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_compare.py:1151:COMPARE_RENDERERS = {\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_dist.py:1178:DIST_RENDERERS = {\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_eval.py:66:_GUIDE = {\"color\": \"#999999\", \"linewidth\": 1.0, \"zorder\": 1}\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_eval.py:875:EVAL_RENDERERS = {\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_extra.py:545:EXTRA_RENDERERS = {\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_more.py:760:MORE_RENDERERS = {\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_sets.py:1329:SETS_RENDERERS = {\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_stats.py:84:_GUIDE = {\"color\": \"#999999\", \"linewidth\": 1.0, \"zorder\": 1}\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_stats.py:97:_PLATE = {\"facecolor\": \"white\", \"edgecolor\": \"none\", \"pad\": 1.2, \"alpha\": 0.85}\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_stats.py:1366:STATS_RENDERERS = {\"cd_diagram\": render_cd_diagram, \"survival\": render_survival,", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [26] TOOL CALL — Bash · 2026-12-23 14:21:18 UTC

```
Check asymmetric error bar support in forest:
S=/ai-inventor/.claude/skills/aii-data-fig-gen/scripts; grep -n "def _error_bars" -A30 $S/chart_renderers.py | head -50; grep -n "def _numbers\|def _labels" -A12 $S/chart_renderers.py | head -40
```

### [27] TOOL RESULT — Bash · 2026-12-23 14:21:18 UTC

```
{"stdout": "", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [28] TOOL CALL — Bash · 2026-12-23 14:21:20 UTC

```
Locate error-bar helper implementation:
S=/ai-inventor/.claude/skills/aii-data-fig-gen/scripts; grep -rn "def _error_bars\|def _numbers\|def _labels" $S/ ; f=$(grep -rln "def _error_bars" $S/); n=$(grep -n "def _error_bars" $f | cut -d: -f1); sed -n "${n},$((n+30))p" $f
```

### [29] TOOL RESULT — Bash [ERROR] · 2026-12-23 14:21:20 UTC

```
Error: Exit code 1
sed: -e expression #1, char 1: unknown command: `,'
```

### [30] TOOL CALL — Bash · 2026-12-23 14:21:20 UTC

```
Find error bar helper definitions:
S=/ai-inventor/.claude/skills/aii-data-fig-gen/scripts; grep -n "_error_bars\b" $S/chart_renderers.py | head -3; grep -n "^from\|^import" $S/chart_renderers.py | head; grep -rn "def error_bars\|def _error_bars\|def numbers\|def labels" $S/*.py | head
```

### [31] TOOL RESULT — Bash · 2026-12-23 14:21:20 UTC

```
{"stdout": "40:    error_bars as _error_bars,\n150:                yerr=_error_bars(errs, f\"series[{i}].errors\", expect=n_groups) if errs else None,\n189:            xerr=_error_bars(errs, f\"series[{i}].errors\", expect=n) if errs else None,\n21:from __future__ import annotations\n23:import numpy as np\n24:from chart_common import (\n33:from chart_common import (\n36:from chart_common import (\n39:from chart_common import (\n42:from chart_common import (\n45:from chart_common import (\n48:from chart_common import (\n51:from chart_common import (\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_common.py:74:def labels_for(spec: dict, n: int) -> list[str]:\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_common.py:116:def numbers(values, what: str, *, expect: int | None = None) -> np.ndarray:\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_common.py:297:def error_bars(values, what: str, *, expect: int | None = None):", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [32] TOOL CALL — Bash · 2026-12-23 14:21:22 UTC

```
Read error_bars helper:
S=/ai-inventor/.claude/skills/aii-data-fig-gen/scripts; sed -n 297,330p $S/chart_common.py
```

### [33] TOOL RESULT — Bash · 2026-12-23 14:21:22 UTC

```
{"stdout": "def error_bars(values, what: str, *, expect: int | None = None):\n    \"\"\"``errors`` as a float array, refusing a negative magnitude.\n\n    An error bar is a DISTANCE either side of the value, so a negative one\n    means nothing. matplotlib says as much — \"'yerr' must not contain\n    negative values\" — but it says it about the whole array, with no series,\n    no index and no idea which of forty numbers is wrong, where every other\n    refusal here names the exact key. Zero is allowed: a measurement with no\n    spread is a real result.\n    \"\"\"\n    import numpy as np\n\n    array = numbers(values, what, expect=expect)\n    bad = np.flatnonzero(array < 0)\n    if bad.size:\n        first = int(bad[0])\n        raise SpecError(\n            f\"{what}[{first}] is {array[first]:g}. An error bar is a distance either \"\n            f\"side of the value, so it cannot be negative — {bad.size} of \"\n            f\"{array.size} here are. Use the magnitude of the interval.\"\n        )\n    return array\n\n\n#: Roughly how wide one character is, as a fraction of the font size. DejaVu\n#: Sans digits sit near 0.55 em; measured against the drawn extents rather\n#: than taken from the font tables.\n_DIGIT_EM = 0.55\n\n#: The axes ends up narrower than the figure — tick labels, the y-label and a\n#: colourbar all take width. Measured across widths 5, 7 and 12 in: the axes\n#: was 77-82% of the figure, so 0.8 is the conservative middle.\n_AXES_SHARE_OF_FIGURE = 0.8", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [34] TOOL CALL — Bash · 2026-12-23 14:21:26 UTC

```
Find renderers accepting asymmetric intervals:
S=/ai-inventor/.claude/skills/aii-data-fig-gen/scripts; grep -n "\"lo\"\|\"hi\"\|'lo'\|\"lower\"\|\"ci\"\|\"ci_lo\"\|\"low\"\|\"upper\"" $S/chart_renderers*.py | head -20; grep -n "def numbers" -A20 $S/chart_common.py | head -30
```

### [35] TOOL RESULT — Bash · 2026-12-23 14:21:26 UTC

```
{"stdout": "/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_more.py:500:    list of ``{\"level\": 80, \"lower\": [...], \"upper\": [...]}`` — plus the usual\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_more.py:519:            '\"lower\": [...], \"upper\": [...]} — without one this is a \\'line\\'.'\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_more.py:531:        lower = numbers(band.get(\"lower\"), f\"series[0].bands[{i}].lower\", expect=x.size)\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_more.py:532:        upper = numbers(band.get(\"upper\"), f\"series[0].bands[{i}].upper\", expect=x.size)\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_stats.py:978:    same length. ``\"ci\": true`` adds a 95% Greenwood band; ``\"at_risk\":\n/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_renderers_stats.py:983:    show_ci = flag(spec, \"ci\", False)\n116:def numbers(values, what: str, *, expect: int | None = None) -> np.ndarray:\n117-    \"\"\"Coerce ``values`` to a float array, rejecting anything unplottable.\n118-\n119-    NaN and Infinity are the dangerous ones: matplotlib draws NaN as *nothing\n120-    at all*, so a bar quietly vanishes and the gap reads as a measured zero.\n121-    A figure that misreports its own data is the exact failure this renderer\n122-    exists to prevent, so these stop the render instead.\n123-    \"\"\"\n124-    if values is None:\n125-        raise SpecError(f\"{what} is missing\")\n126-    if not isinstance(values, list | tuple):\n127-        raise SpecError(f\"{what} must be a list of numbers, got {type_name(values)}\")\n128-    if len(values) == 0:\n129-        # An empty list drew an EMPTY CHART at exit 0 — axes, title, legend\n130-        # and no data — which downstream cannot distinguish from a figure that\n131-        # rendered correctly, so it reaches the paper as a blank panel.\n132-        raise SpecError(\n133-            f\"{what} is an empty list, so there is nothing to draw. Drop the \"\n134-            \"series entirely rather than passing it with no values.\"\n135-        )\n136-    out = []", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [36] TOOL CALL — Bash · 2026-12-23 14:21:30 UTC

```
Read dumbbell renderer:
S=/ai-inventor/.claude/skills/aii-data-fig-gen/scripts; sed -n 365,420p $S/chart_renderers_compare.py; grep -n "def render_fan" -A12 $S/chart_renderers_more.py | head -20
```

### [37] TOOL RESULT — Bash · 2026-12-23 14:21:30 UTC

```
{"stdout": "def render_dumbbell(ax, spec: dict) -> None:\n    \"\"\"Two markers per row joined by a line — for when the GAP is the story.\n\n    One row per category, a dot for each of the two conditions, and a rule\n    between them whose length IS the difference. Optionally the delta is\n    printed at the end of each row.\n\n    Choose it over paired bars when the reader's question is \"how far apart\n    are they?\": bars encode the two values as lengths from a shared baseline\n    and leave the difference to be estimated, whereas here the difference is\n    drawn directly and the rows can be scanned for the longest one. Choose\n    ``slope`` instead when the ordering changed and you want that visible,\n    ``bar_sig`` when the point is whether the gap is significant, and\n    ``lollipop`` when there is only one value per category.\n\n    Spec: ``categories``, exactly two ``series`` (each ``label`` +\n    ``values``). Optional ``annotate`` prints the second-minus-first delta,\n    ``fmt`` (default ``\"+.1f\"``) formats it.\n    \"\"\"\n    first, second = _two_series(\n        spec,\n        \"dumbbell chart\",\n        'For one value per category use \"type\": \"lollipop\"; for three or more use '\n        '\"type\": \"parallel\".',\n    )\n    a = _numbers(first.get(\"values\"), \"series[0].values\")\n    b = _numbers(second.get(\"values\"), \"series[1].values\", expect=a.size)\n    cats = _labels(spec, a.size)\n    y = np.arange(a.size, dtype=float)\n\n    for yi, va, vb in zip(y, a, b, strict=True):\n        ax.plot([va, vb], [yi, yi], color=_RULE, linewidth=2.0, solid_capstyle=\"round\", zorder=2)\n    for i, (values, entry) in enumerate(((a, first), (b, second))):\n        ax.scatter(\n            values,\n            y,\n            s=58,\n            color=PALETTE[i % len(PALETTE)],\n            marker=series_marker(spec, entry, i),\n            edgecolors=\"white\",\n            linewidths=0.8,\n            zorder=3,\n            label=literal(entry.get(\"label\")) if entry.get(\"label\") else None,\n        )\n\n    lo = float(min(a.min(), b.min()))\n    hi = float(max(a.max(), b.max()))\n    span = max(hi - lo, abs(hi) * 0.02, 1e-9)\n    annotate = flag(spec, \"annotate\")\n    if annotate:\n        fmt = number_format(spec, \"fmt\", \"+.1f\")\n        outer = np.maximum(a, b)\n        for yi, edge, delta in zip(y, outer, b - a, strict=True):\n            ax.text(\n                edge + 0.02 * span,\n                yi,\n479:def render_fan(ax, spec: dict) -> None:\n480-    \"\"\"A median with nested quantile bands around it.\n481-\n482-    For an uncertainty that is not symmetric. ``line`` takes one ± band, which\n483-    is the right figure when the spread is a standard deviation of something\n484-    unbounded — and the wrong one for a bounded or skewed quantity, where it\n485-    implies values the measure cannot take: a ±2 std band on an accuracy of\n486-    97% reaches past 100, and a reader has no way to know the figure invented\n487-    that. Quantiles are read off the sample, so every edge of every band is a\n488-    value that was actually observed.\n489-\n490-    Choose ``line`` when one symmetric band says everything; choose this when\n491-    the SHAPE of the spread is part of the claim, or when the intervals are", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [38] TOOL CALL — Bash · 2026-12-23 14:21:40 UTC

```
Read line renderer:
S=/ai-inventor/.claude/skills/aii-data-fig-gen/scripts; sed -n 201,243p $S/chart_renderers.py
```

### [39] TOOL RESULT — Bash · 2026-12-23 14:21:40 UTC

```
{"stdout": "def render_line(ax, spec: dict) -> None:\n    \"\"\"Multi-series lines with optional shaded uncertainty bands.\n\n    ``band`` may be a scalar (constant ±) or a per-point list; either way it\n    is drawn at low alpha behind the line so overlapping bands stay readable.\n\n    ``logx`` / ``logy`` put either axis on a log scale, for a quantity that\n    spans decades. Non-positive values are refused rather than dropped: a log\n    axis deletes them silently, leaving a curve missing points nobody counted.\n    \"\"\"\n    series = _series(spec)\n    for i, s in enumerate(series):\n        y = _numbers(s.get(\"values\"), f\"series[{i}].values\")\n        raw_x = s.get(\"x\") or spec.get(\"x\")\n        x = _numbers(raw_x, f\"series[{i}].x\", expect=y.size) if raw_x else np.arange(y.size)\n        style = series_line_style(spec, s, i, y.size)\n        colour = style[\"color\"]\n        ax.plot(x, y, label=literal(s.get(\"label\")) if s.get(\"label\") else None, **style)\n        band = s.get(\"band\")\n        if band is not None:\n            b = (\n                _numbers(band, f\"series[{i}].band\", expect=y.size)\n                if isinstance(band, list)\n                else _numbers([band] * y.size, f\"series[{i}].band\")\n            )\n            ax.fill_between(x, y - b, y + b, color=colour, alpha=0.18, linewidth=0)\n    if flag(spec, \"logx\"):\n        for i, s in enumerate(series):\n            _require_positive(\n                _numbers(s.get(\"x\") or spec.get(\"x\") or [], f\"series[{i}].x\"), f\"series[{i}].x\", \"x\"\n            )\n        ax.set_xscale(\"log\")\n        fix_log_ticks(ax, \"x\")\n    if flag(spec, \"logy\"):\n        for i, s in enumerate(series):\n            _require_positive(\n                _numbers(s.get(\"values\"), f\"series[{i}].values\"), f\"series[{i}].values\", \"y\"\n            )\n        ax.set_yscale(\"log\")\n        fix_log_ticks(ax, \"y\")\n    _legend(ax, spec, series)", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [40] TOOL CALL — Bash · 2026-12-23 14:21:51 UTC

```
Build forest spec from artifact rare-band contrasts and render:
W=/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_3_gen_viz/gen_viz_2; cd $W && python3 - <<'EOF'
import json
src='/work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_2/gen_art/gen_art_experiment_6/mini_method_out.json'
cells=json.load(open(src))['metadata']['analysis_summary']['cells']
order=[('10MB_v8000_ridge','10 MB / 8k / Ridge'),('10MB_v8000_hgb','10 MB / 8k / HGB'),
('10MB_v16000_ridge','10 MB / 16k / Ridge'),('10MB_v16000_hgb','10 MB / 16k / HGB'),
('50MB_v8000_ridge','50 MB / 8k / Ridge'),('50MB_v8000_hgb','50 MB / 8k / HGB'),
('50MB_v16000_ridge','50 MB / 16k / Ridge'),('50MB_v16000_hgb','50 MB / 16k / HGB')]
labels=[];vals=[];errs=[];maxdev=0
for k,lab in order:
    r=cells[k]['contrasts']['rare']['D_gain_unigram_minus_bpe']
    p,lo,hi=r['point'],r['ci95_lo'],r['ci95_hi']
    h=(hi-lo)/2
    maxdev=max(maxdev,abs((p-h)-lo),abs((p+h)-hi))
    labels.append(lab); vals.append(round(p,6)); errs.append(round(h,6))
    print(lab, round(p,6), round(lo,6), round(hi,6), 'half',round(h,6))
print('max endpoint deviation from symmetrisation', maxdev)
spec={"type":"forest","title":"Eight-cell cross-fitted design results","null_line":0.0,
"xlabel":"Unigram minus BPE boundary gain (Spearman, rare word types)",
"xlim":[-0.005,0.025],"aspect":"16:9",
"categories":labels,
"series":[{"label":"Unigram minus BPE, rare word types","values":vals,"errors":errs}],
"color_map":{"Unigram minus BPE, rare word types":"#0173B2"}}
json.dump(spec,open('fig2_spec.json','w'),indent=2)
EOF
S=/ai-inventor/.claude/skills/aii-data-fig-gen; python3 $S/scripts/chart_gen.py --spec fig2_spec.json --out fig2_v0 2>&1 | tail -5; ls -la
```

### [41] TOOL RESULT — Bash · 2026-12-23 14:21:57 UTC

```
{"stdout": "10 MB / 8k / Ridge 0.003573 0.002343 0.004756 half 0.001206\n10 MB / 8k / HGB 0.003223 0.002558 0.00389 half 0.000666\n10 MB / 16k / Ridge 0.002151 0.000704 0.003617 half 0.001457\n10 MB / 16k / HGB 0.003778 0.002947 0.004596 half 0.000825\n50 MB / 8k / Ridge 0.005179 0.003911 0.006344 half 0.001216\n50 MB / 8k / HGB 0.003382 0.002696 0.004052 half 0.000678\n50 MB / 16k / Ridge 0.003204 0.001816 0.004639 half 0.001412\n50 MB / 16k / HGB 0.005466 0.004651 0.006248 half 0.000798\nmax endpoint deviation from symmetrisation 5.120420067239624e-05\n{\"ok\": true, \"written\": [\"fig2_v0.pdf\", \"fig2_v0.png\"]}\ntotal 436\ndrwxr-xr-x 3 s28002 s28002   4096 Dec 23 14:21 .\ndrwxr-xr-x 5 s28002 s28002   4096 Dec 23 14:19 ..\ndrwxrwx--- 2 s28002 s28002   4096 Dec 23 14:19 .aii\n-rw-r----- 1 root   s28002 327123 Dec 23 14:21 .repl_agent.ptylog\n-rw------- 1 s28002 s28002    952 Dec 23 14:21 fig2_spec.json\n-rw------- 1 s28002 s28002  13731 Dec 23 14:21 fig2_v0.pdf\n-rw------- 1 s28002 s28002  79790 Dec 23 14:21 fig2_v0.png", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [42] TOOL CALL — Read · 2026-12-23 14:21:59 UTC

```
/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_3_gen_viz/gen_viz_2/fig2_v0.png
```

### [43] TOOL RESULT — Read · 2026-12-23 14:22:21 UTC

```
[event truncated: exceeded SSE frame limit]
```

### [44] TOOL CALL — Agent · 2026-12-23 14:22:13 UTC

```
{'subagent_type': 'writer', 'description': 'Caption and README text for forest figure', 'prompt': 'Write two pieces of reader-facing text for a data figure in a research paper on whether BPE vs unigram subword tokenizers change how well a character n-gram model predicts English word frequency. Return the two texts in your reply; do NOT write any files.\n\nFIGURE (as actually rendered, read back from the PNG):\n- Forest plot, 8 rows, top to bottom: "10 MB / 8k / Ridge", "10 MB / 8k / HGB", "10 MB / 16k / Ridge", "10 MB / 16k / HGB", "50 MB / 8k / Ridge", "50 MB / 8k / HGB", "50 MB / 16k / Ridge", "50 MB / 16k / HGB". (Rows = training text size / tokenizer vocabulary size / learner; HGB = histogram gradient boosting.)\n- Each row: one blue dot (point estimate) with a horizontal bar for its 95% paired bootstrap interval (2,000 resamples).\n- X-axis: "Unigram minus BPE boundary gain (Spearman, rare word types)", from -0.005 to 0.025. A grey dashed vertical line marks zero.\n- The pre-registered +0.02 threshold is NOT drawn in the figure. It lies to the right of every interval.\n- Values (rare word types, unigram minus BPE, Spearman): point estimates range 0.0022 to 0.0055 (largest: 50 MB / 16k / HGB, 0.0055). Interval lower ends range 0.0007 to 0.0047; all intervals lie above zero.\n- Sample: rare word types, 217,224 in total across the two cross-fitting folds.\n\nDRAFT CAPTION (written before the figure existed; the image wins where they disagree; it wrongly says there is a dashed orange threshold line, which is not drawn):\n"Unigram-minus-BPE boundary gain difference on rare word types for all eight cells of the cross-fitted design. All cells are positive and exclude zero, but all fall below the pre-registered +0.02 threshold (dashed orange line). Error bars show 95% paired bootstrap confidence intervals (2,000 resamples)."\n\nCAPTION RULES:\n- AT MOST 60 WORDS, one sentence on what the figure shows and argues, then only what a reader cannot see for themselves (what the error bars are, sample size). Do not re-list axes or row labels.\n- Name only things that are in the image. Do not mention an orange line or threshold line as drawn. You may state the +0.02 threshold in words as a value to compare with.\n- Do not claim the effect is established; the study\'s own status is "lead, not yet a finding". Say what the estimates are, not that boundaries matter.\n- State no number the figure does not carry (the range 0.002 to 0.006 is fine).\n- LaTeX-ready plain text, same form as the draft.\n\nALSO WRITE README.md TEXT (plain Markdown, reader-facing, for a GitHub repository holding this figure), at most about 250 words, with these sections:\n1. What this is: one figure (fig2) from the study, source numbers and what the rows mean.\n2. Layout: fig2_spec.json (the figure\'s source spec, all numbers in it), fig2_v0.pdf (the deliverable vector figure), fig2_v0.png (raster preview).\n3. How to run: `python chart_gen.py --spec fig2_spec.json --out fig2_v0` with the house-style chart_gen.py from the aii-data-fig-gen skill (state it needs that script; do not invent a path).\n4. Source of numbers: the rare-band contrast D_gain_unigram_minus_bpe per cell in the mini output of experiment 6 of the run (field metadata.analysis_summary.cells, contrasts.rare). Do not write any absolute paths.\n5. Known deviations: the +0.02 threshold line is not drawn (the plotting type cannot draw reference lines), the zero line is grey dashed rather than solid black, and the intervals are drawn symmetric about each point, with endpoints within 0.00006 of the exact bootstrap bounds.\n6. Restoring removed files: none; no files were marked for deletion.\nKeep the README free of personal data and absolute server paths.\n\nReturn exactly two labelled sections: "CAPTION:" then the caption text, and "README:" then the README Markdown.'}
```

### [45] SYSTEM-USER prompt · 2026-12-23 14:22:17 UTC

```
Write two pieces of reader-facing text for a data figure in a research paper on whether BPE vs unigram subword tokenizers change how well a character n-gram model predicts English word frequency. Return the two texts in your reply; do NOT write any files.

FIGURE (as actually rendered, read back from the PNG):
- Forest plot, 8 rows, top to bottom: "10 MB / 8k / Ridge", "10 MB / 8k / HGB", "10 MB / 16k / Ridge", "10 MB / 16k / HGB", "50 MB / 8k / Ridge", "50 MB / 8k / HGB", "50 MB / 16k / Ridge", "50 MB / 16k / HGB". (Rows = training text size / tokenizer vocabulary size / learner; HGB = histogram gradient boosting.)
- Each row: one blue dot (point estimate) with a horizontal bar for its 95% paired bootstrap interval (2,000 resamples).
- X-axis: "Unigram minus BPE boundary gain (Spearman, rare word types)", from -0.005 to 0.025. A grey dashed vertical line marks zero.
- The pre-registered +0.02 threshold is NOT drawn in the figure. It lies to the right of every interval.
- Values (rare word types, unigram minus BPE, Spearman): point estimates range 0.0022 to 0.0055 (largest: 50 MB / 16k / HGB, 0.0055). Interval lower ends range 0.0007 to 0.0047; all intervals lie above zero.
- Sample: rare word types, 217,224 in total across the two cross-fitting folds.

DRAFT CAPTION (written before the figure existed; the image wins where they disagree; it wrongly says there is a dashed orange threshold line, which is not drawn):
"Unigram-minus-BPE boundary gain difference on rare word types for all eight cells of the cross-fitted design. All cells are positive and exclude zero, but all fall below the pre-registered +0.02 threshold (dashed orange line). Error bars show 95% paired bootstrap confidence intervals (2,000 resamples)."

CAPTION RULES:
- AT MOST 60 WORDS, one sentence on what the figure shows and argues, then only what a reader cannot see for themselves (what the error bars are, sample size). Do not re-list axes or row labels.
- Name only things that are in the image. Do not mention an orange line or threshold line as drawn. You may state the +0.02 threshold in words as a value to compare with.
- Do not claim the effect is established; the study's own status is "lead, not yet a finding". Say what the estimates are, not that boundaries matter.
- State no number the figure does not carry (the range 0.002 to 0.006 is fine).
- LaTeX-ready plain text, same form as the draft.

ALSO WRITE README.md TEXT (plain Markdown, reader-facing, for a GitHub repository holding this figure), at most about 250 words, with these sections:
1. What this is: one figure (fig2) from the study, source numbers and what the rows mean.
2. Layout: fig2_spec.json (the figure's source spec, all numbers in it), fig2_v0.pdf (the deliverable vector figure), fig2_v0.png (raster preview).
3. How to run: `python chart_gen.py --spec fig2_spec.json --out fig2_v0` with the house-style chart_gen.py from the aii-data-fig-gen skill (state it needs that script; do not invent a path).
4. Source of numbers: the rare-band contrast D_gain_unigram_minus_bpe per cell in the mini output of experiment 6 of the run (field metadata.analysis_summary.cells, contrasts.rare). Do not write any absolute paths.
5. Known deviations: the +0.02 threshold line is not drawn (the plotting type cannot draw reference lines), the zero line is grey dashed rather than solid black, and the intervals are drawn symmetric about each point, with endpoints within 0.00006 of the exact bootstrap bounds.
6. Restoring removed files: none; no files were marked for deletion.
Keep the README free of personal data and absolute server paths.

Return exactly two labelled sections: "CAPTION:" then the caption text, and "README:" then the README Markdown.
```

### [46] TOOL CALL — Read · 2026-12-23 14:22:17 UTC

```
/ai-inventor/.claude/skills/aii-paper-writing/references/writing-rules.md
```

### [47] TOOL RESULT — Read · 2026-12-23 14:22:17 UTC

```
{"type": "text", "file": {"filePath": "/ai-inventor/.claude/skills/aii-paper-writing/references/writing-rules.md", "content": "# Writing rules for every text this skill writes\n\nRead this file first, before writing or revising anything. These rules win over every other\ninstruction in this skill and in any brief: where one of them differs from the page budget, a\nword count, an example or a habit of the field, the rule here is followed. A rule marked\n\"abstract only\" applies to an abstract alone, and \"body text\" to introductions and sections.\nA \"Not this / This\" line under a rule is that rule's example. Most are the owner's own\ncorrections to a draft; the rest were written to illustrate the rule.\n\nWhere a rule in the first part differs from one in the second, the first part wins.\n\n## Part 1: how to write\n\n- Abstract only: an abstract states only the key result numbers. No confidence intervals,\n  p-values, kappas, artifact ids or secondary statistics; they belong in the body. Where the\n  spread matters, say it in a few words of text, not in interval brackets.\n- Use the field's own vocabulary. Check how papers of the same field write, build a word list\n  from them and keep to it; a word not on the list is looked up in those papers first (\"what do\n  similar papers use\"). Never use these words, whatever the field: delve, foster, testament,\n  tapestry, profound, paramount, pivotal, synergy, seamless, holistic, overarching, moreover,\n  inherently. Claude's other habitual words (intricate, showcase and the like) are out unless\n  papers of the field use them.\n- Plain and concise; no jargon. Avoid phrases such as \"marginalise out\". Write \"about\", not the\n  approximately-equal sign. Name the specific noun the first time, not a vague one. Avoid pompous\n  words, fluff and exaggeration. Present scientific and technical claims factually and logically.\n  - Not this: \"design choices\" with no explanation / This: say which design choices\n- No invented shorthand. Use the field's or the course's own words, not labels coined to save\n  space (\"stop test\", \"round\", \"end state\").\n- An abbreviation's letters follow its words, in that order, and the words are spelled out where\n  the abbreviation is introduced.\n  - Not this: \"models\" / This: \"Large Language Models (LLMs)\" at first use\n- No em dashes. Avoid LLM-specific characters such as \"—\". No \"X settles it\". No sentence that\n  sets a point up and gives it after a colon. Write two plain sentences, or join them with \"as\"\n  or \"so\".\n  - Not this: \"The probe has one weakness: it ignores word order.\" / This: \"The probe ignores word order, so it cannot separate these two inputs.\"\n- Avoid LLM-style prose: no colon reveals, no \"we call this ...\" to stage a reveal or relabel a\n  named thing, no runs of short punchy sentences, no tidy triads; no semicolons; split a long\n  sentence into two, with a connector, but do not break it into fragments; old information\n  before new, so each sentence links to the end of the one before.\n- One term per concept, defined in the sentence that first needs it, a term the paper coins\n  marked as such, no new term the paper does not need, and one language for one thing\n  everywhere.\n- Numbers are few, rounded and motivated; every claim keeps the scope of its source and carries\n  its qualifier (the condition a result holds under, stated beside the claim); no vague praise,\n  no comparative without its reference point, no \"this\" without a noun.\n- Writing goes one sentence at a time, each considered before the next, with the sentence's job,\n  the numbers it may state and what the reader already knows in front of the writer. Little\n  thinking per sentence means the brief gave too little to think about.\n- After a problem, say why it matters. A problem sentence is followed by the \"so what\".\n- To shorten, delete what the brief does not need; do not compress what stays. Delete a sentence\n  with no consequence, and maths the reader does not need.\n- Headings are short; a research-question heading is the question itself; the lowest level is\n  the paragraph's point.\n- Abstract only: open with the subject of the story and what it does, in the wide opening that\n  the rule below on the opening sentence describes; never with technical background or a\n  definition of the method.\n- Abstract only: order it as mechanism, stakes, open problem, approach, payoff, and say in one\n  sentence how the project will solve the problem. Keep capability claims and examples (a\n  theorem-proving example, how LLMs became more capable) out of the abstract; they go in the\n  introduction.\n- State a gap with \"However, none of these works ...\" only when the works were named in the\n  sentences just before it; \"these works\" must point at cited or named studies. Without them,\n  tie the gap to the prior-work sentence with \"therefore\" (\"It therefore remains unclear how\n  ...\"). Use \"However\" once, in the last sentence only. Ask \"how\" questions, never \"which\" or\n  \"whether\", also for the sub-questions.\n  - Not this: \"which\" for a research question / This: \"how\", for all of them\n- The opening sentence starts wide. It sets the context: the broad area and the problem a reader\n  from another field already recognises. It carries no technique, method name or mechanism. It\n  is short and plain: one idea, no \"by ...ing\" chain, no term that needs explaining. The\n  specific technique arrives in the second or third sentence, in plain words when it first\n  appears; a mechanism such as \"orthogonalising weights against a refusal direction\" does not\n  belong in an opening at all.\n- Write in a natural, human-driven academic and professional tone. It must be highly readable and\n  scannable for exhausted expert reviewers.\n- Strictly use sentence case for all titles, headings, and subheadings (e.g., \"Methodology for\n  agentic behavior modeling\" NOT \"Methodology For Agentic Behavior Modeling\"). Capitalize only the\n  first word and proper nouns.\n- Use 'we' sparingly. It is fine where the authors act ('We propose', 'We aim to test', 'We\n  release') and where the paper defines a term it coins ('We call this X'), never as filler\n  ('we can see', 'we note that').\n\n## Part 2: what an abstract and a section hold\n\n- [P1, abstract only] Length band: 90 to 180 words, 4 to 9 sentences, one paragraph. The band\n  covers a paper abstract too.\n- [P3, abstract only] State the state of the evidence with its limit built in, and the gap as\n  what stays open: \"leaving open how ...\", \"remains unclear how ...\". Never \"little attention\n  has been paid\".\n- [P7, abstract only] A results abstract has two to five numbers: the headline effect and the\n  one that limits it. This puts a count on the stated rule that an abstract gives only key\n  numbers.\n- [P8, all writing] Each number carries its comparator and unit; never a bare change. Every claim\n  of being \"better\", \"faster\" or \"next-generation\" is immediately followed by a targeted,\n  measurable baseline or a specific methodological approach.\n  - Not this: \"accuracy improves by 12%\" / This: \"accuracy rises from 61% to 73% on the same test set\"\n- [P9, abstract only] A term the paper coined stays out of the abstract unless the same sentence\n  defines it; describe the measure instead.\n- [P10, abstract only] At most one parenthesis, and only to define a term.\n- [P11, all writing] Hedge by scope in the noun phrase, not by modals: no may, might, could,\n  potentially, seems. At most one hedge verb (\"aim to\").\n  - Not this: \"the method may improve robustness\" / This: \"the method improves robustness in two of the four settings\"\n- [P12, all writing] Say a null in one clause with its consequence.\n- [P13, all writing] Tense follows status: present for what is known and what the project does,\n  past for pilots and results, future for deliverables.\n- [P14, all writing] Sentences: mean 18 to 24 words, none over 30. A longer sentence is split into\n  two linked sentences, not fragments, and not a run of short ones.\n- [P15, all writing] Plain verbs: run, keep, show, carry out, fill, release, study; not\n  leverage, facilitate, underscore, showcase.\n  - Not this: \"leverage the results\", \"showcase the gains\" / This: \"use the results\", \"show the gains\"\n- [P16, all writing] Lists of three are parallel in form (all -ing phrases, or all noun\n  phrases), and a colon only introduces a list.\n- [P17, abstract only] Connectors name the move and are rare: therefore for entailment, so for\n  consequence, but for contrast. No Moreover, Furthermore, Notably.\n  - Not this: \"Moreover, the effect holds across seeds.\" / This: \"The effect holds across seeds.\"\n- [P18, abstract only] Name benchmarks, tools and models by name and do not explain them in the\n  abstract.\n- [P20, body text] The introduction opens with the field in numbers: two to four cited findings,\n  each with its comparator, ending on what is left unsettled.\n- [P23, all writing] Rewrite what cannot be read in one pass. Odd collocations (\"carries over\n  across\", \"happen to AI scientists\", \"add less on\") are replaced by the plain verb a reader\n  expects.\n- [P24, all writing] Replace vague strength words (\"crucial\", \"stronger\", \"interpretable\",\n  \"improves lives\") with what changes for the reader.\n- [P26, all writing] A proposal's text is plain; a report may use the field's technical terms.\n", "numLines": 125, "startLine": 1, "totalLines": 125}}
```

### [48] ASSISTANT · 2026-12-23 14:22:27 UTC

```
Now let me check the actual figure to confirm what is rendered.
```

### [49] TOOL CALL — Glob · 2026-12-23 14:22:27 UTC

```
Pattern: "**/*.png"
```

### [50] TOOL RESULT — Glob · 2026-12-23 14:22:27 UTC

```
{"filenames": ["fig2_v0.png"], "durationMs": 9, "numFiles": 1, "truncated": false, "totalMatches": 1, "countIsComplete": true}
```

### [51] TOOL CALL — Read · 2026-12-23 14:22:31 UTC

```
/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_3_gen_viz/gen_viz_2/fig2_v0.png
```

### [52] TOOL RESULT — Read · 2026-12-23 14:22:45 UTC

```
[event truncated: exceeded SSE frame limit]
```

### [53] ASSISTANT · 2026-12-23 14:23:09 UTC

````
CAPTION:

Unigram-minus-BPE boundary gain on rare word types across all eight design cells. Every interval excludes zero, but every point estimate (range 0.002 to 0.006) falls well below the pre-registered +0.02 threshold. Error bars are 95\% paired bootstrap confidence intervals from 2{,}000 resamples over 217{,}224 rare types.

README:

```markdown
# fig2: Unigram-minus-BPE boundary gain (rare word types)

## What this is

A forest plot from a study on whether BPE versus unigram subword tokenizers change how well a character n-gram model predicts English word frequency. The figure shows the Spearman-correlation difference (unigram minus BPE boundary gain) on rare word types for eight cells of a cross-fitted design. Each row is one combination of training-text size (10 MB or 50 MB), tokenizer vocabulary size (8k or 16k), and learner (Ridge or histogram gradient boosting). All eight intervals exclude zero, but all point estimates stay well below the pre-registered +0.02 threshold.

## Layout

| File | Contents |
|------|----------|
| `fig2_spec.json` | Source spec with all plotted numbers |
| `fig2_v0.pdf` | Deliverable vector figure |
| `fig2_v0.png` | Raster preview |

## How to run

```
python chart_gen.py --spec fig2_spec.json --out fig2_v0
```

This command requires the house-style `chart_gen.py` from the `aii-data-fig-gen` skill.

## Source of numbers

The plotted values come from the rare-band contrast `D_gain_unigram_minus_bpe` per cell in the mini output of experiment 6, specifically the field `metadata.analysis_summary.cells`, sub-field `contrasts.rare`.

## Known deviations

- The pre-registered +0.02 threshold line is not drawn because the plotting type cannot draw reference lines.
- The zero line is grey dashed rather than solid black.
- Interval endpoints are drawn symmetric about each point estimate, with endpoints within 0.00006 of the exact bootstrap bounds.

## Restoring removed files

None. No files were marked for deletion.
```
````

### [54] TOOL RESULT — Agent · 2026-12-23 14:23:09 UTC

````
{"status": "completed", "prompt": "Write two pieces of reader-facing text for a data figure in a research paper on whether BPE vs unigram subword tokenizers change how well a character n-gram model predicts English word frequency. Return the two texts in your reply; do NOT write any files.\n\nFIGURE (as actually rendered, read back from the PNG):\n- Forest plot, 8 rows, top to bottom: \"10 MB / 8k / Ridge\", \"10 MB / 8k / HGB\", \"10 MB / 16k / Ridge\", \"10 MB / 16k / HGB\", \"50 MB / 8k / Ridge\", \"50 MB / 8k / HGB\", \"50 MB / 16k / Ridge\", \"50 MB / 16k / HGB\". (Rows = training text size / tokenizer vocabulary size / learner; HGB = histogram gradient boosting.)\n- Each row: one blue dot (point estimate) with a horizontal bar for its 95% paired bootstrap interval (2,000 resamples).\n- X-axis: \"Unigram minus BPE boundary gain (Spearman, rare word types)\", from -0.005 to 0.025. A grey dashed vertical line marks zero.\n- The pre-registered +0.02 threshold is NOT drawn in the figure. It lies to the right of every interval.\n- Values (rare word types, unigram minus BPE, Spearman): point estimates range 0.0022 to 0.0055 (largest: 50 MB / 16k / HGB, 0.0055). Interval lower ends range 0.0007 to 0.0047; all intervals lie above zero.\n- Sample: rare word types, 217,224 in total across the two cross-fitting folds.\n\nDRAFT CAPTION (written before the figure existed; the image wins where they disagree; it wrongly says there is a dashed orange threshold line, which is not drawn):\n\"Unigram-minus-BPE boundary gain difference on rare word types for all eight cells of the cross-fitted design. All cells are positive and exclude zero, but all fall below the pre-registered +0.02 threshold (dashed orange line). Error bars show 95% paired bootstrap confidence intervals (2,000 resamples).\"\n\nCAPTION RULES:\n- AT MOST 60 WORDS, one sentence on what the figure shows and argues, then only what a reader cannot see for themselves (what the error bars are, sample size). Do not re-list axes or row labels.\n- Name only things that are in the image. Do not mention an orange line or threshold line as drawn. You may state the +0.02 threshold in words as a value to compare with.\n- Do not claim the effect is established; the study's own status is \"lead, not yet a finding\". Say what the estimates are, not that boundaries matter.\n- State no number the figure does not carry (the range 0.002 to 0.006 is fine).\n- LaTeX-ready plain text, same form as the draft.\n\nALSO WRITE README.md TEXT (plain Markdown, reader-facing, for a GitHub repository holding this figure), at most about 250 words, with these sections:\n1. What this is: one figure (fig2) from the study, source numbers and what the rows mean.\n2. Layout: fig2_spec.json (the figure's source spec, all numbers in it), fig2_v0.pdf (the deliverable vector figure), fig2_v0.png (raster preview).\n3. How to run: `python chart_gen.py --spec fig2_spec.json --out fig2_v0` with the house-style chart_gen.py from the aii-data-fig-gen skill (state it needs that script; do not invent a path).\n4. Source of numbers: the rare-band contrast D_gain_unigram_minus_bpe per cell in the mini output of experiment 6 of the run (field metadata.analysis_summary.cells, contrasts.rare). Do not write any absolute paths.\n5. Known deviations: the +0.02 threshold line is not drawn (the plotting type cannot draw reference lines), the zero line is grey dashed rather than solid black, and the intervals are drawn symmetric about each point, with endpoints within 0.00006 of the exact bootstrap bounds.\n6. Restoring removed files: none; no files were marked for deletion.\nKeep the README free of personal data and absolute server paths.\n\nReturn exactly two labelled sections: \"CAPTION:\" then the caption text, and \"README:\" then the README Markdown.", "agentId": "a241fe74815f8591d", "agentType": "writer", "toolsUsed": ["Glob", "Read"], "harnessNoteCount": 0, "harnessTailCount": 0, "adviceNotes": [], "harnessSectionHash": "9f8db16898aa749e", "content": [{"type": "text", "text": "CAPTION:\n\nUnigram-minus-BPE boundary gain on rare word types across all eight design cells. Every interval excludes zero, but every point estimate (range 0.002 to 0.006) falls well below the pre-registered +0.02 threshold. Error bars are 95\\% paired bootstrap confidence intervals from 2{,}000 resamples over 217{,}224 rare types.\n\nREADME:\n\n```markdown\n# fig2: Unigram-minus-BPE boundary gain (rare word types)\n\n## What this is\n\nA forest plot from a study on whether BPE versus unigram subword tokenizers change how well a character n-gram model predicts English word frequency. The figure shows the Spearman-correlation difference (unigram minus BPE boundary gain) on rare word types for eight cells of a cross-fitted design. Each row is one combination of training-text size (10 MB or 50 MB), tokenizer vocabulary size (8k or 16k), and learner (Ridge or histogram gradient boosting). All eight intervals exclude zero, but all point estimates stay well below the pre-registered +0.02 threshold.\n\n## Layout\n\n| File | Contents |\n|------|----------|\n| `fig2_spec.json` | Source spec with all plotted numbers |\n| `fig2_v0.pdf` | Deliverable vector figure |\n| `fig2_v0.png` | Raster preview |\n\n## How to run\n\n```\npython chart_gen.py --spec fig2_spec.json --out fig2_v0\n```\n\nThis command requires the house-style `chart_gen.py` from the `aii-data-fig-gen` skill.\n\n## Source of numbers\n\nThe plotted values come from the rare-band contrast `D_gain_unigram_minus_bpe` per cell in the mini output of experiment 6, specifically the field `metadata.analysis_summary.cells`, sub-field `contrasts.rare`.\n\n## Known deviations\n\n- The pre-registered +0.02 threshold line is not drawn because the plotting type cannot draw reference lines.\n- The zero line is grey dashed rather than solid black.\n- Interval endpoints are drawn symmetric about each point estimate, with endpoints within 0.00006 of the exact bootstrap bounds.\n\n## Restoring removed files\n\nNone. No files were marked for deletion.\n```"}], "resolvedModel": "claude-opus-4-6[1m]", "totalDurationMs": 55235, "totalTokens": 11153, "totalToolUseCount": 3, "usage": {"output_tokens_details": {"thinking_tokens": 980}, "input_tokens": 1, "cache_creation_input_tokens": 1393, "cache_read_input_tokens": 8222, "output_tokens": 1537, "server_tool_use": {"web_search_requests": 0, "web_fetch_requests": 0}, "service_tier": "standard", "cache_creation": {"ephemeral_1h_input_tokens": 0, "ephemeral_5m_input_tokens": 1393}, "inference_geo": "global", "iterations": [{"input_tokens": 1, "output_tokens": 1537, "cache_read_input_tokens": 8222, "cache_creation_input_tokens": 1393, "cache_creation": {"ephemeral_5m_input_tokens": 1393, "ephemeral_1h_input_tokens": 0}, "type": "message"}], "speed": "standard", "fallback_credit": null}, "toolStats": {"readCount": 2, "searchCount": 1, "bashCount": 0, "editFileCount": 0, "linesAdded": 0, "linesRemoved": 0, "otherToolCount": 0}, "toolsUsedLine": "<tools-used-before-summary>Glob</tools-used-before-summary>", "canContinueAgent": false}
````

### [55] TOOL CALL — Bash · 2026-12-23 14:23:13 UTC

````
Write README and empty manifest:
W=/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_3_gen_viz/gen_viz_2; cd $W && cat > README.md <<'EOF'
# fig2: Unigram-minus-BPE boundary gain (rare word types)

## What this is

A forest plot from a study on whether BPE versus unigram subword tokenizers change how well a character n-gram model predicts English word frequency. The figure shows the Spearman-correlation difference (unigram minus BPE boundary gain) on rare word types for eight cells of a cross-fitted design. Each row is one combination of training-text size (10 MB or 50 MB), tokenizer vocabulary size (8k or 16k), and learner (Ridge or histogram gradient boosting). All eight intervals exclude zero, but all point estimates stay well below the pre-registered +0.02 threshold.

## Layout

| File | Contents |
|------|----------|
| `fig2_spec.json` | Source spec with all plotted numbers |
| `fig2_v0.pdf` | Deliverable vector figure |
| `fig2_v0.png` | Raster preview |

## How to run

```
python chart_gen.py --spec fig2_spec.json --out fig2_v0
```

This command requires the house-style `chart_gen.py` from the `aii-data-fig-gen` skill.

## Source of numbers

The plotted values come from the rare-band contrast `D_gain_unigram_minus_bpe` per cell in the mini output of experiment 6, specifically the field `metadata.analysis_summary.cells`, sub-field `contrasts.rare`.

## Known deviations

- The pre-registered +0.02 threshold line is not drawn because the plotting type cannot draw reference lines.
- The zero line is grey dashed rather than solid black.
- Interval endpoints are drawn symmetric about each point estimate, with endpoints within 0.00006 of the exact bootstrap bounds.

## Restoring removed files

None. No files were marked for deletion.
EOF
cat > .aii/manifest.yaml <<'EOF'
entries: []
EOF
python3 -c "import json;print(len(open('README.md').read()))"; ls -la .aii
````

### [56] TOOL RESULT — Bash · 2026-12-23 14:23:15 UTC

```
{"stdout": "1625\ntotal 12\ndrwxrwx--- 2 s28002 s28002 4096 Dec 23 14:23 .\ndrwxr-xr-x 3 s28002 s28002 4096 Dec 23 14:23 ..\n-rw------- 1 s28002 s28002   12 Dec 23 14:23 manifest.yaml", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [57] TOOL CALL — Bash · 2026-12-23 14:23:19 UTC

```
Write final structured output JSON and validate:
W=/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_3_gen_viz/gen_viz_2; cd $W && python3 - <<'EOF'
import json
summary = (
"Forest plot of the rare-word unigram-minus-BPE boundary gain for the eight cells of the cross-fitted design "
"(10 MB and 50 MB training text x 8k and 16k vocabulary x Ridge and histogram gradient boosting). Each row shows "
"the point estimate and its 95% paired bootstrap interval (2,000 resamples), read from the rare-band contrast "
"D_gain_unigram_minus_bpe in the mini output of experiment 6. All eight intervals lie above zero; point estimates "
"range from 0.0022 to 0.0055, the largest in the 50 MB / 16k / HGB cell. The pre-registered +0.02 threshold is "
"NOT drawn: the plotting type has no reference lines, so it is stated only in the caption and the summary. "
"The zero line is grey dashed rather than solid black. Interval endpoints are drawn symmetric about each point, "
"with endpoints within 0.00006 of the exact bootstrap bounds. The x-axis is set to -0.005 to 0.025 so the gap "
"to the threshold is visible. No horizontal per-row gridlines: the renderer draws vertical gridlines only. "
"Rendered as fig2_v0.pdf (vector, deliverable) and fig2_v0.png (preview) from fig2_spec.json at the 6.5 in text width. "
"Status note: the run's own audit records this as a lead, not a finding, so the figure reports estimates, not a confirmed effect."
)
caption = ("Unigram-minus-BPE boundary gain on rare word types across all eight design cells. Every interval excludes zero, "
"but every point estimate (range 0.002 to 0.006) falls well below the pre-registered +0.02 threshold. Error bars are "
"95\\% paired bootstrap confidence intervals from 2{,}000 resamples over 217{,}224 rare types.")
out = {
 "title": "Small positive gap in all eight design cells",
 "summary": summary,
 "caption": caption,
 "out_expected_files": {"image_path": "fig2_v0.pdf"}
}
print(len(summary), len(caption.split()))
json.dump(out, open('/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_3_gen_viz/gen_viz_2/.terminal_claude_agent_struct_out.json','w'), indent=2)
EOF
python3 -m json.tool .terminal_claude_agent_struct_out.json >/dev/null && echo valid; ls -la
```

### [58] TOOL RESULT — Bash · 2026-12-23 14:23:19 UTC

```
{"stdout": "1230 46\nvalid\ntotal 544\ndrwxr-xr-x 3 s28002 s28002   4096 Dec 23 14:23 .\ndrwxr-xr-x 5 s28002 s28002   4096 Dec 23 14:19 ..\ndrwxrwx--- 2 s28002 s28002   4096 Dec 23 14:23 .aii\n-rw-r----- 1 root   s28002 426477 Dec 23 14:23 .repl_agent.ptylog\n-rw------- 1 s28002 s28002   1709 Dec 23 14:23 .terminal_claude_agent_struct_out.json\n-rw------- 1 s28002 s28002   1625 Dec 23 14:23 README.md\n-rw------- 1 s28002 s28002    952 Dec 23 14:21 fig2_spec.json\n-rw------- 1 s28002 s28002  13731 Dec 23 14:21 fig2_v0.pdf\n-rw------- 1 s28002 s28002  79790 Dec 23 14:21 fig2_v0.png", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [59] TOOL CALL — Agent · 2026-12-23 14:23:25 UTC

```
{'subagent_type': 'writer', 'description': 'Write figure summary field', 'prompt': 'Write the "summary" field for a figure record. Return only the summary text (plain prose, 600 to 900 characters, no headings), in your reply. Do NOT write files.\n\nFacts to use:\n- The figure is a forest plot (fig2) of the rare-word unigram-minus-BPE boundary gain (Spearman) for eight cells of a cross-fitted design: training text 10 MB or 50 MB, vocabulary 8k or 16k, learner Ridge or histogram gradient boosting (HGB).\n- Each row: a point estimate with its 95% paired bootstrap interval (2,000 resamples). Values come from the rare-band contrast in the mini output of experiment 6.\n- All eight intervals lie above zero. Point estimates range from 0.0022 to 0.0055; the largest is 50 MB / 16k / HGB.\n- The pre-registered +0.02 threshold is NOT drawn (the plotting type has no reference lines). It is stated only in words here.\n- The zero line is grey dashed, not solid black.\n- Interval endpoints are drawn symmetric about each point, within 0.00006 of the exact bootstrap bounds.\n- The x-axis runs from -0.005 to 0.025. There are no per-row horizontal gridlines.\n- Files: fig2_v0.pdf (vector, deliverable), fig2_v0.png (preview), fig2_spec.json (source).\n- Status: the run\'s own audit records this as a lead, not a finding, so the summary must report estimates, not a confirmed effect.\n\nWrite for a reader of the paper\'s figure record. Say what is plotted, what the main reading is, and the deviations from the planned design. Do not use the word "significant" for these intervals.'}
```

### [60] SYSTEM-USER prompt · 2026-12-23 14:23:27 UTC

```
Write the "summary" field for a figure record. Return only the summary text (plain prose, 600 to 900 characters, no headings), in your reply. Do NOT write files.

Facts to use:
- The figure is a forest plot (fig2) of the rare-word unigram-minus-BPE boundary gain (Spearman) for eight cells of a cross-fitted design: training text 10 MB or 50 MB, vocabulary 8k or 16k, learner Ridge or histogram gradient boosting (HGB).
- Each row: a point estimate with its 95% paired bootstrap interval (2,000 resamples). Values come from the rare-band contrast in the mini output of experiment 6.
- All eight intervals lie above zero. Point estimates range from 0.0022 to 0.0055; the largest is 50 MB / 16k / HGB.
- The pre-registered +0.02 threshold is NOT drawn (the plotting type has no reference lines). It is stated only in words here.
- The zero line is grey dashed, not solid black.
- Interval endpoints are drawn symmetric about each point, within 0.00006 of the exact bootstrap bounds.
- The x-axis runs from -0.005 to 0.025. There are no per-row horizontal gridlines.
- Files: fig2_v0.pdf (vector, deliverable), fig2_v0.png (preview), fig2_spec.json (source).
- Status: the run's own audit records this as a lead, not a finding, so the summary must report estimates, not a confirmed effect.

Write for a reader of the paper's figure record. Say what is plotted, what the main reading is, and the deviations from the planned design. Do not use the word "significant" for these intervals.
```

### [61] TOOL CALL — Read · 2026-12-23 14:23:27 UTC

```
/ai-inventor/.claude/skills/aii-paper-writing/references/writing-rules.md
```

### [62] TOOL RESULT — Read · 2026-12-23 14:23:27 UTC

```
{"type": "text", "file": {"filePath": "/ai-inventor/.claude/skills/aii-paper-writing/references/writing-rules.md", "content": "# Writing rules for every text this skill writes\n\nRead this file first, before writing or revising anything. These rules win over every other\ninstruction in this skill and in any brief: where one of them differs from the page budget, a\nword count, an example or a habit of the field, the rule here is followed. A rule marked\n\"abstract only\" applies to an abstract alone, and \"body text\" to introductions and sections.\nA \"Not this / This\" line under a rule is that rule's example. Most are the owner's own\ncorrections to a draft; the rest were written to illustrate the rule.\n\nWhere a rule in the first part differs from one in the second, the first part wins.\n\n## Part 1: how to write\n\n- Abstract only: an abstract states only the key result numbers. No confidence intervals,\n  p-values, kappas, artifact ids or secondary statistics; they belong in the body. Where the\n  spread matters, say it in a few words of text, not in interval brackets.\n- Use the field's own vocabulary. Check how papers of the same field write, build a word list\n  from them and keep to it; a word not on the list is looked up in those papers first (\"what do\n  similar papers use\"). Never use these words, whatever the field: delve, foster, testament,\n  tapestry, profound, paramount, pivotal, synergy, seamless, holistic, overarching, moreover,\n  inherently. Claude's other habitual words (intricate, showcase and the like) are out unless\n  papers of the field use them.\n- Plain and concise; no jargon. Avoid phrases such as \"marginalise out\". Write \"about\", not the\n  approximately-equal sign. Name the specific noun the first time, not a vague one. Avoid pompous\n  words, fluff and exaggeration. Present scientific and technical claims factually and logically.\n  - Not this: \"design choices\" with no explanation / This: say which design choices\n- No invented shorthand. Use the field's or the course's own words, not labels coined to save\n  space (\"stop test\", \"round\", \"end state\").\n- An abbreviation's letters follow its words, in that order, and the words are spelled out where\n  the abbreviation is introduced.\n  - Not this: \"models\" / This: \"Large Language Models (LLMs)\" at first use\n- No em dashes. Avoid LLM-specific characters such as \"—\". No \"X settles it\". No sentence that\n  sets a point up and gives it after a colon. Write two plain sentences, or join them with \"as\"\n  or \"so\".\n  - Not this: \"The probe has one weakness: it ignores word order.\" / This: \"The probe ignores word order, so it cannot separate these two inputs.\"\n- Avoid LLM-style prose: no colon reveals, no \"we call this ...\" to stage a reveal or relabel a\n  named thing, no runs of short punchy sentences, no tidy triads; no semicolons; split a long\n  sentence into two, with a connector, but do not break it into fragments; old information\n  before new, so each sentence links to the end of the one before.\n- One term per concept, defined in the sentence that first needs it, a term the paper coins\n  marked as such, no new term the paper does not need, and one language for one thing\n  everywhere.\n- Numbers are few, rounded and motivated; every claim keeps the scope of its source and carries\n  its qualifier (the condition a result holds under, stated beside the claim); no vague praise,\n  no comparative without its reference point, no \"this\" without a noun.\n- Writing goes one sentence at a time, each considered before the next, with the sentence's job,\n  the numbers it may state and what the reader already knows in front of the writer. Little\n  thinking per sentence means the brief gave too little to think about.\n- After a problem, say why it matters. A problem sentence is followed by the \"so what\".\n- To shorten, delete what the brief does not need; do not compress what stays. Delete a sentence\n  with no consequence, and maths the reader does not need.\n- Headings are short; a research-question heading is the question itself; the lowest level is\n  the paragraph's point.\n- Abstract only: open with the subject of the story and what it does, in the wide opening that\n  the rule below on the opening sentence describes; never with technical background or a\n  definition of the method.\n- Abstract only: order it as mechanism, stakes, open problem, approach, payoff, and say in one\n  sentence how the project will solve the problem. Keep capability claims and examples (a\n  theorem-proving example, how LLMs became more capable) out of the abstract; they go in the\n  introduction.\n- State a gap with \"However, none of these works ...\" only when the works were named in the\n  sentences just before it; \"these works\" must point at cited or named studies. Without them,\n  tie the gap to the prior-work sentence with \"therefore\" (\"It therefore remains unclear how\n  ...\"). Use \"However\" once, in the last sentence only. Ask \"how\" questions, never \"which\" or\n  \"whether\", also for the sub-questions.\n  - Not this: \"which\" for a research question / This: \"how\", for all of them\n- The opening sentence starts wide. It sets the context: the broad area and the problem a reader\n  from another field already recognises. It carries no technique, method name or mechanism. It\n  is short and plain: one idea, no \"by ...ing\" chain, no term that needs explaining. The\n  specific technique arrives in the second or third sentence, in plain words when it first\n  appears; a mechanism such as \"orthogonalising weights against a refusal direction\" does not\n  belong in an opening at all.\n- Write in a natural, human-driven academic and professional tone. It must be highly readable and\n  scannable for exhausted expert reviewers.\n- Strictly use sentence case for all titles, headings, and subheadings (e.g., \"Methodology for\n  agentic behavior modeling\" NOT \"Methodology For Agentic Behavior Modeling\"). Capitalize only the\n  first word and proper nouns.\n- Use 'we' sparingly. It is fine where the authors act ('We propose', 'We aim to test', 'We\n  release') and where the paper defines a term it coins ('We call this X'), never as filler\n  ('we can see', 'we note that').\n\n## Part 2: what an abstract and a section hold\n\n- [P1, abstract only] Length band: 90 to 180 words, 4 to 9 sentences, one paragraph. The band\n  covers a paper abstract too.\n- [P3, abstract only] State the state of the evidence with its limit built in, and the gap as\n  what stays open: \"leaving open how ...\", \"remains unclear how ...\". Never \"little attention\n  has been paid\".\n- [P7, abstract only] A results abstract has two to five numbers: the headline effect and the\n  one that limits it. This puts a count on the stated rule that an abstract gives only key\n  numbers.\n- [P8, all writing] Each number carries its comparator and unit; never a bare change. Every claim\n  of being \"better\", \"faster\" or \"next-generation\" is immediately followed by a targeted,\n  measurable baseline or a specific methodological approach.\n  - Not this: \"accuracy improves by 12%\" / This: \"accuracy rises from 61% to 73% on the same test set\"\n- [P9, abstract only] A term the paper coined stays out of the abstract unless the same sentence\n  defines it; describe the measure instead.\n- [P10, abstract only] At most one parenthesis, and only to define a term.\n- [P11, all writing] Hedge by scope in the noun phrase, not by modals: no may, might, could,\n  potentially, seems. At most one hedge verb (\"aim to\").\n  - Not this: \"the method may improve robustness\" / This: \"the method improves robustness in two of the four settings\"\n- [P12, all writing] Say a null in one clause with its consequence.\n- [P13, all writing] Tense follows status: present for what is known and what the project does,\n  past for pilots and results, future for deliverables.\n- [P14, all writing] Sentences: mean 18 to 24 words, none over 30. A longer sentence is split into\n  two linked sentences, not fragments, and not a run of short ones.\n- [P15, all writing] Plain verbs: run, keep, show, carry out, fill, release, study; not\n  leverage, facilitate, underscore, showcase.\n  - Not this: \"leverage the results\", \"showcase the gains\" / This: \"use the results\", \"show the gains\"\n- [P16, all writing] Lists of three are parallel in form (all -ing phrases, or all noun\n  phrases), and a colon only introduces a list.\n- [P17, abstract only] Connectors name the move and are rare: therefore for entailment, so for\n  consequence, but for contrast. No Moreover, Furthermore, Notably.\n  - Not this: \"Moreover, the effect holds across seeds.\" / This: \"The effect holds across seeds.\"\n- [P18, abstract only] Name benchmarks, tools and models by name and do not explain them in the\n  abstract.\n- [P20, body text] The introduction opens with the field in numbers: two to four cited findings,\n  each with its comparator, ending on what is left unsettled.\n- [P23, all writing] Rewrite what cannot be read in one pass. Odd collocations (\"carries over\n  across\", \"happen to AI scientists\", \"add less on\") are replaced by the plain verb a reader\n  expects.\n- [P24, all writing] Replace vague strength words (\"crucial\", \"stronger\", \"interpretable\",\n  \"improves lives\") with what changes for the reader.\n- [P26, all writing] A proposal's text is plain; a report may use the field's technical terms.\n", "numLines": 125, "startLine": 1, "totalLines": 125}}
```

### [63] TOOL RESULT — Agent · 2026-12-23 14:24:03 UTC

```
{"status": "completed", "prompt": "Write the \"summary\" field for a figure record. Return only the summary text (plain prose, 600 to 900 characters, no headings), in your reply. Do NOT write files.\n\nFacts to use:\n- The figure is a forest plot (fig2) of the rare-word unigram-minus-BPE boundary gain (Spearman) for eight cells of a cross-fitted design: training text 10 MB or 50 MB, vocabulary 8k or 16k, learner Ridge or histogram gradient boosting (HGB).\n- Each row: a point estimate with its 95% paired bootstrap interval (2,000 resamples). Values come from the rare-band contrast in the mini output of experiment 6.\n- All eight intervals lie above zero. Point estimates range from 0.0022 to 0.0055; the largest is 50 MB / 16k / HGB.\n- The pre-registered +0.02 threshold is NOT drawn (the plotting type has no reference lines). It is stated only in words here.\n- The zero line is grey dashed, not solid black.\n- Interval endpoints are drawn symmetric about each point, within 0.00006 of the exact bootstrap bounds.\n- The x-axis runs from -0.005 to 0.025. There are no per-row horizontal gridlines.\n- Files: fig2_v0.pdf (vector, deliverable), fig2_v0.png (preview), fig2_spec.json (source).\n- Status: the run's own audit records this as a lead, not a finding, so the summary must report estimates, not a confirmed effect.\n\nWrite for a reader of the paper's figure record. Say what is plotted, what the main reading is, and the deviations from the planned design. Do not use the word \"significant\" for these intervals.", "agentId": "ab1f14526c897dbb7", "agentType": "writer", "toolsUsed": ["Read"], "harnessNoteCount": 0, "harnessTailCount": 0, "adviceNotes": [], "harnessSectionHash": "34facd0130baa1ca", "content": [{"type": "text", "text": "Fig2 is a forest plot of the rare-word unigram-minus-BPE boundary gain in Spearman rho across eight cells of the cross-fitted design. The cells vary training text size (10 MB, 50 MB), vocabulary size (8k, 16k), and learner (Ridge, histogram gradient boosting). Each row shows a point estimate with its 95 percent paired bootstrap interval from 2,000 resamples of the rare-band contrast in experiment 6. All eight intervals lie above zero, with point estimates from 0.0022 to 0.0055. The largest estimate, 0.0055, appears in the 50 MB / 16k / HGB cell. A grey dashed line marks zero, and the x-axis runs from -0.005 to 0.025. The pre-registered +0.02 threshold is absent, as the figure type carries no reference lines. The audit records this contrast as a lead, not a confirmed finding, so these intervals show a consistent positive direction but do not establish a confirmed effect."}], "resolvedModel": "claude-opus-4-6[1m]", "totalDurationMs": 39204, "totalTokens": 9927, "totalToolUseCount": 1, "usage": {"output_tokens_details": {"thinking_tokens": 2281}, "input_tokens": 1, "cache_creation_input_tokens": 2734, "cache_read_input_tokens": 4665, "output_tokens": 2527, "server_tool_use": {"web_search_requests": 0, "web_fetch_requests": 0}, "service_tier": "standard", "cache_creation": {"ephemeral_1h_input_tokens": 0, "ephemeral_5m_input_tokens": 2734}, "inference_geo": "global", "iterations": [{"input_tokens": 1, "output_tokens": 2527, "cache_read_input_tokens": 4665, "cache_creation_input_tokens": 2734, "cache_creation": {"ephemeral_5m_input_tokens": 2734, "ephemeral_1h_input_tokens": 0}, "type": "message"}], "speed": "standard", "fallback_credit": null}, "toolStats": {"readCount": 1, "searchCount": 0, "bashCount": 0, "editFileCount": 0, "linesAdded": 0, "linesRemoved": 0, "otherToolCount": 0}, "canContinueAgent": false}
```

### [64] ASSISTANT · 2026-12-23 14:24:03 UTC

```
Fig2 is a forest plot of the rare-word unigram-minus-BPE boundary gain in Spearman rho across eight cells of the cross-fitted design. The cells vary training text size (10 MB, 50 MB), vocabulary size (8k, 16k), and learner (Ridge, histogram gradient boosting). Each row shows a point estimate with its 95 percent paired bootstrap interval from 2,000 resamples of the rare-band contrast in experiment 6. All eight intervals lie above zero, with point estimates from 0.0022 to 0.0055. The largest estimate, 0.0055, appears in the 50 MB / 16k / HGB cell. A grey dashed line marks zero, and the x-axis runs from -0.005 to 0.025. The pre-registered +0.02 threshold is absent, as the figure type carries no reference lines. The audit records this contrast as a lead, not a confirmed finding, so these intervals show a consistent positive direction but do not establish a confirmed effect.
```

### [65] TOOL CALL — Bash · 2026-12-23 14:24:07 UTC

```
Replace summary with writer text and validate JSON:
W=/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_3_gen_viz/gen_viz_2; cd $W && python3 - <<'EOF'
import json
p='/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_3_gen_viz/gen_viz_2/.terminal_claude_agent_struct_out.json'
d=json.load(open(p))
d['summary']=("Fig2 is a forest plot of the rare-word unigram-minus-BPE boundary gain in Spearman rho across eight cells of the cross-fitted design. The cells vary training text size (10 MB, 50 MB), vocabulary size (8k, 16k), and learner (Ridge, histogram gradient boosting). Each row shows a point estimate with its 95 percent paired bootstrap interval from 2,000 resamples of the rare-band contrast in experiment 6. All eight intervals lie above zero, with point estimates from 0.0022 to 0.0055. The largest estimate, 0.0055, appears in the 50 MB / 16k / HGB cell. A grey dashed line marks zero, and the x-axis runs from -0.005 to 0.025. The pre-registered +0.02 threshold is absent, as the figure type carries no reference lines. The audit records this contrast as a lead, not a confirmed finding, so these intervals show a consistent positive direction but do not establish a confirmed effect. Deviations from the planned design: the zero line is grey dashed rather than solid black, interval endpoints are drawn symmetric about each point (within 0.00006 of the exact bootstrap bounds), and there are no per-row horizontal gridlines. Files: fig2_v0.pdf (vector, deliverable), fig2_v0.png (preview), fig2_spec.json (source).")
print(len(d['summary']))
json.dump(d,open(p,'w'),indent=2)
EOF
python3 -m json.tool .terminal_claude_agent_struct_out.json >/dev/null && echo valid
```

### [66] TOOL RESULT — Bash · 2026-12-23 14:24:07 UTC

```
{"stdout": "1213\nvalid", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [67] ASSISTANT · 2026-12-23 14:24:12 UTC

```
The figure is rendered and checked, but it departs from the spec in two ways: the +0.02 threshold line is missing and the confidence intervals are symmetrised.

**What's in the workspace** (`/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_3_gen_viz/gen_viz_2`)
- `fig2_v0.pdf` (deliverable), `fig2_v0.png` (preview), `fig2_spec.json` (source).
- `README.md`, `.aii/manifest.yaml` (no heavy paths, so no entries), and `.terminal_claude_agent_struct_out.json`.

**Data check.** The eight points come from the rare-band `D_gain_unigram_minus_bpe` per cell in `mini_method_out.json` of experiment 6 (`iter_2/gen_art/gen_art_experiment_6`). They match the specification's values to four decimals. The figure uses the rare band, as the spec asks; the artifact's own decision rule uses the overall band, which gives different numbers. All eight rare-band intervals lie above zero, and the largest point is 0.0055 (50 MB / 16k / HGB).

**Deviations from the spec**
- **Threshold line not drawn.** The forest type cannot draw reference lines, and I could not add one without writing plotting code. The +0.02 threshold appears only in the caption and summary text.
- **Zero line is grey dashed, not solid black.** This is the forest type's default.
- **Intervals are symmetrised.** The forest type accepts only symmetric error bars. Each interval is drawn as the point ± half its width. Endpoints differ from the exact bootstrap bounds by at most 0.00005.
- **No per-row gridlines.** The renderer draws vertical gridlines only.
- **X-axis label** reads "Unigram minus BPE boundary gain (Spearman, rare word types)". I added "rare word types" so the quantity is named exactly.
- **Tick marks** are the renderer's automatic ones, not the 0.005 steps the spec gave.

**Caption** (writer-drafted, from the rendered image):
> Unigram-minus-BPE boundary gain on rare word types across all eight design cells. Every interval excludes zero, but every point estimate (range 0.002 to 0.006) falls well below the pre-registered +0.02 threshold. Error bars are 95% paired bootstrap confidence intervals from 2,000 resamples over 217,224 rare types.

The run's audit records this result as a lead, not a finding. Its unresolved deviation (the ridge rare-band value falls below an earlier round's range) also applies to this figure's ridge rows. The caption and summary report estimates, not a confirmed effect.
```
