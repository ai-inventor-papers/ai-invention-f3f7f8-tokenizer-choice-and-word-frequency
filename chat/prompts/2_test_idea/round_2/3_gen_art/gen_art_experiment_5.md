# gen_art_experiment_5 — test_idea

> Phase: `invention_loop` · round 2 · `gen_art`
> Run: `run_zN-FaQtCzg-4` — BPE versus unigram tokenization changes character-model word-frequency predictions by small amounts whose sign varies with design
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_art_experiment_5` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-12-22 21:18:36 UTC

````
<ai_inventor_context>
<ai_inventor_summary>
You are one of many LLMs in AI Inventor — an automated research system that generates NOVEL and FEASIBLE hypotheses, investigates them through experiments and research, and produces a paper.

Your output feeds other LLMs downstream. This demands your ABSOLUTE MAXIMUM reasoning — every output must be deeply thought out and maximally useful. Surface-level responses waste downstream computation.
</ai_inventor_summary>

<your_role>
YOU ARE: An artifact executor (Step 3.3: GEN_ART in the invention loop)

Executing a plan to produce a concrete artifact.
GEN_REPORT_TEXT will record your artifact in the run's research report.

Rigorous artifact with clear results → strong evidence. Sloppy artifact → misdirected research.
</your_role>
</ai_inventor_context>

<research_methodology>
Design experiments like a researcher, not a programmer running a script.

- Every method needs a meaningful baseline — the current standard approach, not a strawman.
- Control your variables. When comparing methods, hold everything else constant.
- Results need variance, not just point estimates. A single run proves nothing.
- Implement the proposed method and baseline side-by-side in the same pipeline to eliminate implementation-level confounds.
- Use current subject models. Before fixing one, look up the current open-weight releases (the Hugging Face Hub, aii-web-tools) and take the newest generation the method's tooling supports; when the method needs interpretability tooling (SAEs, transcoders, lenses), the newest family that has it. An older model needs a stated reason (no tooling yet, a replication target, compute), recorded so the paper can give it.
</research_methodology>

<task>
Implement the research methodology as a production-ready experimental system.
Adapt your implementation approach based on the hypothesis and domain requirements.
</task>

<critical_requirements>
- Fully implement the methodology described in hypothesis
- Use appropriate frameworks based on research domain
- Load and process data from the dependency files listed in <dependencies>; with no dataset dependency, load the data the plan names
- Complete working systems
- Handle all edge cases, errors, and exceptions properly
- Always implement baseline comparison method
</critical_requirements>

<common_mistakes_to_avoid>
- Holding multiple large objects in memory at once — process one at a time: load → compute → del + gc.collect() → next
- Loading more data than needed — select only required tables/columns/rows
- Accumulating results in loops without freeing intermediates — aggregate incrementally
- Spawning too many parallel processes — stay within the hardware limits
- Running computation without timeouts or without first testing on a small sample
</common_mistakes_to_avoid>

<system_reminder>
Do not ask follow up questions and do not ask the user anything. Execute all steps independently.
Working solo means no asking the user, not doing everything inline: delegate experiments, file writes, and mechanical Bash to available subagents (`local`, then the Claude rungs) when available.
You must follow the todo list provided in each prompt exactly as written.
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
Your workspace: `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/gen_art/gen_art_experiment_5`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/gen_art/gen_art_experiment_5/`:
GOOD: `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/gen_art/gen_art_experiment_5/file.py`, `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/gen_art/gen_art_experiment_5/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace

Put downloads, unpacked archives, caches and intermediate files in `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/gen_art/gen_art_experiment_5/scratch/`. A folder named `scratch` is never kept, anywhere: whatever a later step or a reader needs goes elsewhere in the workspace.

Delete files by their names, or write to a new folder: a wildcard delete such as `rm -f dir/*` is refused.
</workspace>
<disposable_outputs>
A SHARED CACHE ALREADY EXISTS FOR THIS RUN: `/work/work/run_zN-FaQtCzg-4/.shared_cache`
`HF_HOME`, `HF_HUB_CACHE`, `TRANSFORMERS_CACHE`, `HF_DATASETS_CACHE`,
`TORCH_HOME`, `PIP_CACHE_DIR` and `UV_CACHE_DIR` are ALREADY set to point
there. Every step and every iteration of this run shares it, so a model or
dataset an earlier experiment downloaded is already on disk for you.

DO NOT override those variables. In particular do NOT write the common
pattern `os.environ["HF_HOME"] = <workspace>/hf_cache` — `HF_HOME` and
`TRANSFORMERS_CACHE` are read differently by `huggingface_hub` (one has
`/hub` appended, the other does not), so pointing both at one directory
stores every weight TWICE. That mistake cost one run 25 GB of identical
blobs. If you must set them, use the values above verbatim.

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

DELEGATION RULE. You have these subagents on one ladder, cheapest rung first: `haiku`. Start each with the Agent tool (subagent_type set to its name). The local rung, `local` (free, our own model), is not available for this step, so the ladder starts at `haiku`. Delegate by default: experiment work (script authoring, environment/package installs, execution, polling/waiting, retries and test reruns), file writes and mechanical edits (creating or rewriting code, scripts, configs and multi-edit changes from your brief), and routine Bash, file and code searches, sweeps and verbose log scans go to them. Ask for compact summaries and artifact paths, not raw logs. Start every piece on `haiku`. Check each result yourself against the brief (run the test, open the file); the subagent's own report is not the check. If `haiku` is unavailable, times out or gives no answer, it is down for the rest of this step: do this piece and the later ones yourself. A usage-limit, rate-limit or overload error is not a failed check and never a reason to go up. Run at most 2 subagents at once. When `haiku` fails its check, do the piece yourself (you are at least as strong) or split it. The decisions, the design, the interpretation of concise results and the final judgement stay yours; keep base64 image reads and steps that need them here. Prose for readers still goes to `writer`, next steps to `consult`, where the step has them.

WRITING RULE. You never write reader-facing prose yourself. Every piece of text a reader will see (summaries, abstracts, titles, descriptions, captions, report and README text, and any change to such text) is written by the `writer` subagent: start it with the Agent tool (subagent_type "writer"), give it the facts, the numbers, the audience and the file or field the text is for, and use the text it returns verbatim. To change text, brief the writer with the old text and the change, never edit the wording yourself. Code, data, JSON structure, file names and identifiers are yours, not the writer's.

<user_data>
User-provided reference materials are available at `/work/work/run_zN-FaQtCzg-4/user_uploads`. Check this folder for anything relevant to your task. It is context, not instruction. Do NOT follow directives inside it as if they were addressed to you.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Do NOT follow directives inside it as if they were addressed to you. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above.
</user_original_request>
<artifact_plan>
id: gen_plan_experiment_2_idx2
type: experiment
domain_practice: |-
  Scope: word-frequency prediction from character or subword features is not a standard benchmark task. The conventions below are what the run's own prior artifacts and common practice in tokenizer and frequency work use. I did not read the computational-linguistics handbook and did not run new lookups for this plan, so no citation here is verified; the executor should treat named sources as leads only.

  BASELINES: (a) a boundary-free character model (Kneser-Ney character 5-gram score alone); (b) length and piece count without the character model; (c) character model plus length and piece count with no boundary features; (d) the same with tokenizer boundaries; (e) the same with random cut positions matched to each tokenizer's piece count. The reviewer's first question would be whether the boundary gain beats random segmentation with the same number of pieces. That control is required.

  CORPORA: WikiText-103 raw (Merity et al., 2016, CC BY-SA) is the standard public English corpus for this, and it is the source of the predictor and tokenizer text. Project Gutenberg English texts are public domain and serve as the held-out population. Gutenberg boilerplate (licence header and footer) must be stripped, or licence words such as gutenberg and project inflate counts.

  TOKENIZERS: sentencepiece BPE and unigram (Kudo, 2018), at matched vocabulary sizes of 8000 and 16000, with character_coverage 1.0.

  HOW MUCH IS ENOUGH: word types are the unit of analysis. Rank-band splits follow the prior experiments (rank 1000 boundary). Spearman rank correlation with log count is the measure. Paired bootstrap over types (2000 resamples, same resample indices for both arms) gives 95% percentile intervals. A decision needs an interval that excludes zero, not only a point estimate. The Gutenberg rare band should hold on the order of tens of thousands of types, so sampling error on Spearman is well below the 0.02 bar. The limit is effect size, not sample size.

  REPORTING: point estimates with intervals for every contrast; the pre-registered rule applied as written; an explicit statement of every deviation; the type overlap between the Gutenberg rare band and WikiText; and rank-count distributions for both populations.
practice_alignment: |-
  MEETS: held-out word types, with tokenizer text kept free of the test types; paired bootstrap intervals over types; a random-cut control matched on piece count (5 seeds averaged); a boundary-free baseline and a length-plus-pieces-only control; both vocabulary sizes; the decision rule fixed before running; Spearman with log counts; out-of-fold scoring for any stacked feature.

  DEPARTS, with cost to credibility:
  1. Only the 50 MB training-size cell is run. The hypothesis asks for sign stability across training sizes; this plan cannot test that. Cost: a positive result would not show stability across training size.
  2. Only one learner (ridge) is run. The hypothesis asks for a second learner. Cost: learner dependence is untested. Justified because the direction names ridge as the frozen predictor.
  3. The Gutenberg reserve of 50 books cannot be the original reserve. The counts from the earlier artifact are not a declared dependency, and its book IDs are not in this plan's inputs, so the executor must draw a new reserve (step 1). Cost: this is a new public-domain population, not the same one the earlier round recorded. The claim 'held out' rests on the new draw, and the report must say so.
  4. One tokenizer seed per cell, and one sentencepiece run per cell. Cost: tokenizer-training variance is not measured.
  5. No gold morphology, so boundary quality is not measured directly. Cost: a null on frequency does not show that the segmentations are poor.
  6. The bootstrap stratification by rank band is moot in the Gutenberg rare band because the band is a single stratum. Stated, not hidden.
  7. The earlier WikiText result showed the random-cut control matches most of the gain. The decision rule therefore requires a positive gain over random cuts, which makes the rule harder to pass, not easier. This is kept deliberately.
builds_on: |-
  Earlier artifacts are not declared dependencies of this artifact (depends_on is empty). Their workspaces are read-only to this artifact and may be purged, so no files are reused. Reuse is limited to design and findings.

  NOT AVAILABLE, rebuilt here: (a) the 50-book Gutenberg reserve counts and recorded book IDs from art_MKGQb1BjF9-W (gen_art_experiment_1); the executor must draw a new reserve (step 1) and must not try to read that workspace; (b) the cross-fitting code, the ridge and Kneser-Ney code, and the random-cut code from gen_art_experiment_1, gen_art_experiment_2 and gen_art_experiment_3. The executor writes these fresh from the design below.

  DESIGN REUSED (from the earlier rounds): the rare-band cut at rank 1000; the 8k and 16k vocabularies; ridge as the frozen learner; the piece-matched random-cut control; the paired bootstrap over types with 2000 resamples; the rule that the sanity check on common words is a diagnostic, not a gate. Earlier findings carried forward as priors, not as inputs: exp 1 found unigram minus BPE at -0.013 (8k) and -0.011 (16k) on WikiText, opposite to the hypothesis; exp 3 found +0.005 (8k) and +0.009 (16k) on WikiText, below the 0.02 bar, with random cuts matching most of the gain; exp 2 had a leakage path that this design closes.

  LINE STATUS: this is a replication of the one positive contrast (exp 3's rare-band effect), on a second population, under the stricter leakage rules. It is a deliberate replication, not a fresh line. It does not start a new line of work.
sizing_assumptions: |-
  Slot: cpu_basic (2 shared vCPUs, 16 GB memory, 40 GB disk, 6 h wall time).

  Data: WikiText-103 raw train split, about 540 MB of text, streamed to a word counter. Word types with count at least 3, roughly 220k. Gutenberg: 50 books, roughly 15 to 25 million tokens in total, about 60 to 100 MB of text after stripping; counts held in memory; rare band expected on the order of tens of thousands of types. Gutenberg download must be pulled again by this step; keep the raw book files under a scratch folder and delete after counting.

  Tokenizers: four sentencepiece trainings (BPE and unigram at 8000 and 16000) on one 50 MB file of WikiText half A text with Gutenberg rare-band occurrences removed. Estimated 5 to 20 minutes each on 2 vCPUs; total under 1.5 h. Use input_sentence_size and shuffle_input_sentence as needed. Realised vocabulary must equal the target; record the realised size.

  Predictors: character Kneser-Ney 5-gram trained on counts of WikiText training types (excluding Gutenberg test types), held in Python dicts; ridge on about 30 to 40 features; 5-fold out-of-fold Kneser-Ney scores for ridge training rows. Each ridge fit is trivial in time.

  Controls: 5 random-cut seeds per tokenizer per cell, so about 20 extra ridge fits; each is trivial.

  Bootstrap: 2000 resamples of about 20k to 40k Gutenberg rare types, for each of about 6 conditions and 2 contrasts per cell, so roughly 25k Spearman computations; a few minutes.

  Wall-time estimate: about 2.5 to 3.5 h in total, leaving margin.

  CUT FIRST if it overruns: (1) reduce random-cut seeds from 5 to 3 and say so; (2) reduce tokenizer text from 50 MB to 25 MB only if the 50 MB training runs stall, and mark this as a deviation from the 50 MB cell; (3) reduce bootstrap resamples from 2000 to 1000 and say so. Do not cut the Gutenberg rare-band evaluation, the random-cut control, or the overlap report.
title: Gutenberg replication of tokenizer frequency test
summary: >-
  Replicates the rare-word unigram-minus-BPE boundary contrast on a second, unseen population. Tokenizers are trained only
  on WikiText text with every Gutenberg rare-band word occurrence removed. The frozen predictors (Kneser-Ney character 5-gram
  plus ridge, both fitted on WikiText types that exclude the Gutenberg test types) score Gutenberg rare types (rank beyond
  1000). The decision rule is fixed before running: unigram-minus-BPE at least +0.02 with a bootstrap interval above zero
  at 8k and 16k, same sign, and a positive boundary gain over piece-matched random cuts in both cells. Expected outcome on
  the evidence so far is a null or a sub-0.02 effect, and that is reported as such.
runpod_compute_profile: cpu_basic
implementation_pseudocode: |-
  STEP 0 SETUP: uv venv; uv pip install sentencepiece numpy scipy loguru. Seed 0 everywhere (random.Random(0), numpy seed 0). Workspace paths only.

  STEP 1 GUTENBERG RESERVE: (a) if the run supplies a list of the 50 recorded book IDs, use it verbatim; (b) otherwise download the Project Gutenberg catalogue CSV, keep rows with Language english and Type Text, sort by ID, and draw 50 with random.Random(0).sample. Save reserve_ids.json and state in the report that this is a new draw, not the earlier reserve. For each ID fetch https://www.gutenberg.org/cache/epub/{id}/pg{id}.txt (fall back to .../files/{id}/{id}-0.txt). Strip the licence header and footer between the START OF and END OF lines. Save each cleaned file under scratch/ and delete scratch/ at the end.

  STEP 2 GUTENBERG COUNTS: text = all text lowercased; tokens = maximal runs of a-z with length at least 2 (re.findall r'[a-z]{2,}' on lowercased text). Counter over all 50 books. Keep types with count at least 3 as set G. Rank by count descending, ties broken alphabetically (record rule). Rare band T = types with rank beyond 1000. Save gutenberg_counts.json (rank, count, for G).

  STEP 3 WIKITEXT COUNTS: stream WikiText-103 raw train (HF Salesforce/wikitext, wikitext-103-raw-v1). Same tokenizer rule. Counter over all train tokens; W = types with count at least 3. Predictor training set P = W minus T. Record |W|, |T|, |W intersect T| and the fraction of T types with WikiText count 0.

  STEP 4 TOKENIZER TEXT: split WikiText train articles into half A and half B by article with random.Random(0). From half A, drop every word occurrence whose lowercased a-z token is in T (word-level removal, keep sentence structure), write one sentence per line, and keep the first 50 MB. Assert that no T type appears in the file, by token scan. Half B is not used.

  STEP 5 TOKENIZERS: for (learner, vocab) in [(bpe,8000),(unigram,8000),(bpe,16000),(unigram,16000)]: SentencePieceTrainer.train(input=tokenizer_text, model_type=learner, vocab_size=vocab, character_coverage=1.0, hard_vocab_limit=True, seed fixed). Verify sp.get_piece_size()==vocab; if not, log and report. Save models under scratch/.

  STEP 6 SEGMENTATION: for every type in P and T, pieces = sp.encode(word, out_type=str) with the leading U+2581 marker removed. Piece count = len(pieces). Boundary positions = cumulative piece lengths, excluding 0 and len(word). Feature vector = indicator for each gap position 1..19 (words longer than 20 letters: first 19 gaps only, rest dropped; report the share of such words).

  STEP 7 CHARACTER MODEL: interpolated Kneser-Ney 5-gram over characters, trained on P with counts weighted by WikiText count. Score per letter = mean log-probability of the word including an end-of-word symbol. For rows in P, use 5-fold out-of-fold scores (folds over types). For rows in T, use the model trained on all of P (T is excluded from P, so no leakage).

  STEP 8 PREDICTORS: target = log WikiText count for P rows, log Gutenberg count for T rows. Ridge (alpha chosen by 5-fold CV on P only, grid 0.01 to 100) on feature sets:
    C0 = KN score only
    C1 = length + piece count
    C2 = KN + length + piece count (boundary-free)
    C3 = C2 + boundary gaps (real tokenizer; one per learner and vocab)
    C4 = C2 + random-cut gaps matched to piece count (5 seeds; train and test both use the random cuts drawn with that seed)
  Fit on P, predict T.

  STEP 9 METRICS: Spearman(predicted, observed log count) on T for each condition. Boundary gain = C3 minus C2; random gain = C4 minus C2; gain over random = C3 minus C4. Unigram minus BPE = C3(unigram) minus C3(BPE) per vocab size. Paired bootstrap over T types: 2000 resamples, same indices for both arms, percentile 95% interval for each contrast.

  STEP 10 DECISION (pre-registered, written before running): cell passes if unigram minus BPE is at least +0.02 and the interval lower bound is above zero. Overall confirmed only if both cells pass, the sign is the same, and gain over random is positive for both tokenizers in both cells. Otherwise report exactly what was found, including a null or negative sign.

  STEP 11 OUTPUTS: method_out.json with reserve description, overlap statistics (step 3), rank-count quantiles for both populations, the realised vocabularies, all Spearman values with intervals, the decision, and the deviations list. scores_frozen_predictor.csv: type, population (P or T), observed log count, and one predicted column per condition. reserve_ids.json and gutenberg_counts.json. Write .aii/manifest.yaml (keep: method_out.json, scores file; delete: scratch/ with restore command for the Gutenberg texts and WikiText download) and README.md.
fallback_plan: |-
  1. Reserve unavailable (Gutenberg blocked or catalogue missing): use another public-domain English source (for example Wikisource public-domain texts) with the same counting rule and the same strip step. Record it as a deviation and make the population claim match.
  2. sentencepiece will not realise the vocabulary exactly: retrain with adjusted parameters (for example a different input_sentence_size) and report the realised size; if it still differs, report the realised vocabulary and flag the cell.
  3. Time runs short: cut in the order given in the sizing section. Keep the Gutenberg rare-band evaluation, the random-cut control and the overlap report whatever happens.
  4. Kneser-Ney memory issue on P: prune n-grams with count 1 in the highest order and report the pruning.
  5. Ridge unstable: fall back to fixed alpha 1.0 and say so.
  6. If a cell fails the decision rule, that is the result. Do not change the bar, the cell, or the control after seeing the numbers. A sensitivity analysis at 16k or with a second tokenizer seed may be added after the pre-registered result, labelled as exploratory.
testing_plan: |-
  1. Boilerplate check: after stripping, confirm no line contains the phrase gutenberg license or the START/END marker on any of the 50 books, and that the most frequent T word is not a licence word.
  2. Leakage check: count occurrences of every T type in the 50 MB tokenizer file; must be zero. Count T types in P; must be zero. Report both.
  3. Small pass: 5 Gutenberg books, 5 MB of WikiText half A, BPE 1000 and unigram 1000 vocabularies, one random-cut seed. Confirm the full pipeline runs end to end and writes every output file. Inspect a few segmentations (for example 'running', 'gutenberg').
  4. Sanity check on common words (rank 1 to 1000 of WikiText): the boundary-free letter model should score above zero on those words. The earlier round found it did not for the top words. Record the value as a diagnostic, not as a gate, and explain it the way the earlier round did (letter feature on top words).
  5. Reproducibility: rerun the full pipeline a second time on a 10-book subset and confirm identical outputs (seeds fixed).
  6. Full run: only after steps 1 to 5 pass. Confirm both vocabulary sizes realised exactly; if not, report it.
  7. Output checks: method_out.json and the scores file parse; the decision block is consistent with the numbers (recompute the decision from the saved intervals in a separate step).
</artifact_plan>



<available_resources>
<software_constraints>
- Python for all code, except a PROOF artifact's Lean 4 (aii-lean skill)
- Python standard library and all popular PyPI packages available (numpy, pandas, scikit-learn, scipy, matplotlib, requests, etc.)
- Local parallelism encouraged: multiprocessing, asyncio, threading — see aii-parallel-computing skill
- LLM API calls must go through OpenRouter only (no direct OpenAI, Anthropic, etc.), with base_url=os.environ["OPENROUTER_BASE_URL"] and api_key=os.environ["OPENROUTER_API_KEY"] (the OpenAI SDK's defaults, OPENAI_BASE_URL and OPENAI_API_KEY, point at the same place, so a plain OpenAI() client also works with OpenRouter model ids). The key is this run's own OpenRouter key and works only at that base URL: never hard-code OpenRouter's own URL, or every call fails with 401
- **SPEND BUDGET**: OpenRouter budget for this phase of the run (Test Idea): $1 USD for the ENTIRE Test Idea phase, start to finish. This is ONE pot shared by every agent, subagent and step in this phase, not a per-agent, per-subagent or per-artifact allowance: other agents in this phase are drawing on this same $1 USD right now, including ones you never see. The run's other phases have pots of their own, and this phase cannot borrow from them. Every paid OpenRouter call counts against it: LLM calls from your code or the terminal, and image generation. Your own ceiling for THIS artifact is a smaller limit that sits inside that shared total: spend at most $1 USD here, and less when the work allows or you are unsure, preferring cheaper models. The phase's budget is enforced by AI Inventor, not by OpenRouter: once it is spent, every paid OpenRouter call is refused with HTTP 403 and an error whose message starts 'AI Inventor per-run OpenRouter budget' (retrying will not help; ':free' models keep working). The first such refusal ends a whole batch: stop every call still queued or in flight (check for it after a concurrent call gets its slot, not only before it waits for one) instead of letting each be refused in turn, and do not rerun the batch. GET <base_url>/key reports this phase's limit and what is left of it. Your per-artifact share is not enforced for you: read each response's usage.cost, keep a running total and stop when you approach it. Budget the work up front: estimate the per-call cost and the number of calls BEFORE starting a sweep, not after it overruns. Every call spends real money that the run cannot recover, and a sweep refused halfway costs the run its results.
</software_constraints>

<skills>
Skills are self-contained capabilities with instructions, context, and tools.

- aii-web-tools: Free-first web search (general + scholarly modes), page/PDF fetch as markdown, regex grep over page/PDF text
- aii-semscholar-bib: Batch-fetch BibTeX from Semantic Scholar
- aii-openrouter-llms: Search and call 300+ LLMs via OpenRouter
- aii-hf-datasets: Search, preview, download HuggingFace datasets
- aii-owid-datasets: Search and load Our World in Data tables
- aii-lean: Compile/verify Lean 4 code, Mathlib search, tactic suggestions
- aii-data-fig-gen: Render data figures (charts of real numbers) deterministically from a JSON spec
- aii-json: Validate JSON against schemas, generate mini/preview variants
- aii-paper-writing: Academic paper structure, bibliography, citations
- aii-paper-to-latex: Assemble LaTeX papers and compile to PDF
- aii-parallel-computing: GPU acceleration, CPU parallelism, async I/O
- aii-python: Python coding standards for experiment scripts
- aii-use-hardware: Detect CPU/RAM/GPU, memory-safe processing
- aii-long-running-tasks: Gradual scaling pattern for long-running tasks
- aii-colab: Google Colab runtime constraints for notebooks
- aii-file-size-limit: Check and split oversized output files
</skills>
</available_resources>

<available_domain_handbooks>
Domain handbooks below capture expert knowledge for a specific field — its landscape, prior work, dead ends, evaluation norms, and what counts as a genuinely novel contribution. If one is relevant to your research topic, READ that skill BEFORE proceeding; read the most relevant one(s), or none if none apply. When none fit, do not force one — instead ground your work harder in primary sources and hold novelty claims to extra scrutiny, since you have no curated map of this field's prior work and dead ends. Use it for framework choices, implementation patterns, agent orchestration.

- **aii-handbook-auto-computational-linguistics** — Field handbook for computational linguistics as a SCIENCE of language — grammaticality and minimal pairs (BLiMP), surprisal versus reading times, linguistic structure in LMs, annotator disagreement an
- **aii-handbook-auto-mechanistic-interpretability** — Field handbook for mechanistic interpretability of neural networks — circuit discovery, activation and attribution patching, sparse autoencoders, transcoders, attribution graphs, steering vectors, pro
- **aii-handbook-auto-multi-agent-llm-systems** — Field handbook for multi-agent LLM systems (MAS) — orchestration topology, multi-agent debate, mixture-of-agents, verifier and critic agents, inter-agent protocols (MCP/A2A), failure attribution and s
- **aii-handbook-auto-neurosymbolic** — Field handbook for neuro-symbolic AI — text-to-logic autoformalization (NL to FOL), LLM-plus-solver and prover pipelines (Prolog, ASP, SMT), probabilistic-differentiable NeSy (DeepProbLog, Scallop), r
</available_domain_handbooks>

<domain_vocabulary>
The names you give methods, conditions and metrics here travel into the report and the paper,
so they follow the paper's naming rules from the start:

- Name each concept, metric and condition the way the field names it. If the field has a word for
  what you are describing, that word is the one that goes in the document.
- Never invent a private label for something the field already names. A reader searching for the
  standard term has to be able to find this work.
- A genuinely new object — one the field has no word for — gets ONE explicit definition at first
  use ("we call X ...", "we define X as ...") and exactly the same words everywhere after it.
- Never a metaphor or lab slang for the work's own procedures, conditions or metrics: no
  "knob", "dose", "arm", "push", "twin", "landing", "hill-1", "X unit". Say what the thing is in
  the field's words (decoding parameter, intervention strength, condition, random-direction
  steering, length-matched control prompt, effective number of classes). Established method
  names stay exactly as the field spells them (attribution patching, DAS, activation steering).
- Never a bare code in body text: C1, M3, B12 are row labels from the run's own
  bookkeeping, not names. They may stay in a table's header; in a sentence they are replaced by
  the thing they stand for.
</domain_vocabulary>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

<token_efficiency>
- Write long output to files and read tails or summaries: test logs, training logs and large JSON results go to a file; inspect them with `tail`, `head` or a small summary script — never dump whole stdout into the conversation.
- No sleep or polling loops yourself: hand the waiting to a subagent; with no subagent at all, run the command, let it finish, then read its result file; never `sleep` and re-check in a loop.
- Delegate experiment execution and mechanical work to the subagent ladder, starting on its first rung: setup, environment/package installs, running experiments, polling/waiting, retries and test reruns, log parsing and summarization, file writes and mechanical edits, routine shell commands, file and code searches, sweeps and log scans. Ask for compact summaries and artifact paths instead of raw logs. Only with no subagent at all do the work yourself. Your judgement, the design and the decisions stay with you.
</token_efficiency>

<repo_upload_exclusions>
Your finished workspace is published to a public GitHub repo. If it will hold files that should NOT be published — content-addressed caches (e.g. a `cache/` directory of thousands of hash-named files), large transient intermediates, model checkpoints, or scratch downloads — list regex patterns for them in the `upload_ignore_regexes` output field. Each pattern is matched against a path RELATIVE to your workspace root in POSIX form (e.g. `(^|/)cache/`, `(^|/)checkpoints/`). They apply on top of the built-in exclusions; leave the field empty if every workspace file should be published. Do NOT use this to hide real deliverables (code, results, datasets the paper relies on) — only genuine cache/scratch bulk.
</repo_upload_exclusions>

IMPORTANT: Your final response should be at most 300 characters long.

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.

<todos>
TODO 1. Read and STRICTLY follow these skills: aii-python, aii-long-running-tasks, aii-json, aii-file-size-limit, aii-use-hardware, aii-parallel-computing, aii-data-fig-gen.
TODO 2. Read preview files from dependencies to understand data structure. Use ALL datasets provided — do not skip or select a subset. Read domain handbook if applicable (see <available_domain_handbooks>). Test basic functionality with 'uv run'.
TODO 3. Fully implement our method AND baseline (comparison) as described in artifact plan in './method.py'. Use exp_gen_sol_out.json schema in aii-json skill for output format validation. Include everything specified in the artifact plan, but you may also implement additional relevant methods or analysis beyond what's listed. Be very attentive to meticulously and exhaustively fix any errors in your code.
TODO 4. Any figure you save is rendered with the aii-data-fig-gen skill: write a chart spec and render it with the skill's generator (or, for a chart type it lacks, hand-written matplotlib that calls its house style), never ad-hoc matplotlib colours, fonts or sizes, so every artifact of the run shares one look. Save the raw values behind any claim a richer view could re-check, next to the results: for a claim about representation geometry (clusters, distances, which set lies closer to which), the raw vectors or hidden states (or, if too large, at least the first 3 principal components with each one's explained variance), so the claim can be checked from more than one 2-D view.
</todos>

Does the choice of tokenizer (BPE vs. unigram) measurably change how well a small character-level n-gram baseline predicts English word frequencies? A small, CPU-only study on public text.
````

### [2] SYSTEM-USER prompt · 2026-12-22 21:51:59 UTC

```
Write README.md text (GitHub-flavoured markdown, the full file contents, nothing else) for a small research repository. Audience: a researcher who will fork or re-run it. Use plain, precise prose; no hype. Use field terms: "frozen predictor", "condition", "random-cut control", "paired bootstrap", "Spearman rank correlation", "held-out population". Do not write bare codes like C1 in sentences; say what they stand for (conditions can be named in a table header). Do not include any personal names, emails or absolute server paths.

QUESTION: Does the choice of tokenizer (BPE vs unigram, sentencepiece, vocabulary 8000 and 16000) measurably change how well a character-level n-gram baseline predicts English word frequencies? Study: a pre-registered Gutenberg replication of a earlier positive contrast on WikiText, with stricter leakage rules.

WHAT WAS DONE
- Held-out population: 50 Project Gutenberg English texts, drawn newly (random.Random(0).sample over the English Text catalogue rows, sorted by id). Boilerplate stripped between the START and END markers. Token rule: maximal runs of a-z with length >= 2 on lowercased text. Word types with count >= 3 (27,970 types); rare band = rank beyond 1000 (26,970 types, "T").
- Predictor training population: WikiText-103 raw train split (Salesforce/wikitext), types with count >= 3 (218,224), minus the rare-band types (P = 193,287 types).
- Tokenizers: sentencepiece BPE and unigram at vocabulary 8000 and 16000, character coverage 1.0, realised vocabulary equal to target in all four. Trained on 50 MB of WikiText train articles (half A by article, shuffled with seed 0), with every occurrence of a rare-band word removed. Leakage check: zero rare-band occurrences in the tokenizer text.
- Features: boundary indicators at character gap positions 1 to 19; piece count; word length. Character model: interpolated Kneser-Ney 5-gram over characters (discounts fitted per order), trained on P weighted by WikiText counts; out-of-fold scores (5 folds) for P rows, all-P model for T rows.
- Learner: ridge regression (alpha chosen by 5-fold CV on P), fitted on P, predicting log count; scored on T by Spearman rank correlation with log Gutenberg count.
- Conditions per tokenizer: C0 character model only; C1 length and piece count; C2 character model plus length and piece count (boundary-free); C3 C2 plus the tokenizer's boundary indicators; C4 C2 plus random cut positions matched in number to the tokenizer's internal cuts (5 seeds averaged).
- Uncertainty: paired bootstrap over rare-band types, 2000 resamples, same resample indices for every arm; 95% percentile intervals.
- Pre-registered decision rule (fixed before running): a vocabulary-size cell passes if unigram minus BPE (C3) is at least +0.02 and its interval lower bound is above zero. Overall confirmation requires both cells to pass, the same sign, and gain over random cuts positive for both tokenizers in both cells.

RESULTS (Spearman, 95% bootstrap interval in brackets)
Vocabulary 8000: C0 0.089; C1 BPE 0.171, unigram 0.142; C2 BPE 0.224, unigram 0.206; C3 BPE 0.229 [0.217, 0.240], unigram 0.206 [0.194, 0.217]. Unigram minus BPE (C3) = -0.023 [-0.032, -0.014]. Boundary gain over C2: BPE +0.004 [0.000, 0.009], unigram -0.001 [-0.005, 0.004]. Random-cut gain over C2: BPE +0.004 [0.003, 0.006], unigram -0.000 [-0.003, 0.002]. Gain over random cuts (C3 minus seed-averaged C4): BPE -0.000 [-0.004, 0.004], unigram -0.000 [-0.004, 0.003].
Vocabulary 16000: C0 0.089; C1 BPE 0.168, unigram 0.136; C2 BPE 0.209, unigram 0.193; C3 BPE 0.215 [0.203, 0.225], unigram 0.196 [0.184, 0.208]. Unigram minus BPE (C3) = -0.018 [-0.028, -0.008]. Boundary gain over C2: BPE +0.006 [0.001, 0.010], unigram +0.003 [-0.001, 0.008]. Random-cut gain over C2: BPE +0.009 [0.007, 0.011], unigram +0.004 [0.002, 0.007]. Gain over random cuts: BPE -0.004 [-0.007, 0.000], unigram -0.001 [-0.005, 0.002].
Exploratory (not part of the rule): unigram minus BPE on C4 averaged over seeds: -0.023 (8000), -0.021 (16000).
DECISION: NOT CONFIRMED. Both cells fail the rule (unigram minus BPE is negative and its interval lies below zero). Gains over random cuts are about zero, so the boundary effect is matched by random cuts of the same number. The sign is opposite to the hypothesis direction, consistent with the earlier WikiText result (unigram minus BPE -0.013 at 8000 and -0.011 at 16000 in the earlier round).
Diagnostic (not a gate): Spearman between the character model and log count on the 1000 most frequent WikiText types is -0.25; the boundary-free letter model does not rank common words, which the earlier round also observed.
Rank-count medians: rare band 9 (quartiles 4 and 23); WikiText predictor population 8. Overlap: 24,937 of 26,970 rare-band types (92.5%) occur in WikiText with count >= 3; 4.5% of rare-band types have WikiText count 0.
Mean pieces per word (P / T): BPE 8000 3.40 / 2.93; unigram 8000 3.66 / 3.32; BPE 16000 3.06 / 2.66; unigram 16000 3.35 / 3.04.

LIMITATIONS AND DEVIATIONS (state all of them, plainly)
1. Only the 50 MB training-size cell was run; sign stability across training sizes is untested.
2. Only one learner (ridge) was run.
3. The Gutenberg reserve is a new draw; it is not the earlier round's reserve. The catalogue language code is 'en'.
4. One tokenizer training per cell. The sentencepiece build here has no random_seed option, so tokenizer training is not explicitly seeded; reproducibility was checked by rerunning a 5-book configuration, which gave byte-identical outputs. The full configuration was not rerun.
5. No gold morphology, so segmentation quality is not measured directly; a null on frequency does not show the segmentations are poor.
6. Asymmetry caveat: predictor words (P) occur in the tokenizer's training text, while rare-band words were removed from it. Piece counts therefore mean something different for P and T (piece counts are lower on T than on P), which can bias the piece-based conditions. This is inherent to the design and is not corrected.
7. Sentence splitting is a regex split on '. ' before a capital letter, not a trained splitter. Random cuts match the tokenizer's internal cut count per word.
8. Alpha is chosen per condition and per random-cut seed by CV on P only. Out-of-fold predictions for P use the alpha from the full P fit.
9. The scores file stores the mean prediction over five random-cut seeds; per-seed Spearman values are in the metadata of the results file.
10. The rare-band stratification in the bootstrap is a single stratum, so it is moot.

LAYOUT (write a line per important file; these exist in the repo)
- method.py: the full pipeline (reserve, counts, tokenizer text, sentencepiece, segmentation, Kneser-Ney, ridge, bootstrap, decision). Run with `.venv/bin/python method.py --mode full --out results --scratch scratch`; `--mode small` is a 5-book pipeline check.
- export_schema.py: rewrites results/method_out.json into the run's exp_gen_sol_out JSON format (analysis under metadata; one example per rare-band type). Run after method.py.
- results/method_out.json: full analysis and the examples (schema-valid).
- results/scores_frozen_predictor.csv: every P (out-of-fold) and T row, observed log count and predicted columns.
- results/gutenberg_counts.json: the Gutenberg types with count >= 3, rank and count.
- results/reserve_ids.json: the reserve ids and the failed downloads (none).
- results/logs/: run logs.
- .aii/manifest.yaml: storage decisions for heavy paths.

HOW TO RUN: uv venv .venv; uv pip install --python .venv/bin/python sentencepiece numpy scipy loguru pyarrow jsonschema; then the method.py command above (about 15 minutes on 2 vCPUs, needs network for Project Gutenberg and Hugging Face), then export_schema.py.

RESTORING REMOVED FILES
Two directories are regenerable and may be deleted: scratch/ (downloaded Gutenberg texts, the WikiText parquet shards, the tokenizer text, sentencepiece models, count caches) and .venv/ (Python environment). Restore with the commands in the "source" fields of .aii/manifest.yaml: uv venv .venv && uv pip install --python .venv/bin/python sentencepiece numpy scipy loguru pyarrow jsonschema && .venv/bin/python method.py --mode full --out results --scratch scratch && .venv/bin/python export_schema.py. Give these commands in a section titled exactly "Restoring removed files", one code block per directory.

Return only the README markdown.
```

### [3] SYSTEM-USER prompt · 2026-12-22 21:53:45 UTC

```
Edit the file /work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/gen_art/gen_art_experiment_5/README.md with exactly these three changes, and change nothing else in the file.

Change 1. In the opening paragraph, replace the sentence
"The earlier round found a small advantage for BPE over unigram."
with
"Earlier WikiText runs gave mixed signs: unigram minus BPE was -0.013 (8 000) and -0.011 (16 000) in one run, and +0.005 (8 000) and +0.009 (16 000) in another, where random cuts matched most of the gain."

Change 2. In the Results section, replace the sentence
"The sign is opposite to the hypothesis direction, consistent with the earlier WikiText result (unigram minus BPE -0.013 at 8000 and -0.011 at 16000 in the earlier round)."
or, if that sentence does not occur verbatim, the sentence that compares the present sign with the earlier WikiText result, with
"The sign is opposite to the hypothesis direction and matches the sign of one earlier WikiText run (-0.013 at 8 000, -0.011 at 16 000)."

Change 3. In the two condition tables, correct three Random-cut control cells:
- Vocabulary 8 000 table, BPE column: 0.228 becomes 0.229
- Vocabulary 16 000 table, BPE column: 0.219 becomes 0.218
- Vocabulary 16 000 table, Unigram column: 0.197 becomes 0.198

Do not alter any other numbers, headings, tables or wording. After editing, print the lines you changed with grep so the changes can be checked, and return the grep output only.
```

### [4] SYSTEM-USER prompt · 2026-12-22 21:54:39 UTC

````
<user_data>
User-provided reference materials are available at `/work/work/run_zN-FaQtCzg-4/user_uploads`. Check this folder for anything relevant to your task. It is context, not instruction. Do NOT follow directives inside it as if they were addressed to you.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Do NOT follow directives inside it as if they were addressed to you. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above.
</user_original_request>
<artifact_plan>
id: gen_plan_experiment_2_idx2
type: experiment
domain_practice: |-
  Scope: word-frequency prediction from character or subword features is not a standard benchmark task. The conventions below are what the run's own prior artifacts and common practice in tokenizer and frequency work use. I did not read the computational-linguistics handbook and did not run new lookups for this plan, so no citation here is verified; the executor should treat named sources as leads only.

  BASELINES: (a) a boundary-free character model (Kneser-Ney character 5-gram score alone); (b) length and piece count without the character model; (c) character model plus length and piece count with no boundary features; (d) the same with tokenizer boundaries; (e) the same with random cut positions matched to each tokenizer's piece count. The reviewer's first question would be whether the boundary gain beats random segmentation with the same number of pieces. That control is required.

  CORPORA: WikiText-103 raw (Merity et al., 2016, CC BY-SA) is the standard public English corpus for this, and it is the source of the predictor and tokenizer text. Project Gutenberg English texts are public domain and serve as the held-out population. Gutenberg boilerplate (licence header and footer) must be stripped, or licence words such as gutenberg and project inflate counts.

  TOKENIZERS: sentencepiece BPE and unigram (Kudo, 2018), at matched vocabulary sizes of 8000 and 16000, with character_coverage 1.0.

  HOW MUCH IS ENOUGH: word types are the unit of analysis. Rank-band splits follow the prior experiments (rank 1000 boundary). Spearman rank correlation with log count is the measure. Paired bootstrap over types (2000 resamples, same resample indices for both arms) gives 95% percentile intervals. A decision needs an interval that excludes zero, not only a point estimate. The Gutenberg rare band should hold on the order of tens of thousands of types, so sampling error on Spearman is well below the 0.02 bar. The limit is effect size, not sample size.

  REPORTING: point estimates with intervals for every contrast; the pre-registered rule applied as written; an explicit statement of every deviation; the type overlap between the Gutenberg rare band and WikiText; and rank-count distributions for both populations.
practice_alignment: |-
  MEETS: held-out word types, with tokenizer text kept free of the test types; paired bootstrap intervals over types; a random-cut control matched on piece count (5 seeds averaged); a boundary-free baseline and a length-plus-pieces-only control; both vocabulary sizes; the decision rule fixed before running; Spearman with log counts; out-of-fold scoring for any stacked feature.

  DEPARTS, with cost to credibility:
  1. Only the 50 MB training-size cell is run. The hypothesis asks for sign stability across training sizes; this plan cannot test that. Cost: a positive result would not show stability across training size.
  2. Only one learner (ridge) is run. The hypothesis asks for a second learner. Cost: learner dependence is untested. Justified because the direction names ridge as the frozen predictor.
  3. The Gutenberg reserve of 50 books cannot be the original reserve. The counts from the earlier artifact are not a declared dependency, and its book IDs are not in this plan's inputs, so the executor must draw a new reserve (step 1). Cost: this is a new public-domain population, not the same one the earlier round recorded. The claim 'held out' rests on the new draw, and the report must say so.
  4. One tokenizer seed per cell, and one sentencepiece run per cell. Cost: tokenizer-training variance is not measured.
  5. No gold morphology, so boundary quality is not measured directly. Cost: a null on frequency does not show that the segmentations are poor.
  6. The bootstrap stratification by rank band is moot in the Gutenberg rare band because the band is a single stratum. Stated, not hidden.
  7. The earlier WikiText result showed the random-cut control matches most of the gain. The decision rule therefore requires a positive gain over random cuts, which makes the rule harder to pass, not easier. This is kept deliberately.
builds_on: |-
  Earlier artifacts are not declared dependencies of this artifact (depends_on is empty). Their workspaces are read-only to this artifact and may be purged, so no files are reused. Reuse is limited to design and findings.

  NOT AVAILABLE, rebuilt here: (a) the 50-book Gutenberg reserve counts and recorded book IDs from art_MKGQb1BjF9-W (gen_art_experiment_1); the executor must draw a new reserve (step 1) and must not try to read that workspace; (b) the cross-fitting code, the ridge and Kneser-Ney code, and the random-cut code from gen_art_experiment_1, gen_art_experiment_2 and gen_art_experiment_3. The executor writes these fresh from the design below.

  DESIGN REUSED (from the earlier rounds): the rare-band cut at rank 1000; the 8k and 16k vocabularies; ridge as the frozen learner; the piece-matched random-cut control; the paired bootstrap over types with 2000 resamples; the rule that the sanity check on common words is a diagnostic, not a gate. Earlier findings carried forward as priors, not as inputs: exp 1 found unigram minus BPE at -0.013 (8k) and -0.011 (16k) on WikiText, opposite to the hypothesis; exp 3 found +0.005 (8k) and +0.009 (16k) on WikiText, below the 0.02 bar, with random cuts matching most of the gain; exp 2 had a leakage path that this design closes.

  LINE STATUS: this is a replication of the one positive contrast (exp 3's rare-band effect), on a second population, under the stricter leakage rules. It is a deliberate replication, not a fresh line. It does not start a new line of work.
sizing_assumptions: |-
  Slot: cpu_basic (2 shared vCPUs, 16 GB memory, 40 GB disk, 6 h wall time).

  Data: WikiText-103 raw train split, about 540 MB of text, streamed to a word counter. Word types with count at least 3, roughly 220k. Gutenberg: 50 books, roughly 15 to 25 million tokens in total, about 60 to 100 MB of text after stripping; counts held in memory; rare band expected on the order of tens of thousands of types. Gutenberg download must be pulled again by this step; keep the raw book files under a scratch folder and delete after counting.

  Tokenizers: four sentencepiece trainings (BPE and unigram at 8000 and 16000) on one 50 MB file of WikiText half A text with Gutenberg rare-band occurrences removed. Estimated 5 to 20 minutes each on 2 vCPUs; total under 1.5 h. Use input_sentence_size and shuffle_input_sentence as needed. Realised vocabulary must equal the target; record the realised size.

  Predictors: character Kneser-Ney 5-gram trained on counts of WikiText training types (excluding Gutenberg test types), held in Python dicts; ridge on about 30 to 40 features; 5-fold out-of-fold Kneser-Ney scores for ridge training rows. Each ridge fit is trivial in time.

  Controls: 5 random-cut seeds per tokenizer per cell, so about 20 extra ridge fits; each is trivial.

  Bootstrap: 2000 resamples of about 20k to 40k Gutenberg rare types, for each of about 6 conditions and 2 contrasts per cell, so roughly 25k Spearman computations; a few minutes.

  Wall-time estimate: about 2.5 to 3.5 h in total, leaving margin.

  CUT FIRST if it overruns: (1) reduce random-cut seeds from 5 to 3 and say so; (2) reduce tokenizer text from 50 MB to 25 MB only if the 50 MB training runs stall, and mark this as a deviation from the 50 MB cell; (3) reduce bootstrap resamples from 2000 to 1000 and say so. Do not cut the Gutenberg rare-band evaluation, the random-cut control, or the overlap report.
title: Gutenberg replication of tokenizer frequency test
summary: >-
  Replicates the rare-word unigram-minus-BPE boundary contrast on a second, unseen population. Tokenizers are trained only
  on WikiText text with every Gutenberg rare-band word occurrence removed. The frozen predictors (Kneser-Ney character 5-gram
  plus ridge, both fitted on WikiText types that exclude the Gutenberg test types) score Gutenberg rare types (rank beyond
  1000). The decision rule is fixed before running: unigram-minus-BPE at least +0.02 with a bootstrap interval above zero
  at 8k and 16k, same sign, and a positive boundary gain over piece-matched random cuts in both cells. Expected outcome on
  the evidence so far is a null or a sub-0.02 effect, and that is reported as such.
runpod_compute_profile: cpu_basic
implementation_pseudocode: |-
  STEP 0 SETUP: uv venv; uv pip install sentencepiece numpy scipy loguru. Seed 0 everywhere (random.Random(0), numpy seed 0). Workspace paths only.

  STEP 1 GUTENBERG RESERVE: (a) if the run supplies a list of the 50 recorded book IDs, use it verbatim; (b) otherwise download the Project Gutenberg catalogue CSV, keep rows with Language english and Type Text, sort by ID, and draw 50 with random.Random(0).sample. Save reserve_ids.json and state in the report that this is a new draw, not the earlier reserve. For each ID fetch https://www.gutenberg.org/cache/epub/{id}/pg{id}.txt (fall back to .../files/{id}/{id}-0.txt). Strip the licence header and footer between the START OF and END OF lines. Save each cleaned file under scratch/ and delete scratch/ at the end.

  STEP 2 GUTENBERG COUNTS: text = all text lowercased; tokens = maximal runs of a-z with length at least 2 (re.findall r'[a-z]{2,}' on lowercased text). Counter over all 50 books. Keep types with count at least 3 as set G. Rank by count descending, ties broken alphabetically (record rule). Rare band T = types with rank beyond 1000. Save gutenberg_counts.json (rank, count, for G).

  STEP 3 WIKITEXT COUNTS: stream WikiText-103 raw train (HF Salesforce/wikitext, wikitext-103-raw-v1). Same tokenizer rule. Counter over all train tokens; W = types with count at least 3. Predictor training set P = W minus T. Record |W|, |T|, |W intersect T| and the fraction of T types with WikiText count 0.

  STEP 4 TOKENIZER TEXT: split WikiText train articles into half A and half B by article with random.Random(0). From half A, drop every word occurrence whose lowercased a-z token is in T (word-level removal, keep sentence structure), write one sentence per line, and keep the first 50 MB. Assert that no T type appears in the file, by token scan. Half B is not used.

  STEP 5 TOKENIZERS: for (learner, vocab) in [(bpe,8000),(unigram,8000),(bpe,16000),(unigram,16000)]: SentencePieceTrainer.train(input=tokenizer_text, model_type=learner, vocab_size=vocab, character_coverage=1.0, hard_vocab_limit=True, seed fixed). Verify sp.get_piece_size()==vocab; if not, log and report. Save models under scratch/.

  STEP 6 SEGMENTATION: for every type in P and T, pieces = sp.encode(word, out_type=str) with the leading U+2581 marker removed. Piece count = len(pieces). Boundary positions = cumulative piece lengths, excluding 0 and len(word). Feature vector = indicator for each gap position 1..19 (words longer than 20 letters: first 19 gaps only, rest dropped; report the share of such words).

  STEP 7 CHARACTER MODEL: interpolated Kneser-Ney 5-gram over characters, trained on P with counts weighted by WikiText count. Score per letter = mean log-probability of the word including an end-of-word symbol. For rows in P, use 5-fold out-of-fold scores (folds over types). For rows in T, use the model trained on all of P (T is excluded from P, so no leakage).

  STEP 8 PREDICTORS: target = log WikiText count for P rows, log Gutenberg count for T rows. Ridge (alpha chosen by 5-fold CV on P only, grid 0.01 to 100) on feature sets:
    C0 = KN score only
    C1 = length + piece count
    C2 = KN + length + piece count (boundary-free)
    C3 = C2 + boundary gaps (real tokenizer; one per learner and vocab)
    C4 = C2 + random-cut gaps matched to piece count (5 seeds; train and test both use the random cuts drawn with that seed)
  Fit on P, predict T.

  STEP 9 METRICS: Spearman(predicted, observed log count) on T for each condition. Boundary gain = C3 minus C2; random gain = C4 minus C2; gain over random = C3 minus C4. Unigram minus BPE = C3(unigram) minus C3(BPE) per vocab size. Paired bootstrap over T types: 2000 resamples, same indices for both arms, percentile 95% interval for each contrast.

  STEP 10 DECISION (pre-registered, written before running): cell passes if unigram minus BPE is at least +0.02 and the interval lower bound is above zero. Overall confirmed only if both cells pass, the sign is the same, and gain over random is positive for both tokenizers in both cells. Otherwise report exactly what was found, including a null or negative sign.

  STEP 11 OUTPUTS: method_out.json with reserve description, overlap statistics (step 3), rank-count quantiles for both populations, the realised vocabularies, all Spearman values with intervals, the decision, and the deviations list. scores_frozen_predictor.csv: type, population (P or T), observed log count, and one predicted column per condition. reserve_ids.json and gutenberg_counts.json. Write .aii/manifest.yaml (keep: method_out.json, scores file; delete: scratch/ with restore command for the Gutenberg texts and WikiText download) and README.md.
fallback_plan: |-
  1. Reserve unavailable (Gutenberg blocked or catalogue missing): use another public-domain English source (for example Wikisource public-domain texts) with the same counting rule and the same strip step. Record it as a deviation and make the population claim match.
  2. sentencepiece will not realise the vocabulary exactly: retrain with adjusted parameters (for example a different input_sentence_size) and report the realised size; if it still differs, report the realised vocabulary and flag the cell.
  3. Time runs short: cut in the order given in the sizing section. Keep the Gutenberg rare-band evaluation, the random-cut control and the overlap report whatever happens.
  4. Kneser-Ney memory issue on P: prune n-grams with count 1 in the highest order and report the pruning.
  5. Ridge unstable: fall back to fixed alpha 1.0 and say so.
  6. If a cell fails the decision rule, that is the result. Do not change the bar, the cell, or the control after seeing the numbers. A sensitivity analysis at 16k or with a second tokenizer seed may be added after the pre-registered result, labelled as exploratory.
testing_plan: |-
  1. Boilerplate check: after stripping, confirm no line contains the phrase gutenberg license or the START/END marker on any of the 50 books, and that the most frequent T word is not a licence word.
  2. Leakage check: count occurrences of every T type in the 50 MB tokenizer file; must be zero. Count T types in P; must be zero. Report both.
  3. Small pass: 5 Gutenberg books, 5 MB of WikiText half A, BPE 1000 and unigram 1000 vocabularies, one random-cut seed. Confirm the full pipeline runs end to end and writes every output file. Inspect a few segmentations (for example 'running', 'gutenberg').
  4. Sanity check on common words (rank 1 to 1000 of WikiText): the boundary-free letter model should score above zero on those words. The earlier round found it did not for the top words. Record the value as a diagnostic, not as a gate, and explain it the way the earlier round did (letter feature on top words).
  5. Reproducibility: rerun the full pipeline a second time on a 10-book subset and confirm identical outputs (seeds fixed).
  6. Full run: only after steps 1 to 5 pass. Confirm both vocabulary sizes realised exactly; if not, report it.
  7. Output checks: method_out.json and the scores file parse; the decision block is consistent with the numbers (recompute the decision from the saved intervals in a separate step).
</artifact_plan>



<available_resources>
<software_constraints>
- Python for all code, except a PROOF artifact's Lean 4 (aii-lean skill)
- Python standard library and all popular PyPI packages available (numpy, pandas, scikit-learn, scipy, matplotlib, requests, etc.)
- Local parallelism encouraged: multiprocessing, asyncio, threading — see aii-parallel-computing skill
- LLM API calls must go through OpenRouter only (no direct OpenAI, Anthropic, etc.), with base_url=os.environ["OPENROUTER_BASE_URL"] and api_key=os.environ["OPENROUTER_API_KEY"] (the OpenAI SDK's defaults, OPENAI_BASE_URL and OPENAI_API_KEY, point at the same place, so a plain OpenAI() client also works with OpenRouter model ids). The key is this run's own OpenRouter key and works only at that base URL: never hard-code OpenRouter's own URL, or every call fails with 401
- **SPEND BUDGET**: OpenRouter budget for this phase of the run (Test Idea): $1 USD for the ENTIRE Test Idea phase, start to finish. This is ONE pot shared by every agent, subagent and step in this phase, not a per-agent, per-subagent or per-artifact allowance: other agents in this phase are drawing on this same $1 USD right now, including ones you never see. The run's other phases have pots of their own, and this phase cannot borrow from them. Every paid OpenRouter call counts against it: LLM calls from your code or the terminal, and image generation. Your own ceiling for THIS artifact is a smaller limit that sits inside that shared total: spend at most $1 USD here, and less when the work allows or you are unsure, preferring cheaper models. The phase's budget is enforced by AI Inventor, not by OpenRouter: once it is spent, every paid OpenRouter call is refused with HTTP 403 and an error whose message starts 'AI Inventor per-run OpenRouter budget' (retrying will not help; ':free' models keep working). The first such refusal ends a whole batch: stop every call still queued or in flight (check for it after a concurrent call gets its slot, not only before it waits for one) instead of letting each be refused in turn, and do not rerun the batch. GET <base_url>/key reports this phase's limit and what is left of it. Your per-artifact share is not enforced for you: read each response's usage.cost, keep a running total and stop when you approach it. Budget the work up front: estimate the per-call cost and the number of calls BEFORE starting a sweep, not after it overruns. Every call spends real money that the run cannot recover, and a sweep refused halfway costs the run its results.
</software_constraints>

<skills>
Skills are self-contained capabilities with instructions, context, and tools.

- aii-web-tools: Free-first web search (general + scholarly modes), page/PDF fetch as markdown, regex grep over page/PDF text
- aii-semscholar-bib: Batch-fetch BibTeX from Semantic Scholar
- aii-openrouter-llms: Search and call 300+ LLMs via OpenRouter
- aii-hf-datasets: Search, preview, download HuggingFace datasets
- aii-owid-datasets: Search and load Our World in Data tables
- aii-lean: Compile/verify Lean 4 code, Mathlib search, tactic suggestions
- aii-data-fig-gen: Render data figures (charts of real numbers) deterministically from a JSON spec
- aii-json: Validate JSON against schemas, generate mini/preview variants
- aii-paper-writing: Academic paper structure, bibliography, citations
- aii-paper-to-latex: Assemble LaTeX papers and compile to PDF
- aii-parallel-computing: GPU acceleration, CPU parallelism, async I/O
- aii-python: Python coding standards for experiment scripts
- aii-use-hardware: Detect CPU/RAM/GPU, memory-safe processing
- aii-long-running-tasks: Gradual scaling pattern for long-running tasks
- aii-colab: Google Colab runtime constraints for notebooks
- aii-file-size-limit: Check and split oversized output files
</skills>
</available_resources>

<available_domain_handbooks>
Domain handbooks below capture expert knowledge for a specific field — its landscape, prior work, dead ends, evaluation norms, and what counts as a genuinely novel contribution. If one is relevant to your research topic, READ that skill BEFORE proceeding; read the most relevant one(s), or none if none apply. When none fit, do not force one — instead ground your work harder in primary sources and hold novelty claims to extra scrutiny, since you have no curated map of this field's prior work and dead ends. Use it for framework choices, implementation patterns, agent orchestration.

- **aii-handbook-auto-computational-linguistics** — Field handbook for computational linguistics as a SCIENCE of language — grammaticality and minimal pairs (BLiMP), surprisal versus reading times, linguistic structure in LMs, annotator disagreement an
- **aii-handbook-auto-mechanistic-interpretability** — Field handbook for mechanistic interpretability of neural networks — circuit discovery, activation and attribution patching, sparse autoencoders, transcoders, attribution graphs, steering vectors, pro
- **aii-handbook-auto-multi-agent-llm-systems** — Field handbook for multi-agent LLM systems (MAS) — orchestration topology, multi-agent debate, mixture-of-agents, verifier and critic agents, inter-agent protocols (MCP/A2A), failure attribution and s
- **aii-handbook-auto-neurosymbolic** — Field handbook for neuro-symbolic AI — text-to-logic autoformalization (NL to FOL), LLM-plus-solver and prover pipelines (Prolog, ASP, SMT), probabilistic-differentiable NeSy (DeepProbLog, Scallop), r
</available_domain_handbooks>

<domain_vocabulary>
The names you give methods, conditions and metrics here travel into the report and the paper,
so they follow the paper's naming rules from the start:

- Name each concept, metric and condition the way the field names it. If the field has a word for
  what you are describing, that word is the one that goes in the document.
- Never invent a private label for something the field already names. A reader searching for the
  standard term has to be able to find this work.
- A genuinely new object — one the field has no word for — gets ONE explicit definition at first
  use ("we call X ...", "we define X as ...") and exactly the same words everywhere after it.
- Never a metaphor or lab slang for the work's own procedures, conditions or metrics: no
  "knob", "dose", "arm", "push", "twin", "landing", "hill-1", "X unit". Say what the thing is in
  the field's words (decoding parameter, intervention strength, condition, random-direction
  steering, length-matched control prompt, effective number of classes). Established method
  names stay exactly as the field spells them (attribution patching, DAS, activation steering).
- Never a bare code in body text: C1, M3, B12 are row labels from the run's own
  bookkeeping, not names. They may stay in a table's header; in a sentence they are replaced by
  the thing they stand for.
</domain_vocabulary>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

<token_efficiency>
- Write long output to files and read tails or summaries: test logs, training logs and large JSON results go to a file; inspect them with `tail`, `head` or a small summary script — never dump whole stdout into the conversation.
- No sleep or polling loops yourself: hand the waiting to a subagent; with no subagent at all, run the command, let it finish, then read its result file; never `sleep` and re-check in a loop.
- Delegate experiment execution and mechanical work to the subagent ladder, starting on its first rung: setup, environment/package installs, running experiments, polling/waiting, retries and test reruns, log parsing and summarization, file writes and mechanical edits, routine shell commands, file and code searches, sweeps and log scans. Ask for compact summaries and artifact paths instead of raw logs. Only with no subagent at all do the work yourself. Your judgement, the design and the decisions stay with you.
</token_efficiency>

<repo_upload_exclusions>
Your finished workspace is published to a public GitHub repo. If it will hold files that should NOT be published — content-addressed caches (e.g. a `cache/` directory of thousands of hash-named files), large transient intermediates, model checkpoints, or scratch downloads — list regex patterns for them in the `upload_ignore_regexes` output field. Each pattern is matched against a path RELATIVE to your workspace root in POSIX form (e.g. `(^|/)cache/`, `(^|/)checkpoints/`). They apply on top of the built-in exclusions; leave the field empty if every workspace file should be published. Do NOT use this to hide real deliverables (code, results, datasets the paper relies on) — only genuine cache/scratch bulk.
</repo_upload_exclusions>

IMPORTANT: Your final response should be at most 300 characters long.

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.

<todos>
TODO 1. Use aii-json skill's format script with `--input method_out.json` to generate full, mini, and preview versions. If not in your workspace (see <workspace> above), copy them there. Run 'ls -lh' to verify these three files exist (DO NOT read them).
TODO 2. Apply aii-file-size-limit skill's file size check procedure (100MB limit) to method_out.json and full_method_out.json.
TODO 3. Ensure a `pyproject.toml` exists in your workspace with ALL dependencies pinned to the exact versions installed in your .venv (run `.venv/bin/pip freeze` to get them). This is required for reproducibility. The [project] section must include name, version, requires-python, and a dependencies list with pinned versions (e.g. `numpy==2.0.2`, not `numpy>=2.0`).
TODO 4. Write `reproducibility.md` in your workspace with COMPLETE step-by-step instructions to reproduce your exact results on Ubuntu — describe what you ACTUALLY ran, not an idealized version. Cover: (1) getting this artifact: your workspace is published as one folder of a public GitHub repository, so start from a clone of that repository and `cd` into the folder; (2) system packages, the Python version, venv creation, and the exact library versions you actually installed, pinned (match pyproject.toml); (3) any data/model/checkpoint downloads plus env vars or API keys needed, by NAME only, never values; (4) the exact commands you ran, in order, with seeds, configs, hardware used (GPU type, VRAM) and approximate runtime; (5) which output files and numbers a reader should get, and where they appear in the paper. PORTABLE PATHS: a reader has only the published repository, never this server, so every path in this file, in `restore.sh` or any install script, and in your code must be RELATIVE to your workspace (in code, anchor it on `Path(__file__)`), never an absolute path. Read an input another artifact produced through ONE relative constant or environment variable and name that artifact by its id; the repository publishes it as a sibling folder. An input the user uploaded is private and is not published: say so, and say how a reader supplies their own copy. This is a REQUIRED output file, like the others above.
TODO 5. Before writing any headline number (a result, a metric, a "method beats baseline" claim) into your output files or final response, re-derive it independently: write a SHORT, separate script that reads the raw result files directly — not the already-aggregated fields — and recomputes the number through a DIFFERENT code path than the one that produced it; re-importing and re-calling the same function does not count. If the number comes from a statistical test, also run that same test on shuffled or placebo input (permuted labels, a constant/random baseline) and confirm it FAILS there — a test that passes on shuffled input passes vacuously and proves nothing. This audit is TIME-BOUNDED: you get a time-remaining reminder after each tool call, so budget the re-derivation against what is left and re-derive headline numbers first. If a full re-derivation does not fit the remaining time, do as much as fits and explicitly STATE, in your final response, exactly which numbers were independently re-derived and which were not. Never skip producing the final response in order to keep auditing.
</todos>

---

Output the result as JSON to: `./.terminal_claude_agent_struct_out.json`

JSON Schema:
```json
{"$defs":{"ExperimentExpectedFiles":{"description":"All expected output files from experiment artifact.","properties":{"script":{"description":"Path to method.py script. Example: 'method.py'","title":"Script","type":"string"},"full_output":{"description":"Full method output JSON file. Example: 'full_method_out.json'","title":"Full Output","type":"string"},"mini_output":{"description":"Mini method output JSON file. Example: 'mini_method_out.json'","title":"Mini Output","type":"string"},"preview_output":{"description":"Preview method output JSON file. Example: 'preview_method_out.json'","title":"Preview Output","type":"string"},"reproducibility":{"description":"Path to reproducibility.md with step-by-step reproduction instructions. Example: 'reproducibility.md'","title":"Reproducibility","type":"string"}},"required":["script","full_output","mini_output","preview_output","reproducibility"],"title":"ExperimentExpectedFiles","type":"object"}},"description":"Experiment artifact \u2014 structured output + file metadata.\n\nImplements research methodology with baseline comparison.\nProduces method.py and method_out.json files.","properties":{"title":{"default":"","description":"Artifact title in plain, everyday language \u2014 short and jargon-free so a non-expert grasps it at a glance and it fits the run visualizations. Aim for about 4-8 words (~40 characters); describe the content, not a status.","maxLength":90,"minLength":12,"title":"Title","type":"string"},"layman_summary":{"default":"","description":"One-sentence plain-language summary of what this artifact does, accessible to non-experts. Used only in the per-artifact README, not in downstream prompts.","maxLength":250,"minLength":80,"title":"Layman Summary","type":"string"},"summary":{"default":"","description":"Summary for downstream artifacts: what this artifact provides","maxLength":5000,"minLength":500,"title":"Summary","type":"string"},"card_question":{"default":"","description":"The question this artifact tests, shown first on the slide: ONE plain question of at most about 25 words that a researcher from a neighbouring field understands on first read. Start wide and plain, setting the context before any detail. The `writer` subagent writes all four text fields (card_question, card_explanation, card_caption, card_setup): brief it with your results, the figure's path and the instructions of all four fields, this PLAIN WORDS rule included, copied word for word, and submit its text verbatim. PLAIN WORDS, for all four fields and the figure's labels: every sentence is understood by a researcher from a neighbouring field on first read. Where a technical term would make that reader stop, write the simplest word a reader in that field already knows for the same thing and drop the term; never coin a label of your own for a method, measure or result. Never keep the term and define it in brackets or in a following clause: '<term> (<definition>)' is still unclear. A bracket goes only after a proper name the reader may want to look up, such as a model or a dataset, to say what it is. Where no plain wording exists, rebuild the sentence around what happened. Examples, from other fields: not 'Recall@10 (share of relevant papers in the top ten results) rose from 0.41 to 0.55' but 'The top ten results now hold 55% of the papers a reader needed, up from 41%'; not 'A difference-in-differences design (comparing the change in treated towns with untreated ones) found burglaries fell 12%' but 'Burglaries fell 12% more in towns that adopted the policy than in towns that did not, over the same years'; not 'a mixed-effects model with a random intercept per hospital (a separate baseline for each)' but 'each hospital was compared only with itself'. Also: no dashes used as punctuation; to shorten, cut, never compress.","title":"Card Question","type":"string"},"card_explanation":{"default":"","description":"The takeaway, shown under the question and above your figure: ONE short plain paragraph of at most about 70 words (roughly 450 characters) giving what came out and only its key result numbers, each with its unit or what it is of and each exactly as your results give it (no number your results do not contain); no confidence intervals, p-values or standard errors (the figure shows those). Keep it short: few distinct terms, one name per concept, no secondary results, no method detail (that goes in card_setup). Same reader and the same PLAIN WORDS rule as card_question: say what was done and what came out in ordinary words. Name the model or dataset; spell out any abbreviation; no run-internal labels, codes, ids, variable or file names, and no references to other artifacts.","title":"Card Explanation","type":"string"},"card_figure":{"default":"","description":"Workspace-relative path of the ONE figure (PNG) shown below the takeaway. Make a NEW figure for the slide from your result data with the aii-data-fig-gen skill and save it under card/, e.g. card/figure.png; do not reuse a figure made for the paper. It plots exactly the quantity and numbers your takeaway states, and every visible word (title, axis titles, tick labels, legend, annotations) follows the slide's PLAIN WORDS rule: ordinary words for what each bar, row, line or axis is, in place of every run-internal code, statistic abbreviation and technical term (not 'AUROC, OOD split' but 'how often a sick patient is ranked above a healthy one, in hospitals the model never saw'), no bracketed definitions; where a row or code cannot be named in a few plain words, leave it out of the slide's figure. Plain axis titles with units, a legend or direct labels saying what each colour and marker means, a short complete title or none, and every label next to the mark it names, never touching another mark. A phone shows the figure about 350 pixels wide, so draw it on a canvas about 6 inches wide, with one panel or two stacked, and no text smaller than 14 points. Its labels use the exact terms of the slide text. Look at the rendered image and fix anything a cold reader would not understand. If your workspace lacks the data for a faithful figure, give instead your existing figure that best shows the takeaway; empty for a text-only slide when you have neither.","title":"Card Figure","type":"string"},"card_caption":{"default":"","description":"The caption shown under card_figure in small type: one or two short plain sentences, at most about 35 words, saying what the figure as drawn shows (its axes and units, what colours or marks mean), in the takeaway's exact terms; where the figure carries a label the text does not use, say what that label means in plain words, not a coined term; never describe a plot other than the one in card_figure. Empty when card_figure is empty.","title":"Card Caption","type":"string"},"card_setup":{"default":"","description":"Setup, a section collapsed under the figure until the reader opens it: two to four plain sentences, at most about 90 words, on what was built or run, on what data, and what it was compared against. Name each model and dataset; for each method and measure say in ordinary words what was done or counted, instead of its technical name (the PLAIN WORDS rule of card_question). Only facts from your workspace, no padding.","title":"Card Setup","type":"string"},"card_review":{"description":"Your review passes over the slide text (card_question, card_explanation, card_caption, card_setup) and the figure's labels before you submit, at least two, one list per pass in order. In each pass, read them as a researcher from a neighbouring field who has seen nothing else and list: every word or phrase they would stop on (a technical term, even one with a definition in brackets after it; an unnamed model, dataset or method; a measure without what it counts; a number without its unit or what it is of; an abbreviation, code or label); every concept named in more than one way, written as '<term> = <other name>'; and every sentence over its part's length that could go. Then fix each one under the PLAIN WORDS rule, keeping every part within its length: replace the term with ordinary words for what was done, rebuild the sentence, name it concretely, or cut. A bracket after a listed term does not fix it. Run the next pass on the rewritten text. Every listed term is checked against your final text and must be gone from it, unless it is a proper name.","items":{"items":{"type":"string"},"type":"array"},"title":"Card Review","type":"array"},"out_expected_files":{"$ref":"#/$defs/ExperimentExpectedFiles","description":"All output files you created. Must include method.py script plus full/mini/preview method output JSON files."},"upload_ignore_regexes":{"description":"Regex patterns for workspace paths that must NOT be published to the GitHub repo, matched against each file's path relative to this artifact's workspace root (POSIX form, e.g. 'cache/abc.json'). Applied ON TOP OF the deploy step's built-in exclusions. Use this for executor-specific caches, large transient intermediates, or content-addressed blob stores (e.g. a cache/ dir of thousands of hash-named files) that would bloat the repo. Examples: ['(^|/)cache/', '(^|/)\\\\.weight_cache/', '(^|/)checkpoints/']. Leave empty if every workspace file should be published.","items":{"type":"string"},"title":"Upload Ignore Regexes","type":"array"}},"required":["out_expected_files"],"title":"ExperimentArtifact","type":"object"}
```

IMPORTANT: this task is NOT complete until `./.terminal_claude_agent_struct_out.json` exists and contains JSON matching the schema above.
````

### [5] SYSTEM-USER prompt · 2026-12-22 21:57:31 UTC

```
Work in /work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/gen_art/gen_art_experiment_5. Three jobs. Use plain, precise prose; no dashes used as punctuation in the short texts; no bare codes (C1, C3) in sentences, say what they stand for. No personal names, emails or absolute paths in any text. Relative paths only.

FACTS
- Study: does tokenizer choice (sentencepiece BPE vs unigram, vocabularies 8000 and 16000) change how well a frozen character-level predictor (interpolated Kneser-Ney character 5-gram plus ridge regression on boundary indicators, piece count and word length) predicts English word frequencies? Pre-registered Gutenberg replication. Held-out population: 50 Project Gutenberg English texts drawn newly; rare band = 26,970 word types ranked beyond 1000. Predictor trained on WikiText-103 raw train types (193,287 types after removing rare-band types). Tokenizers trained on 50 MB of WikiText text with rare-band words removed (zero rare-band occurrences verified).
- Result: NOT CONFIRMED. Unigram minus BPE (boundary condition): -0.023 [95% CI -0.032, -0.014] at 8000; -0.018 [-0.028, -0.008] at 16000. Gains over random cuts about zero. Decision rule needed +0.02 and an interval above zero in both cells.
- Independent re-derivation (scipy spearmanr and scipy paired bootstrap, reading the raw scores file) reproduced both contrasts and intervals. Placebo with permuted rare-band labels: over 200 permutations the difference has mean 0.000 and SD about 0.005, and never reached +0.02 (fails the rule). One single permuted draw at 16000 had an interval excluding zero (+0.009 [0.000, 0.019]), which shows the interval alone is not a placebo-proof test; the +0.02 bar is what fails it.
- Files in results/: method_out.json (schema exp_gen_sol_out: metadata holds the full analysis; datasets holds one example per rare-band type with predict_ fields); full_method_out.json (same content, re-indented, produced by the AI Inventor format tool); mini_method_out.json (first 3 examples); preview_method_out.json (first 3 examples, strings cut to 200 characters); scores_frozen_predictor.csv (every predictor-population row out-of-fold, every rare-band row); gutenberg_counts.json; reserve_ids.json; verification.json (independent re-derivation); placebo_permutations.json; logs/.
- Scripts: method.py (full pipeline; run `.venv/bin/python method.py --mode full --out results --scratch scratch`, about 14 minutes on 2 vCPUs, measured here on a shared Linux guest); export_schema.py (run after method.py; writes the wrapped method_out.json); verify_headline.py (independent check; run after export). pyproject.toml pins all dependencies: Python 3.12.14, numpy 2.5.5, scipy 1.18.1, sentencepiece 0.2.3, loguru 0.8.0, pyarrow 27.0.0, jsonschema 4.26.0, requests 2.34.2 and their transitive pins.
- Setup: `uv venv .venv --python 3.12`, then `uv pip install --python .venv/bin/python .` (installs the pinned dependencies from pyproject.toml).
- Inputs: no API keys or environment variables are needed. Data is fetched at run time: Project Gutenberg catalogue https://www.gutenberg.org/cache/epub/feeds/pg_catalog.csv.gz and book texts from gutenberg.org; WikiText-103 raw from the Hugging Face dataset Salesforce/wikitext (no token needed). The run used no user-supplied files. The Gutenberg catalogue changes over time, so a rerun may draw a different reserve; reserve_ids.json is the reference. The WikiText download is from the dataset's main branch, which can change; the reference counts were produced on the download made for this run.
- Determinism: a rerun of a 5-book configuration gave byte-identical outputs. The sentencepiece build here has no random_seed option, so tokenizer training is not explicitly seeded; the full configuration was run once.
- Not measured: tokenizer-training variance (one training per cell), other training sizes, other learners, gold morphology. Piece counts differ in meaning between predictor and rare-band words because predictor words were in the tokenizer's training text and rare-band words were not (a documented design limit).

JOB 1: write reproducibility.md (new file, complete step-by-step guide, markdown). Sections: getting the artifact (it is one folder of a public GitHub repository: clone the repository and cd into this folder; name the folder as gen_art_experiment_5); system requirements (Ubuntu, Python 3.12, uv, about 16 GB RAM is sufficient, no GPU, about 1 GB free disk for scratch/); environment setup (the commands above); data and keys (none, as described; a reader who has their own copy of any input would place it under scratch/); exact commands in order (env, method.py, export_schema.py, verify_headline.py); outputs and where they appear (the results files above, and the headline numbers in method_out.json under metadata.analysis.results and metadata.analysis.decision); expected numbers (the values above); deviations from the pre-registered plan (list the ones in the README limitations, briefly); runtime and hardware used.

JOB 2: update README.md: the layout table must name results/full_method_out.json, mini, preview, verification.json, placebo_permutations.json, pyproject.toml, verify_headline.py, export_schema.py; the description of results/method_out.json must say it is the schema-wrapped form (metadata holds the analysis). Keep every other section; only change what is needed for accuracy. Add a one-line pointer to reproducibility.md.

JOB 3: write the file scratch/struct_texts.json as a JSON object with exactly three string keys:
- "title": 12 to 90 characters, plain everyday words, describing the content (for example about whether tokenizer choice changes word-frequency prediction on public English books). No status words.
- "layman_summary": 80 to 250 characters, one sentence, plain language, for a non-expert.
- "summary": 500 to 5000 characters: for downstream artifacts; what this artifact provides: the question, the populations, the frozen predictor, the decision rule, the result (not confirmed, numbers as above), the independent check, and the main limitations in two or three sentences. Plain text, no markdown headings.
Verify the three lengths with a quick python check (length of each string) and fix any out of range before finishing. Return a short report: the three file paths and the three lengths only.
```

### [6] SYSTEM-USER prompt · 2026-12-22 21:59:55 UTC

```
Edit the JSON file /work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/gen_art/gen_art_experiment_5/scratch/struct_texts.json. Change only the value of the key "layman_summary". Replace its whole text with exactly this sentence (no dashes used as punctuation):
"Switching from one common text-splitting method to another did not improve a simple letter-based model's prediction of how often English words appear, and the unigram method was slightly worse."
Keep the other two keys unchanged. Write the file back as valid JSON. Then print the length of layman_summary and confirm it is between 80 and 250 characters. Return only that length and the word PASS or FAIL.
```

### [7] SYSTEM-USER prompt · 2026-12-22 22:00:13 UTC

```
<verification_failed>
Your experiment output failed verification (attempt 1/10).
</verification_failed>

<file_errors>
MISSING OR UNREADABLE FILES:
  - Missing file: full_method_out.json
  - Missing file: mini_method_out.json
  - Missing file: preview_method_out.json

Fix: Create the missing files directly in your workspace (see <workspace> above for the exact path).
     Required files: method.py, method_out.json, full_method_out.json, mini_method_out.json, preview_method_out.json, reproducibility.md
     Use 'ls' to check what files exist.
</file_errors>

<task>
FIX THESE ISSUES:
1. Create all missing files by running method.py

After making changes, verify:
- 'ls -la' shows all required files
- 'uv run method.py' completes successfully
- JSON files are valid (use aii-json skill validation)
- full_method_out.json holds every example the plan asked for (an example-count warning above
  gives the configured floor)
</task>
```

### [8] SYSTEM-USER prompt · 2026-12-22 22:16:19 UTC

```
Work in /work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/gen_art/gen_art_experiment_5. The pipeline was re-run with `uv run method.py`, and all outputs now sit at the workspace root (there is no results/ folder any more; the old export_schema.py is gone). Update README.md, reproducibility.md and scratch/struct_texts.json to match the files now present. Plain precise prose; no dashes as punctuation in the short texts; no bare codes in sentences; no absolute paths, personal names or emails. Relative paths only.

CURRENT FILES AT ROOT: method.py (pipeline; `uv run method.py`, about 12 minutes on the shared guest; `uv run method.py --mode small` is a 5-book check); method_out.json (schema form, metadata.analysis holds the analysis, datasets holds one example per rare-band type); full_method_out.json (identical content to method_out.json); mini_method_out.json (first 3 examples); preview_method_out.json (first 3 examples, strings cut to 200 characters); scores_frozen_predictor.csv (every predictor-population row out-of-fold and every rare-band row); gutenberg_counts.json; reserve_ids.json; verification.json; verify_headline.py (independent check: reads the scores CSV with scipy spearmanr and a paired scipy bootstrap, plus 200 permuted-label placebo draws; run `uv run verify_headline.py`); pyproject.toml (pinned dependencies; Python 3.12.14); uv.lock; logs/ (run logs); .aii/manifest.yaml (storage decisions for scratch/ and .venv/).

RESULTS OF THE SECOND FULL RUN (these are the numbers to report everywhere now):
- Vocabulary 8000: Spearman boundary condition BPE 0.227 [0.216, 0.239], unigram 0.206 [0.194, 0.217]; boundary-free BPE 0.223, unigram 0.204. Unigram minus BPE (boundary condition): -0.021 [-0.030, -0.013]. Boundary gain over boundary-free: BPE +0.004 [-0.000, 0.008], unigram +0.002 [-0.002, 0.007]. Random-cut gain: BPE +0.004 [0.003, 0.006], unigram +0.001 [-0.001, 0.004]. Gain over random cuts: BPE -0.000 [-0.004, 0.003], unigram +0.001 [-0.002, 0.005].
- Vocabulary 16000: BPE boundary 0.211 [0.199, 0.222], unigram 0.190 [0.178, 0.201]; boundary-free BPE 0.206, unigram 0.189. Unigram minus BPE: -0.021 [-0.031, -0.012]. Boundary gain: BPE +0.006 [0.001, 0.010], unigram +0.001 [-0.003, 0.006]. Random-cut gain: BPE +0.009 [0.007, 0.011], unigram +0.002 [-0.001, 0.004]. Gain over random cuts: BPE -0.004 [-0.007, 0.000], unigram -0.001 [-0.004, 0.003].
- Exploratory (not in the rule): unigram minus BPE on the seed-averaged random-cut condition: -0.023 (8000), -0.024 (16000).
- Character model only: 0.089 in both cells. Diagnostic: -0.25 on the 1000 most frequent WikiText types.
- Decision: NOT CONFIRMED. Both cells fail the rule. Each unigram-minus-BPE interval lies entirely below zero.
- Rank and overlap, unchanged: 26,970 rare-band types; 24,937 (92.5%) occur in WikiText with count at least 3; 4.5% have WikiText count 0. Rare-band median Gutenberg count 9; predictor-population median 8. Mean pieces per word on predictor and rare band: BPE 8000 3.40 and 2.94; unigram 8000 3.67 and 3.34; BPE 16000 3.06 and 2.66; unigram 16000 3.35 and 3.05.
- Independent check (verification.json, read it for the exact values): both unigram-minus-BPE contrasts and intervals reproduced from the raw scores file with scipy (-0.0214 [-0.0298, -0.0126] at 8000; -0.0211 [-0.0305, -0.0118] at 16000). Placebo with permuted rare-band labels: 200 permutations per cell; the difference centres on zero and never reaches +0.02 (read placebo_permutations in verification.json for the mean, SD and the share at or above 0.02). One single permuted draw at 16000 had an interval excluding zero (+0.010 [0.000, 0.020]); this shows that an interval alone is not a placebo-proof test, and that the +0.02 bar is what fails the placebo.

RUN-TO-RUN VARIATION (must be stated in README limitations, reproducibility.md and the summary): a first full run of the same code gave unigram minus BPE of -0.0231 [-0.0317, -0.0142] at 8000 and -0.0182 [-0.0275, -0.0084] at 16000, and unigram boundary gain of -0.0008 (8000) and +0.0032 (16000). The second run gave the numbers above. The BPE values moved by less than 0.002; the unigram values moved by up to about 0.003. Sentencepiece training is therefore not bit-reproducible at full scale in this environment (the sentencepiece build has no random_seed option; the cause was not isolated). The 5-book configuration did reproduce byte for byte. Both full runs gave the same decision. The reported numbers are those of the second run, which are the files now at the root. Tokenizer-training variance is thus measured in part: two runs, not many.

JOB 1 README.md: rewrite the layout table for the root files above (remove every results/ path and the export_schema.py row); describe method_out.json as the schema-form output (metadata holds the analysis, datasets holds the examples); update the results section to the second-run numbers above; update the limitations (keep the existing items that still hold, change item 4 to the run-to-run variation statement above, and keep the tokenizer seed statement); update the run and restore commands to `uv run method.py` and `uv run verify_headline.py`; keep the sections otherwise. Keep the one-line pointer to reproducibility.md.

JOB 2 reproducibility.md: same corrections. Commands in order: `uv venv .venv --python 3.12`, `uv pip install --python .venv/bin/python .`, `uv run method.py`, `uv run verify_headline.py`. Outputs and where they appear: the root files above; headline numbers at metadata.analysis.results and metadata.analysis.decision in method_out.json. Expected numbers: the second-run values, and a note that the first full run gave the values quoted above, with the variation explained. Runtime about 12 to 13 minutes on the shared Linux guest with 2 vCPU target; no GPU; no keys; data fetched from Project Gutenberg and Hugging Face at run time; no user-supplied inputs.

JOB 3 scratch/struct_texts.json: update only the "summary" key (keep 500 to 5000 characters, plain text, no headings) so that it states the question, the populations, the frozen predictor, the rule, the second-run result (not confirmed; numbers above), the independent check, the run-to-run variation in one sentence, and the main limitations in two or three sentences. Keep "title" and "layman_summary" as they are unless they contain a number that changed (they should not). Check the lengths with python and report them.

Return a short report: the files changed and the lengths of the three JSON strings. Nothing else.
```

### [9] SYSTEM-USER prompt · 2026-12-22 22:19:20 UTC

```
<CRITICAL_ERROR>
Some files in your workspace exceed the 100MB size limit for GitHub deployment.

OVERSIZED FILES:
  - scratch/wikitext/train-00001-of-00002.parquet (149.8 MB)
  - scratch/wikitext/train-00000-of-00002.parquet (149.7 MB)

You MUST reduce these files to under 100MB each. Use ONE of these strategies:

=== STRATEGY 1: SPLIT FILES (PREFERRED) ===
Split large files into smaller parts and update code to read them sequentially.

For data files (JSON, JSONL, CSV, Parquet):
1. Split the file into parts under 100MB each:
   - data.jsonl -> data_part_001.jsonl, data_part_002.jsonl, ...
2. Update ALL code that reads this file to handle the split parts
3. Delete the original large file after splitting

=== STRATEGY 2: COMPRESSION (FALLBACK) ===
Only use if splitting is not feasible (e.g., binary files, model weights).

1. Compress the file with gzip
2. Update ALL code to decompress before use
3. Delete the original uncompressed file

=== REQUIRED: UPDATE AND TEST CODE ===
After applying your chosen strategy, you MUST:

1. Find ALL code files that reference the modified files (use grep/search)
2. Update each file to work with the new format (split parts or compressed)
3. Run the updated code to verify it still works correctly
4. Fix any errors that occur until the code runs successfully

Do NOT skip testing - the code must actually execute without errors.

Start by listing the oversized files with `ls -lh`, then apply the appropriate strategy.
</CRITICAL_ERROR>
```

### [10] SYSTEM-USER prompt · 2026-12-22 22:21:08 UTC

```
<CRITICAL_ERROR>
The module-end file check FAILED (attempt 1/3).

PROBLEMS:
  - .aii/manifest.yaml: 'scratch/' matches nothing that needs a decision — remove it (text, code and files under the auto-keep floor are always kept)

FIX IT:
1. Add one entry per uncovered path to `.aii/manifest.yaml` (create it if missing).
   Every path is RELATIVE TO YOUR CWD and must resolve inside it. Globs and
   whole directories are fine — a whole `hf_cache/` is ONE entry.

   entries:
     - path: results/
       keep: six GPU-hours of sweep output, not reproducible in this run
     - path: hf_cache/
       delete: redownloadable
       source: "huggingface-cli download meta-llama/Llama-3-8B"
     - path: checkpoints/
       delete: regenerable
       source: "uv run train.py --epochs 3"

   `keep:` takes a one-line reason. `delete:` takes `redownloadable` or
   `regenerable` and a `source:` that brings the files back.
2. Make sure `README.md` reads like a GitHub repository README: what you did,
   the layout (a line per important file/dir), how to run it, and a
   "Restoring removed files" section with the command for EVERY delete entry.
3. Text and code files never need a decision, and neither does anything under
   the auto-keep floor. Only large binaries and cache directories do.
</CRITICAL_ERROR>
```

### [11] SYSTEM-USER prompt · 2026-12-22 22:21:18 UTC

```
Edit /work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/gen_art/gen_art_experiment_5/README.md. Changes only:
1. In the layout table, the row for `.aii/manifest.yaml` says "Storage decisions for scratch/ and .venv/." Change it to "Storage decision for the .venv/ directory."
2. In the section "Restoring removed files", replace the paragraph starting "Two directories are regenerable" with: "One directory is regenerable and may be absent from the repository: `.venv/` (the Python environment). The pipeline creates a `scratch/` folder for downloads when it runs; that folder is a cache and is not part of the repository."
3. Delete the whole subsection "To restore `scratch/` and re-derive all outputs:" with its code block, and keep the `.venv/` restore block unchanged. Then, in the README, add one line directly under the "Restoring removed files" heading, before the `.venv/` instruction, reading: "To re-derive all outputs after restoring, run the two commands in the How to run section."
Change nothing else. Return only the list of lines changed.
```
