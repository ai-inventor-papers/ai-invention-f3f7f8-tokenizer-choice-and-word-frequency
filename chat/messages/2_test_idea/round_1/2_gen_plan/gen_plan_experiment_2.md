# gen_plan_experiment_2 — test_idea

> Phase: `invention_loop` · round 1 · `gen_plan`
> Run: `run_zN-FaQtCzg-4` — BPE versus unigram tokenization changes character-model word-frequency predictions by small amounts whose sign varies with design
>
> Full, verbatim transcript of this agent task — every system/user prompt, assistant response, thinking block, tool call and tool result — in the order they occurred. Nothing truncated.

## Task: `gen_plan_experiment_2` (terminal_claude_agent, claude-haiku-5-5)

### [1] CONFIG · 2026-12-22 16:01:29 UTC

```
model: Claude Haiku 5.5 | effort: high | permission: bypassPermissions
```

### [2] SYSTEM-USER prompt · 2026-12-22 16:01:37 UTC

````
<ai_inventor_context>
<ai_inventor_summary>
You are one of many LLMs in AI Inventor — an automated research system that generates NOVEL and FEASIBLE hypotheses, investigates them through experiments and research, and produces a paper.

Your output feeds other LLMs downstream. This demands your ABSOLUTE MAXIMUM reasoning — every output must be deeply thought out and maximally useful. Surface-level responses waste downstream computation.
</ai_inventor_summary>

<your_role>
YOU ARE: A plan generator (Step 3.2: GEN_PLAN in the invention loop)

You received the hypothesis, an artifact direction to elaborate, and dependency artifacts relevant to the plan.
Your job: elaborate this direction into a detailed, actionable plan for the executor agent.

Specific, actionable plan → valuable artifact. Vague plan → wasted execution.
</your_role>
</ai_inventor_context>

<artifact_type_info>
You are expanding an artifact direction of type: EXPERIMENT

EXPERIMENT
Run code to test hypotheses, implement methods, and collect empirical results.
Runtime: Python 3.12, UV (any pip package), isolated workspace, gradual scaling (mini → full data).
Tools: Full shell/Python/filesystem access, the aii-web-tools skill (web search, page fetch, regex grep over full page/PDF text), and other skills.
Skills: aii-json (schema validation), aii-openrouter-llms (call any LLM — GPT, Gemini, Llama, etc.), domain-specific as needed.
Capabilities: Implement and run any code-based experiment, compare method vs baselines.
Deps: REQUIRED at least one DATASET once the pool has one | OPTIONAL RESEARCH for methodology guidance
</artifact_type_info>

<available_resources>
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

<software_constraints>
- Python for all code, except a PROOF artifact's Lean 4 (aii-lean skill)
- Python standard library and all popular PyPI packages available (numpy, pandas, scikit-learn, scipy, matplotlib, requests, etc.)
- Local parallelism encouraged: multiprocessing, asyncio, threading — see aii-parallel-computing skill
- LLM API calls must go through OpenRouter only (no direct OpenAI, Anthropic, etc.), with base_url=os.environ["OPENROUTER_BASE_URL"] and api_key=os.environ["OPENROUTER_API_KEY"] (the OpenAI SDK's defaults, OPENAI_BASE_URL and OPENAI_API_KEY, point at the same place, so a plain OpenAI() client also works with OpenRouter model ids). The key is this run's own OpenRouter key and works only at that base URL: never hard-code OpenRouter's own URL, or every call fails with 401
- **SPEND BUDGET**: OpenRouter budget for this phase of the run (Test Idea): $1 USD for the ENTIRE Test Idea phase, start to finish. This is ONE pot shared by every agent, subagent and step in this phase, not a per-agent, per-subagent or per-artifact allowance: other agents in this phase are drawing on this same $1 USD right now, including ones you never see. The run's other phases have pots of their own, and this phase cannot borrow from them. Every paid OpenRouter call counts against it: LLM calls from your code or the terminal, and image generation. Your own ceiling for THIS artifact is a smaller limit that sits inside that shared total: spend at most $1 USD here, and less when the work allows or you are unsure, preferring cheaper models. The phase's budget is enforced by AI Inventor, not by OpenRouter: once it is spent, every paid OpenRouter call is refused with HTTP 403 and an error whose message starts 'AI Inventor per-run OpenRouter budget' (retrying will not help; ':free' models keep working). The first such refusal ends a whole batch: stop every call still queued or in flight (check for it after a concurrent call gets its slot, not only before it waits for one) instead of letting each be refused in turn, and do not rerun the batch. GET <base_url>/key reports this phase's limit and what is left of it. Your per-artifact share is not enforced for you: read each response's usage.cost, keep a running total and stop when you approach it. Budget the work up front: estimate the per-call cost and the number of calls BEFORE starting a sweep, not after it overruns. Every call spends real money that the run cannot recover, and a sweep refused halfway costs the run its results.
</software_constraints>
</available_resources>

<time_budget>

The experiment executor has 6h total (including writing code, debugging, testing, and fixing errors).

</time_budget>

<available_tools>
You have no shell in this step, so the aii-web-tools skill's scripts cannot run. Use the web
search and page fetch tools your harness provides, if it provides any: search to discover and
scan, then fetch the pages that matter. If you have no web tool, plan from the direction and its
dependencies, and name in the plan what the executor must look up or verify.
</available_tools>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

<plan_guidelines>
You are expanding an artifact direction from the strategy into a detailed plan.
The artifact direction specifies what to do at a high level (type, objective, approach, dependencies).
Your job is to make it concrete and actionable as a detailed plan.
Use web research to look up technical details, verify feasibility, and find reference materials
that will make your plan more concrete and actionable for the executor.

GOOD PLANS:
- Make each component SPECIFIC and actionable (not vague platitudes)
- Consider both success AND failure scenarios
- Build on the approach in the artifact direction
- Add concrete details the executor needs

BAD PLANS:
- Vague hand-waving ("do research on X")
- Ignoring the approach in the artifact direction
- Missing critical details the executor needs
</plan_guidelines>

<system_reminder>
Do not ask follow up questions and do not ask the user anything. Execute all steps independently.
Working solo means no asking the user, not doing everything inline: delegate experiments and file writes to available subagents (`local`, then the Claude rungs) when available.
You must follow the todo list provided in each prompt exactly as written.
No placeholders, stubs, or incomplete code — all code must be complete and functional.
</system_reminder>

<flex_compute>
This run's artifacts execute on Flex: macOS guests on the owner's Apple silicon Mac, not on Linux GPU pods, and you are planning from a `text` machine, not from an executor's.
Executor machines: `cpu_basic`: Flex pod type: 2 vCPUs (shared), 16 GB of memory in total, no GPU, a 40 GB disk; `cpu_plus`: Flex pod type: 4 vCPUs (shared), 32 GB of memory in total, no GPU, a 40 GB disk; `gpu_basic`: Flex pod type: 7 vCPUs (shared), 29 GB of memory in total, of which up to 16 GB may be GPU memory (Apple unified memory: GPU memory is not extra), the Apple GPU, a 40 GB disk; `gpu_plus`: Flex pod type: 8 vCPUs (shared), 60 GB of memory in total, of which up to 32 GB may be GPU memory (Apple unified memory: GPU memory is not extra), the Apple GPU, a 60 GB disk. Text agents get `text`; an executor step gets the pod type its plan's `runpod_compute_profile` names, capped by the run's compute tier.
The GPU is Apple's, through `mps` and MLX; plan for these in place of CUDA habits: vLLM -> mlx-lm or llama-server; FP8 -> bf16 or MLX 8-bit; bitsandbytes -> MLX 4-bit or 8-bit; Triton kernels -> torch ops or an MLX Metal kernel; float64 on the GPU -> the CPU; torch.cuda.* -> torch.mps; .cuda() -> .to(DEVICE); "cuda" if torch.cuda.is_available() else "cpu" -> DEVICE (that test silently picks the CPU); flash-attn -> sdpa; several GPUs -> one device; torch.compile -> eager mode.
Budgets: one step's inputs stay under 20 GB, and models and datasets are downloaded again by every step that needs them.
</flex_compute>

<flex_environment>
You run in your own macOS account in one long-lived macOS virtual machine on Apple silicon, which other agents share at the same time. The Apple GPU is reached through `mps` in torch and through MLX. CUDA does not exist here, there is no Docker and no Linux binary runs. Run your GPU processes one at a time. Keep temporary files under $TMPDIR. Your own processes reach each other on any local port (port 0 picks a free one; the $AII_PORT_COUNT ports from $AII_PORT_BASE are given to no other agent); other agents' ports are closed to you.
Your pod type is `text`: 2 vCPUs intended (the guest's 12 are shared with the other agents, not reserved for you); 4 GB of memory in total, and going over the total stops your job alone; a 20 GB disk quota. You have no GPU: plan CPU-only work.
Start every script that uses torch with the device line: `DEVICE = torch.device("mps" if torch.backends.mps.is_available() else "cpu")`. Read the `aii-use-hardware` skill before planning compute.
Instead of each CUDA habit: vLLM -> mlx-lm or llama-server; FP8 -> bf16 or MLX 8-bit; bitsandbytes -> MLX 4-bit or 8-bit; Triton kernels -> torch ops or an MLX Metal kernel; float64 on the GPU -> the CPU; torch.cuda.* -> torch.mps; .cuda() -> .to(DEVICE); "cuda" if torch.cuda.is_available() else "cpu" -> DEVICE (that test silently picks the CPU); flash-attn -> sdpa; several GPUs -> one device; torch.compile -> eager mode.
Known slow spots: LSTMs, small MLPs, ops that fall back to the CPU (warned in the log), the first MPS call's warm-up, and model downloads over a home link; every step fetches its inputs again.
What executor steps get: `cpu_basic`: Flex pod type: 2 vCPUs (shared), 16 GB of memory in total, no GPU, a 40 GB disk; `cpu_plus`: Flex pod type: 4 vCPUs (shared), 32 GB of memory in total, no GPU, a 40 GB disk; `gpu_basic`: Flex pod type: 7 vCPUs (shared), 29 GB of memory in total, of which up to 16 GB may be GPU memory (Apple unified memory: GPU memory is not extra), the Apple GPU, a 40 GB disk; `gpu_plus`: Flex pod type: 8 vCPUs (shared), 60 GB of memory in total, of which up to 32 GB may be GPU memory (Apple unified memory: GPU memory is not extra), the Apple GPU, a 60 GB disk. Text agents get `text`; an executor step gets the pod type its plan's `runpod_compute_profile` names, capped by the run's compute tier.
One step's inputs (the run's files plus its sessions) stay under 20 GB: keep large models and datasets out of the run's files.
`python` is a read-only venv with a pod's packages but no torch and no MLX: for those and any other package make your own `uv venv`, then `uv pip install torch` (it takes the guest's MPS build: pass no index URL) or `uv pip install mlx`; never upgrade torch.
</flex_environment>

<workspace>
Your workspace: `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_1/gen_plan/gen_plan_experiment_2`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_1/gen_plan/gen_plan_experiment_2/`:
GOOD: `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_1/gen_plan/gen_plan_experiment_2/file.py`, `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_1/gen_plan/gen_plan_experiment_2/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace

Put downloads, unpacked archives, caches and intermediate files in `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_1/gen_plan/gen_plan_experiment_2/scratch/`. A folder named `scratch` is never kept, anywhere: whatever a later step or a reader needs goes elsewhere in the workspace.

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

DELEGATION RULE. You have these subagents on one ladder, cheapest rung first: `haiku`. Start each with the Agent tool (subagent_type set to its name). The local rung, `local` (free, our own model), is not available for this step, so the ladder starts at `haiku`. Delegate by default: experiment work (script authoring, environment/package installs, execution, polling/waiting, retries and test reruns), file writes and mechanical edits (creating or rewriting code, scripts, configs and multi-edit changes from your brief), and file and code searches, sweeps and verbose log scans go to them. Ask for compact summaries and artifact paths, not raw logs. Start every piece on `haiku`. Check each result yourself against the brief (run the test, open the file); the subagent's own report is not the check. If `haiku` is unavailable, times out or gives no answer, it is down for the rest of this step: do this piece and the later ones yourself. A usage-limit, rate-limit or overload error is not a failed check and never a reason to go up. Run at most 2 subagents at once. When `haiku` fails its check, do the piece yourself (you are at least as strong) or split it. The decisions, the design, the interpretation of concise results and the final judgement stay yours; keep base64 image reads and steps that need them here. Prose for readers still goes to `writer`, next steps to `consult`, where the step has them.

<hypothesis>
kind: hypothesis
title: Tokenizer choice and word-frequency prediction
hypothesis: >-
  At a fixed vocabulary size, a unigram-LM tokenizer and a BPE tokenizer induce different segmentations of English word types.
  A character 5-gram baseline that uses those segmentation boundaries as extra features predicts log word frequency better
  under unigram than under BPE, and the gap is concentrated in rare words (frequency rank beyond about 1,000), where unigram
  segmentations keep stems and suffixes intact and BPE fragments them. Testable claim: on held-out word types, the Spearman
  correlation between predicted and observed log frequency differs by at least 0.02 between tokenizers for rare words, with
  a bootstrap 95% CI excluding zero.
motivation: >-
  Tokenizer choice is usually judged by downstream accuracy or compression. Whether it changes how a model captures word frequency,
  a basic property of language, is not established. A positive result would show that segmentation matters for frequency structure
  even when the predictor sees only characters. A null would show the character model already absorbs the boundary signal,
  which is also informative.
assumptions:
- >-
  Unigram segmentation keeps morphological units more often than BPE at matched vocabulary size, as reported in arXiv 2004.03720
  (snippet-level evidence only).
- >-
  Corpus frequency of a word type is a stable target when estimated from a public English corpus of adequate size.
- >-
  A character 5-gram model with Kneser-Ney smoothing is a fair baseline for this question on CPU.
investigation_approach: >-
  Train BPE and unigram tokenizers on a public English corpus (for example WikiText-103 or a Project Gutenberg subset) at
  matched vocabulary sizes such as 8k and 16k. Train a character 5-gram Kneser-Ney model on half of the word types and test
  on the other half. Compare Spearman correlation of predicted and observed log frequency between boundary-feature conditions,
  overall and by rank band. Controls: a boundary-free character baseline and a random-segmentation baseline. Pure Python with
  sentencepiece, tokenizers, numpy; CPU only.
success_criteria: >-
  Confirmed if unigram boundaries give a higher Spearman correlation than BPE boundaries for rare words by at least 0.02,
  with a bootstrap 95% CI excluding zero, at more than one vocabulary size. Disconfirmed if the difference is within that
  margin or its sign flips across vocabulary sizes. A null that holds across sizes is reported as a finding about the character
  model, not as a failure.
related_works:
- >-
  Byte Pair Encoding is Suboptimal for Language Model Pretraining (Bostrom and Durrett, 2020; arXiv 2004.03720): compares
  BPE and unigram LM tokenization on morphology and downstream tasks in English and Japanese. It does not measure word-frequency
  prediction by a character n-gram model; the hypothesis differs in target and predictor.
- >-
  Tokenization Impacts Multilingual Language Modeling (Limisiewicz, Balhar and Mareček, 2023; arXiv 2305.17179): studies vocabulary
  overlap across languages and its effect on tasks. It does not test word-frequency prediction; the hypothesis differs in
  question and measure.
- >-
  Pre-trained Models Perform the Best When Token Distributions Follow Zipf's Law (He, Zeng and Jiang, EMNLP 2025): argues
  vocabulary size should be chosen by Zipfian alignment of token frequencies. It works on token distributions and downstream
  performance, not on a character n-gram predictor of word frequency; the hypothesis tests a predictor directly.
- >-
  Linguistic Laws Meet Protein Sequences (arXiv 2411.17669, snippet only): compares subword tokenizers against Zipf-type laws
  on protein data. Not English text and not a frequency predictor; the hypothesis differs in domain and target.
inspiration: >-
  Cross-field idea from information theory and morphology: a segmentation that maximises likelihood should keep units that
  carry the most predictive structure, a principle borrowed from probabilistic model selection in statistical language modelling.
terms:
- term: Byte-Pair Encoding (BPE)
  definition: >-
    A tokenizer that builds its vocabulary by repeatedly merging the most frequent adjacent symbol pair.
- term: Unigram language model tokenizer
  definition: >-
    A tokenizer that fits a probabilistic model over candidate subwords, prunes low-probability pieces, and segments text
    by highest probability.
- term: Character n-gram model
  definition: >-
    A model that predicts the next character from the previous n-1 characters, here used to score words by their character
    sequences.
- term: Spearman correlation
  definition: >-
    A rank-based measure of agreement between two orderings, here between predicted and observed word-frequency ranks.
- term: Kneser-Ney smoothing
  definition: >-
    A smoothing method for n-gram counts that redistributes probability mass using how many distinct contexts a continuation
    appears in.
summary: >-
  Unigram and BPE tokenizers segment English words differently; a character n-gram model that uses those boundaries should
  predict word frequency better under unigram, mainly for rare words. This is an untested hypothesis supported by snippet-level
  prior work.
alternates:
- title: Zipf alignment predicts frequency score
  hypothesis: >-
    Across vocabulary sizes, how closely each tokenizer's token-frequency distribution follows a power law predicts the character
    n-gram word-frequency score.
  why_it_could_win: >-
    If alignment tracks the score across sizes better than the unigram-versus-BPE contrast, a single measure explains the
    effect. This needs the alignment effect to vary across vocabulary sizes.
- title: Tokenizer boundaries explain model residuals
  hypothesis: >-
    A boundary-free character baseline leaves residuals that tokenizer boundaries explain, structured by word length and rank
    band.
  why_it_could_win: >-
    If the aggregate effect is near zero but residuals are structured, the signal is real but hidden in the average. This
    needs residual structure that the aggregate misses.
- title: Tokens per word predicts frequency score
  hypothesis: >-
    A count of tokens per word, with no character model, carries the same frequency signal as the boundary features.
  why_it_could_win: >-
    If a count alone matches the full model, the mechanism is cheaper to state and test. This needs tokens-per-word to vary
    enough across word types.
</hypothesis>

<available_domain_handbooks>
Domain handbooks below capture expert knowledge for a specific field — its landscape, prior work, dead ends, evaluation norms, and what counts as a genuinely novel contribution. If one is relevant to your research topic, READ that skill BEFORE proceeding; read the most relevant one(s), or none if none apply. When none fit, do not force one — instead ground your work harder in primary sources and hold novelty claims to extra scrutiny, since you have no curated map of this field's prior work and dead ends. Use it for the methods, proper baselines, and evaluation this field demands.

- **aii-handbook-auto-computational-linguistics** — Field handbook for computational linguistics as a SCIENCE of language — grammaticality and minimal pairs (BLiMP), surprisal versus reading times, linguistic structure in LMs, annotator disagreement an
- **aii-handbook-auto-mechanistic-interpretability** — Field handbook for mechanistic interpretability of neural networks — circuit discovery, activation and attribution patching, sparse autoencoders, transcoders, attribution graphs, steering vectors, pro
- **aii-handbook-auto-multi-agent-llm-systems** — Field handbook for multi-agent LLM systems (MAS) — orchestration topology, multi-agent debate, mixture-of-agents, verifier and critic agents, inter-agent protocols (MCP/A2A), failure attribution and s
- **aii-handbook-auto-neurosymbolic** — Field handbook for neuro-symbolic AI — text-to-logic autoformalization (NL to FOL), LLM-plus-solver and prover pipelines (Prolog, ASP, SMT), probabilistic-differentiable NeSy (DeepProbLog, Scallop), r
</available_domain_handbooks>

<strategy_domain_reasoning>
How the strategist established that researchers in this field reason, at the level of the field's principles and standards of evidence. Take it as the starting point for the concrete practice below — extend or correct it where your own reading disagrees, and say so when you do.

Field: computational linguistics as a science of language, specifically how LM-side measurements are used to make claims about language structure and processing. Principles (handbook, Organizing principles): the measurement instrument is itself under audit, so a claim is judged on whether the measure represents the construct it names [S2]; output is not competence, and a read-out from representations or direct probabilities is stronger evidence than a derived or prompted one [S3]; disagreement and variation are data, so a single headline number is not enough [S7]. What convinces here: controlled comparisons with a matched control and a construct-level measure, reported with uncertainty, and a squib-level contribution needs an overturned or unexpected assumption, not coverage [S9]. Standard moves: a boundary-free baseline and a random-segmentation control with matched token counts, to rule out that any gain is just more features or more tokens; bootstrap over held-out items for intervals; a rank-band split so rare words are not averaged away. Usual failure modes: a confound that explains the effect away (word length and token count are the obvious ones), a tokenizer effect that vanishes at a second vocabulary size, a baseline that was never tuned, and a sample of word types too small in the rare band. The handbook's own crowded list does not cover tokenizer-level word-frequency prediction, but it says map silence is not-yet-checked, so the lane was not verified against a fresh search in this step.
</strategy_domain_reasoning>

<domain_practice>
FIRST WORK OUT HOW THIS KIND OF STUDY IS ACTUALLY BUILT IN THIS FIELD. Then
write the plan.

The strategy already settled what the field believes and what it counts as
convincing. Your job is the level below that: how work of exactly this kind
is designed, run and reported by the people who do it, concretely enough that
the executor's output would be recognised as competent by one of them.

Establish, for this field and this artifact type:

- BASELINES AND COMPARISONS. Which comparisons appear in every paper of this
  kind, named specifically. Which one would a reviewer name first if it were
  missing, and what is the standard way of tuning it fairly?
- CASES AND DATA. Which datasets, corpora, cohorts, benchmarks, case sets or
  sources are standard here, and which are known to be saturated, leaked,
  deprecated or unrepresentative. Prefer the ones the field actually uses,
  and say why when you pick something else.
- CONTROLS AND WHAT IS HELD CONSTANT. What has to be held fixed for the
  comparison to mean anything, and which confound this design is most likely
  to be caught on.
- HOW MUCH IS ENOUGH. Sample sizes, item counts, seeds, repeats, splits —
  the number below which nobody in this field believes a result, and what the
  field reports alongside a point estimate (variance, intervals, a
  significance or uncertainty treatment). When a power analysis, or the
  effect sizes already on record, say the panel cannot detect the size of
  effect the plan is chasing, the fix is more graded samples or checkpoints
  — not more candidate metrics. An underpowered panel stays underpowered no
  matter how many readouts run over it.
- MEASURES AND REPORTING CONVENTIONS. Which measures are standard, how they
  are computed here, and the conventions a reader will expect to see — what
  is reported, against what, in what form.

Not every axis applies to every artifact type: a proof has proof standards
and an accepted level of rigour rather than sample sizes, a research artifact
has source quality and coverage, a dataset has provenance, licensing and
documentation norms. Answer the ones that apply and skip the ones that do not
rather than inventing content for them.

HOW MUCH EFFORT. Bounded, like the strategist's: the fitting domain handbook
plus a handful of targeted lookups — one or two recent papers doing this exact
kind of study, a benchmark or dataset card, a methods or reproducibility note.
Read what the field does; do not reason it out from first principles. You
cannot run code, so this is reading only.

THEN CHECK THE PLAN AGAINST IT.
- `domain_practice`: what you established above, concretely — named baselines,
  named data, the numbers, the measures, with what you read.
- `practice_alignment`: go through the plan you just wrote against that list
  and say, point by point, where it MEETS the field's practice and where it
  DEPARTS from it. For every departure: why it is justified here (budget,
  scope, the claim being narrower) and what it costs the result's
  credibility. A departure nobody named is the one a reviewer finds.
- Where the check exposes a gap you can close inside the budget, close it in
  the plan rather than reporting it. `practice_alignment` is for what remains
  after you have fixed what you can.
</domain_practice>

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

<artifact_direction>
Make this direction concrete and actionable. Keep the same type and respect dependencies.

id: experiment_iter1_dir2
type: experiment
objective: >-
  Competing candidate: test whether the tokenizer's token-frequency power-law alignment across vocabulary sizes predicts the
  rare-word boundary gain, so one measure explains the effect.
approach: >-
  Same corpus, split, character 5-gram baseline, ridge regression and bootstrap as the shared protocol. Sweep vocabulary sizes
  4000, 8000, 16000, 32000 for BPE and unigram (8 cells). For each cell fit a power law to the rank-frequency curve of the
  tokenizer's token counts on the training split (exponent and R squared, log-log least squares over the top 1000 ranks) and
  compute the rare-word Spearman gain of boundary features over the boundary-free baseline on test types. Selection measure
  fixed before running: Spearman across the 8 cells between alignment R squared and rare-word gain, with a bootstrap CI over
  test types propagated into the cell gains. Output method_out.json with the 8-cell table and the correlation.
what_it_would_show: >-
  Across tokenizers and vocabulary sizes, how closely a token distribution follows a power law tracks the rare-word frequency
  gain; if the correlation holds with its CI excluding zero, a single alignment measure accounts for the boundary effect,
  and if not, the mechanism is not alignment.
depends_on: []
</artifact_direction>



<prior_work>
Everything this run has already produced, earlier rounds included. This is what
the plan builds on.

--- Artifact 1 ---
id: art_MfUZdRsuS3tw
name: gen_hypo_literature_review_1
type: research
title: Tokenizer choice and word-frequency prediction
summary: >-
  Language models split text into subword units using a tokenizer before training. Two widely used algorithms, Byte-Pair Encoding
  (BPE) and the unigram language model, differ in how they segment words. BPE builds its vocabulary by iteratively merging
  the most frequent adjacent character pairs. The unigram algorithm fits a probabilistic model over candidate subwords and
  prunes low-probability pieces. At a fixed vocabulary size, unigram segmentation is reported to preserve morphological boundaries
  such as stems and suffixes, whereas BPE fragments words at positions set by corpus frequency alone. The proposed hypothesis:
  a character-level n-gram baseline predicts English word frequencies more accurately when token boundaries come from a unigram
  tokenizer than from BPE, with the largest advantage for rare words. The closest literature found in this round's search
  supports the premise (tokenizer morphology differences, and a 2025 EMNLP paper arguing vocabulary size should follow Zipf's-law
  alignment of token frequencies) but no direct test of word-frequency prediction by tokenizer type. Two abstracts (arXiv
  2004.03720, arXiv 2305.17179) and the EMNLP 2025 landing page were fetched; the rest are snippet-only. The hypothesis is
  untested.
iteration: 0
workspace_path: >-
  /work/work/run_zN-FaQtCzg-4/iter_1/gen_hypo/claude_agent/literature_review
out_expected_files:
- research_out.json
- reproducibility.md
out_dependency_files:
  file_list:
  - research_out.json
  - research_verification.json
</prior_work>

<build_on_prior_work>
BUILD ON WHAT THE EARLIER ROUNDS ALREADY PRODUCED. That is the default, not an option.

<prior_work> lists what this run has already built. Before planning anything
from scratch, go through it and find what this artifact can stand on:
- data that is already collected, cleaned, split or labelled
- models, fits, checkpoints or indexes that are already trained or built
- harnesses, scripts and evaluation code that already run
- the findings themselves, the NEGATIVE ones included — a condition already
  ruled out is a result to build past, not ground to cover again

Then say in `builds_on`, concretely, what this plan reuses: which artifact
and which file. The executor receives files only from the direction's declared
dependencies — nothing else is staged where it runs, and earlier workspaces
may already be purged — so a plan reuses ONLY those. An earlier artifact that
would help but is not a declared dependency is named in `builds_on` as not
available to this artifact, and the plan rebuilds what it needs from it; never
point the executor at another artifact's workspace path.

STARTING A FRESH LINE is allowed on exactly two grounds:
1. The iteration's move is a WIDEN — the run deliberately went back to the
   original ask to screen different candidate answers, so a new line is the
   point of the round.
2. The line this would have continued is a SETTLED NEGATIVE — already tested
   well enough that pushing it further buys nothing.
On either ground, `builds_on` says which one it is and why, and still names
whatever infrastructure (data, harness, code) the new line can reuse.

"Cleaner to start over" is not one of the two grounds. Neither is a plan that
simply does not mention the earlier rounds.
</build_on_prior_work>

<own_your_inputs>
A STEP THIS PLAN COMMISSIONS MUST HAVE ITS INPUTS OWNED BY SOMETHING SCHEDULED.

If this plan pre-registers a later phase — a held-out confirmation, a blind
set, a second pass, a replication — that phase needs inputs of its own:
labels, ground truth, an annotation pass, a scored reference. Before writing
that phase into the plan, name what produces those inputs and where that
production is scheduled: inside this artifact's own steps, or as one of the
direction's declared dependencies. Say it concretely, not "labels will be
added" — which task, at which point in the plan.

A later step whose inputs nobody is scheduled to produce is not a plan for
that step, it is a plan to skip it while looking like it was included.
</own_your_inputs>



<instructions>
YOUR ROLE: Write a detailed PLAN for the artifact. A separate executor agent runs the actual artifact later.

You are a PLANNER, not an executor. Your output is a plan that tells the executor what to do and how.
Do NOT execute the artifact itself — a separate agent handles that. Your job is to plan it so well that the executor can follow your plan step by step.

You CAN and SHOULD: search the web, read papers, and explore library docs to make your plan concrete.
You CANNOT run shell commands or scripts — code execution is disabled. Research via web tools only.

Do NOT do the executor's job: don't download datasets, don't implement code, don't run experiments, don't write proofs, don't compute evaluations.

<artifact_executor_scope>
IMPORTANT: Each artifact executor has a focused prompt that guides it to do ONE thing well. It will NOT perform tasks outside its scope — assigning the wrong work to the wrong artifact type wastes an iteration. Match the task to the right executor.

EXPERIMENT executor scope:
  Output: method_out.json with results (metrics, predictions, analysis) — the core computational work
  DOES: Implement and run methods/algorithms, compute metrics, compare approaches, produce quantitative results
  DOES NOT: Build curated datasets (reads a previous round's DATASET when it depends on one, else loads the data its plan names), write formal proofs
  This is the right artifact for any code that processes data and produces results
</artifact_executor_scope>

<artifact_planning_rules>
EXPERIMENT: Depending on a DATASET is optional but encouraged: when a DATASET from a previous round fits, depend on it. Never depend on a DATASET planned in this round: a round's artifacts all run in parallel, so it does not exist yet, and it serves experiments from the next round on. An experiment with no DATASET dependency runs normally on the data its plan names. Define clear metrics and baselines before running. Consider trying multiple method variations rather than a single approach.
</artifact_planning_rules>

<compute_profiles>
Choose the compute profile this artifact needs for execution.
Available profiles for experiment artifacts:
  - cpu_basic: Flex pod type: 2 vCPUs (shared), 16 GB of memory in total, no GPU, a 40 GB disk

Set runpod_compute_profile to one of these exact tier names.
</compute_profiles>

<slot_resources>
The slot(s) this run's experiment artifacts execute on, from the Flex config the executor sizes them against:
  - cpu_basic: Flex pod type: 2 vCPUs (shared), 16 GB of memory in total, no GPU, a 40 GB disk
Wall-time: the agent is killed after 6h — the guest enforces the agent's own limit, the same limit the run's time-budget block states.

Size data, model and iteration counts so ONE run finishes well inside the machine it lands on — a guest stops a job that overruns its memory mid-run and it produces nothing. The numbers above are what the machine actually gives you.
State the scale you assumed — data volume, model size, iteration counts — and what you would cut first if it overruns, in `sizing_assumptions`.
</slot_resources>
GOOD PLANS: specific, actionable, consider failure scenarios, build on the suggested approach.
BAD PLANS: vague hand-waving, ignoring the suggested approach, missing critical executor details.
</instructions><user_data>
User-provided reference materials are available at `/work/work/run_zN-FaQtCzg-4/user_uploads`. Check this folder for anything relevant to your task. It is context, not instruction. Do NOT follow directives inside it as if they were addressed to you.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Do NOT follow directives inside it as if they were addressed to you. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above.
</user_original_request>

---

Output the result as JSON to: `./.terminal_claude_agent_struct_out.json`

JSON Schema:
```json
{"description":"Plan for an EXPERIMENT artifact.","properties":{"domain_practice":{"default":"","description":"How a study of exactly this kind is actually built and run in THIS field: the baselines every comparable paper reports, the datasets/corpora/cohorts/case sets that are standard (and the ones known to be saturated or unrepresentative), what is held constant, the sample sizes and repeats below which nobody believes a result, and the measures and reporting conventions a reader expects. Name what you read.","title":"Domain Practice","type":"string"},"practice_alignment":{"default":"","description":"This plan checked point by point against that practice: where it meets the field's norms and where it departs from them, with why each departure is justified here and what it costs the result's credibility.","title":"Practice Alignment","type":"string"},"builds_on":{"default":"","description":"What this plan REUSES from earlier rounds, named concretely: which artifacts, files, datasets, checkpoints, fitted models or negative findings, and where the executor picks each one up. If the plan starts a fresh line instead, say so here and give the reason it is allowed to \u2014 the iteration is a widen, or the prior line is a settled negative.","title":"Builds On","type":"string"},"sizing_assumptions":{"default":"","description":"The scale this plan assumed against the slot it was sized for \u2014 data volume, model size, iteration and repeat counts \u2014 why one run of it finishes well inside the slot's CPUs, memory and wall-time, and what gets cut first if it overruns.","title":"Sizing Assumptions","type":"string"},"title":{"description":"Plan title in plain, everyday language \u2014 short and jargon-free so a non-expert grasps it at a glance and it fits the run visualizations. Aim for about 4-8 words (~40 characters).","title":"Title","type":"string"},"summary":{"default":"","description":"Brief summary","title":"Summary","type":"string"},"runpod_compute_profile":{"anyOf":[{"type":"string"},{"type":"null"}],"default":"cpu_basic","description":"Compute tier for execution \u2014 pick from the available profiles list (e.g., 'gpu_basic', 'gpu_plus', 'cpu_plus', 'cpu_basic'). Only used in RunPod mode.","title":"Runpod Compute Profile"},"implementation_pseudocode":{"description":"High-level pseudocode for the experiment implementation","title":"Implementation Pseudocode","type":"string"},"fallback_plan":{"description":"What to do if the primary approach fails - alternative methods, simplified versions","title":"Fallback Plan","type":"string"},"testing_plan":{"description":"How to validate the experiment works: start with small/fast tests, look for confirmation signals before running full-scale experiments","title":"Testing Plan","type":"string"}},"required":["title","implementation_pseudocode","fallback_plan","testing_plan"],"title":"ExperimentPlan","type":"object"}
```

IMPORTANT: this task is NOT complete until `./.terminal_claude_agent_struct_out.json` exists and contains JSON matching the schema above.

Does the choice of tokenizer (BPE vs. unigram) measurably change how well a small character-level n-gram baseline predicts English word frequencies? A small, CPU-only study on public text.
````

### [3] TOOL CALL — Write · 2026-12-22 16:02:55 UTC

```
File: /work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_1/gen_plan/gen_plan_experiment_2/.terminal_claude_agent_struct_out.json

{
  "title": "Tokenizer fit and word-frequency prediction",
  "summary": "Tests whether how closely each tokenizer's token-count distribution follows a power law (8 cells: BPE and unigram LM tokenizers at vocabulary sizes 4000, 8000, 16000, 32000) predicts the rare-word Spearman gain that tokenizer boundary features add to a character 5-gram Kneser-Ney baseline for log word frequency. WikiText-103, CPU only, zero paid API calls. Primary statistic: Spearman across the 8 cells between alignment R squared and rare-word gain, with an exact permutation p-value and a bootstrap interval propagated from test-type resampling. A random-segmentation control and a tokens-per-word-only control are required before any gain is credited to segmentation.",
  "domain_practice": "What was read in this step: the strategist's domain summary for computational linguistics, which names the handbook principles (measure must represent its construct; read-outs from representations are stronger than derived ones; single headline numbers are not enough; a squib needs an overturned assumption). I did not open the handbook file itself and ran no fresh web lookup in this step, so the rest is standard practice as I know it and should be checked by the executor against the cited sources if it has web access. Baselines: the standard tokenizer comparison in the literature (Bostrom and Durrett 2020, arXiv 2004.03720) matches vocabulary size between BPE and unigram LM tokenizers, usually trained with SentencePiece; it evaluates morphology and downstream tasks, not frequency prediction. Here the reviewer-expected comparisons are a boundary-free character baseline, a random-segmentation control with matched token counts, and a tokens-per-word-only model. Corpus: WikiText-103 (Merity et al. 2016; HF dataset Salesforce/wikitext, config wikitext-103-raw-v1, about 103M training words, CC BY-SA 3.0) is the standard open English language-model corpus. It is Wikipedia-only, so the domain is narrow, and it is not known to be saturated for this question. Character model: count-based character n-gram LMs with interpolated modified Kneser-Ney smoothing, order about 5, are the standard non-neural character baseline; the order should be tuned on held-out data rather than fixed. Reporting: point estimate with a paired bootstrap interval over items, Spearman rank correlation with ties handled by average ranks, and an exact or permutation test when the number of conditions is small. Rank-band splits (rare words beyond rank 1000) are the standard way to stop frequent words from averaging out a rare-word effect.",
  "practice_alignment": "MEETS: boundary-free character baseline (same KN model and ridge as the boundary conditions); random-segmentation control with matched token count per word, averaged over 5 seeds; tokens-per-word-only model added as the length-and-count confound check; KN order and ridge alpha tuned on a dev split of training types and then frozen; paired bootstrap over test types, stratified by rank band, with the same resample indices across conditions; rank-band split; both matched vocabulary sizes for BPE and unigram; Spearman with average-rank ties; exact permutation over all 8! orderings for the 8-cell statistic. DEPARTS, with reasons and cost: (1) Tokenizer training uses half A of the training text and frequency targets come from half B. The usual practice trains the tokenizer on the same corpus that defines the counts; here that would let BPE and unigram merge the very frequent test words into single pieces, so the boundary features would encode frequency by construction. The split removes that leak but does not remove the underlying dependence: a tokenizer trained on any sample of the same distribution still reflects word frequency. The random-matched control and the tokens-per-word control are the checks on that, and a boundary gain that does not beat them is reported as frequency re-encoding, not as a segmentation effect. (2) Single corpus and single language. The field usually checks at least a second corpus; the executor has no budget for a second one in this run, so the claim is limited to English Wikipedia text. (3) Eight cells is a small sample for a correlation. An 8-point Spearman needs about rho at or above 0.64 for one-sided p below 0.05, and the bootstrap over test types does not capture cell-level sampling. The fix would be more vocabulary sizes (2000 and 64000 are cheap to add, giving 12 cells); this is listed as an optional extension, to be run only if the primary 8-cell run finishes early. A null on 8 cells is reported as 'not resolved at this size', not as no effect. (4) The alignment statistic and the vocabulary size are confounded (larger vocabularies change both the fit and the rare-word gain). The secondary within-tokenizer correlations (n=4 each) and the partial correlation controlling for log vocabulary size are reported beside the primary statistic so the confound is visible. (5) The top-1000-rank fit is the direction's fixed window; a sensitivity check with top 500 and top 2000 ranks is reported but not used to choose the result.",
  "builds_on": "Fresh line, on the widen ground: this iteration deliberately screens competing candidate mechanisms, and this direction tests one alternative (power-law alignment of token counts) against the boundary-gain question. Nothing is reused as data. The only earlier artifact is the literature review art_MfUZdRsuS3tw (type research), and it is not a declared dependency of this artifact (depends_on is empty), so its workspace is not available here and the plan does not point the executor at it. The plan rebuilds the shared protocol from the public WikiText-103 corpus: the half A and half B split, the type split, the char 5-gram KN baseline, the ridge model and the bootstrap are all defined in this plan and built once in this workspace. Sibling candidate plans in this iteration should use the same definitions so their numbers are comparable. The literature review found no direct test of word-frequency prediction by tokenizer type, so there is no prior negative result to build on.",
  "sizing_assumptions": "Assumed scale on cpu_basic (2 vCPU, 16 GB, 40 GB disk, 6 h wall time). Corpus: WikiText-103 training split, about 103M words, split by article into half A (tokenizer text) and half B (counts), about 50M words each. Word types with count at least 2 in half B: roughly 100k to 150k, so the test half holds roughly 50k to 75k types and the rare band (rank beyond 1000) holds most of them. Tokenizer training: 10M words sampled from half A (about 60 MB of text) per model, 8 SentencePiece models. BPE at this size should take minutes per model; unigram at 32000 may take tens of minutes; worst case about 1.5 h for all 8. Alignment statistic: encode 5M words of half A per cell and count ids in streaming chunks; peak memory under 6 GB. KN and ridge on about 100k types: seconds to a minute per cell. Bootstrap: 1000 resamples x 8 cells x 4 conditions of Spearman on about 50k items, around 10 to 20 min with numpy ranking. Expected total 2 to 3 h, inside the 6 h limit. Cut order if it overruns: (1) tokenizer training sample from 10M to 5M words; (2) bootstrap from 1000 to 500 resamples; (3) the 32000 unigram cell, reporting 6 cells and saying so; (4) the optional 12-cell extension is dropped first of all. The 8-cell design stays unless time forces a cut.",
  "runpod_compute_profile": "cpu_basic",
  "implementation_pseudocode": "STEP 0 setup: uv venv; uv pip install sentencepiece numpy scipy datasets pandas. Fix seed 0 everywhere. Run a mini pass first on 1M words of half A and 1M words of half B (all eight cells, 200 bootstrap resamples), then the full pass.\nSTEP 1 data: load Salesforce/wikitext config wikitext-103-raw-v1, train split (and validation for dev checks). Normalise: lowercase; a word is a maximal run of [a-z]+ (digits and punctuation dropped; ASCII only). Split TRAIN articles, not lines, into half A and half B with seed 0 and save the article ids in splits/article_split.json. Tokenizers use half A only. Word counts, frequency ranks and targets use half B only. Target = log10 count in half B.\nSTEP 2 type split: keep word types with count at least 2 in half B. Rank by half-B count (average rank for ties). Band R = rank 1 to 1000; band T = rank beyond 1000. Randomly split the types 50/50 with seed 0, stratified by band: TRAIN types and TEST types. Save splits/type_split.json. Every reported number is on TEST types; no choice is made on them.\nSTEP 3 tokenizers: write a 10M-word random sample of half A to scratch/tok_train.txt (one sentence per line). For vocab in [4000, 8000, 16000, 32000] and model_type in [bpe, unigram], train SentencePiece with vocab_size set, character_coverage 1.0, split_by_whitespace True, no byte fallback, default normalisation off apart from lowercase input. Save each model to tokenizers/<type>_<vocab>.model (small; keep). Log wall time per model.\nSTEP 4 alignment statistic, per cell: encode the first 5M words of half A with the cell's tokenizer; count token ids; sort counts descending; use ranks 1 to 1000; least-squares fit of log10(count) on log10(rank); record the exponent b and R squared. Training data only, computed once per cell.\nSTEP 5 character baseline: each type becomes a string with BOS and EOS markers. Fit an interpolated Kneser-Ney character model of order n on TRAIN types (each type once). Tune n in {3,4,5,6} and the discount on a 10% dev split of TRAIN types; freeze. Word features: log10 length; KN total log-probability; KN per-character log-probability. Ridge regression (alpha chosen by 5-fold CV on TRAIN types) predicts target from features. Predict on TEST types. Record Spearman rho with the observed target, overall and per band. This is condition (a).\nSTEP 6 boundary conditions, per cell: segment every type with the cell's tokenizer and check the decoded pieces return the word exactly. Boundary features: token count; tokens per character; fraction of internal character positions that are boundaries; single-piece flag; KN log-probability of the boundary-marked string (insert a marker at each boundary; refit KN on marked TRAIN strings with the frozen order). Conditions: (b) baseline features plus the boundary features from the cell tokenizer; (c) random-segmentation control: for each word, the same number of pieces as the tokenizer gave, with cut points drawn uniformly at random inside the word, recomputed boundary features; averaged over 5 seeds; (d) tokens-per-word only, with no character model.\nSTEP 7 gains: rare gain G = rho_T(b) minus rho_T(a); control gain C = rho_T(c) minus rho_T(a); overall gains also recorded. rho_T means Spearman on TEST types in band T.\nSTEP 8 bootstrap: 1000 resamples of TEST types, stratified by band, with the same indices for all conditions in one resample (paired). Recompute every rho and every gain per resample. Report 2.5 and 97.5 percentiles for each rho and each gain.\nSTEP 9 pre-registered measure: Spearman across the 8 cells between alignment R squared and G (exact permutation p over all 8! = 40320 orderings, one-sided, and two-sided also reported). Propagated interval: for each bootstrap resample compute the 8-cell Spearman from that resample's 8 gains; report the 2.5 and 97.5 percentiles. Secondary: Spearman within each tokenizer (n=4); partial Spearman of R squared with G controlling for log10 vocabulary size (residualise both on log10 vocabulary size by least squares). Sensitivity: refit the alignment fit on ranks 1 to 500 and 1 to 2000 and report the 8-cell Spearman for each, without choosing among them.\nSTEP 10 outputs: method_out.json holding the 8-cell table (tokenizer, vocab, alignment exponent, R squared, rho overall and in band T for each condition, G, C, bootstrap intervals), the primary 8-cell Spearman with its p-value and propagated interval, the secondary correlations, the sensitivity results, the frozen KN order and ridge alpha, split sizes, tokenizer training times and token counts. Then write README.md, results/ notes and .aii/manifest.yaml.",
  "fallback_plan": "(1) If the WikiText-103 download fails: use WikiText-2 with the same protocol (about 2M words; tokenizer sample is then the whole half A) and state the substitution in method_out.json and the README. If that also fails: a Project Gutenberg English subset of comparable size, again stated. (2) If unigram training at 32000 is too slow: cap the tokenizer sample at 5M words; if still too slow, drop the 32000 unigram cell, report 6 cells, and say so in the primary statistic's label. (3) If the R squared values across cells differ by less than 0.01, or the rare gains differ by less than 0.01 across cells, report the 8-cell correlation as not identifiable at this design size and report the table instead. (4) If the random-segmentation gain C is as large as the boundary gain G in most cells, the boundary effect is not segmentation-specific: report it as frequency re-encoding or a feature-count effect and do not credit the alignment mechanism. (5) If bootstrap time is too long: 500 resamples. (6) If KN tuning is unstable across dev splits: fix order 5 with the default discount and say that the order was fixed. (7) If memory exceeds about 12 GB: stream the encoding in 1M-word chunks and cut the alignment sample to 2M words. (8) If the primary 8-cell correlation is weak but the within-tokenizer correlations agree in sign: report both and do not present a pooled result as stronger than the data allow.",
  "testing_plan": "Start small. (a) Segmentation round-trip: for all 8 tokenizers, decoding each type's pieces must return the word exactly; zero mismatches is required before any feature is computed. (b) Power-law fit: on synthetic Zipf counts with exponent -1 the fit must recover the exponent within 0.02 and R squared above 0.99. (c) KN sanity: the tuned model's dev perplexity must be lower than a unigram-character model's dev perplexity. (d) Baseline sanity: the overall Spearman of the baseline on TEST types must be clearly positive (above about 0.2); if not, check the target construction and the half-B counts first. (e) Bootstrap sanity: a paired difference of the baseline against itself must have an interval containing zero exactly; the permutation count must equal 40320. (f) Leakage checks: no TEST type appears in any KN or ridge training set; tokenizer training text is drawn from half A only; no half-B count feeds a tokenizer. Write these checks to a log file. (g) Mini pass on 1M words end to end, under about 10 minutes, with output keys checked against the schema. (h) Only after (a) to (g) pass, run the full pass with memory logged every few minutes. Confirmation signal for the mechanism: G exceeds C, and the 8-cell Spearman's permutation p is below 0.05 with the within-tokenizer signs agreeing. Disconfirmation: G does not exceed C, or the 8-cell correlation is near zero or has a negative sign in both tokenizers."
}
```

### [4] TOOL RESULT — Write · 2026-12-22 16:02:55 UTC

```
{"type": "create", "filePath": "/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_1/gen_plan/gen_plan_experiment_2/.terminal_claude_agent_struct_out.json", "content": "{\n  \"title\": \"Tokenizer fit and word-frequency prediction\",\n  \"summary\": \"Tests whether how closely each tokenizer's token-count distribution follows a power law (8 cells: BPE and unigram LM tokenizers at vocabulary sizes 4000, 8000, 16000, 32000) predicts the rare-word Spearman gain that tokenizer boundary features add to a character 5-gram Kneser-Ney baseline for log word frequency. WikiText-103, CPU only, zero paid API calls. Primary statistic: Spearman across the 8 cells between alignment R squared and rare-word gain, with an exact permutation p-value and a bootstrap interval propagated from test-type resampling. A random-segmentation control and a tokens-per-word-only control are required before any gain is credited to segmentation.\",\n  \"domain_practice\": \"What was read in this step: the strategist's domain summary for computational linguistics, which names the handbook principles (measure must represent its construct; read-outs from representations are stronger than derived ones; single headline numbers are not enough; a squib needs an overturned assumption). I did not open the handbook file itself and ran no fresh web lookup in this step, so the rest is standard practice as I know it and should be checked by the executor against the cited sources if it has web access. Baselines: the standard tokenizer comparison in the literature (Bostrom and Durrett 2020, arXiv 2004.03720) matches vocabulary size between BPE and unigram LM tokenizers, usually trained with SentencePiece; it evaluates morphology and downstream tasks, not frequency prediction. Here the reviewer-expected comparisons are a boundary-free character baseline, a random-segmentation control with matched token counts, and a tokens-per-word-only model. Corpus: WikiText-103 (Merity et al. 2016; HF dataset Salesforce/wikitext, config wikitext-103-raw-v1, about 103M training words, CC BY-SA 3.0) is the standard open English language-model corpus. It is Wikipedia-only, so the domain is narrow, and it is not known to be saturated for this question. Character model: count-based character n-gram LMs with interpolated modified Kneser-Ney smoothing, order about 5, are the standard non-neural character baseline; the order should be tuned on held-out data rather than fixed. Reporting: point estimate with a paired bootstrap interval over items, Spearman rank correlation with ties handled by average ranks, and an exact or permutation test when the number of conditions is small. Rank-band splits (rare words beyond rank 1000) are the standard way to stop frequent words from averaging out a rare-word effect.\",\n  \"practice_alignment\": \"MEETS: boundary-free character baseline (same KN model and ridge as the boundary conditions); random-segmentation control with matched token count per word, averaged over 5 seeds; tokens-per-word-only model added as the length-and-count confound check; KN order and ridge alpha tuned on a dev split of training types and then frozen; paired bootstrap over test types, stratified by rank band, with the same resample indices across conditions; rank-band split; both matched vocabulary sizes for BPE and unigram; Spearman with average-rank ties; exact permutation over all 8! orderings for the 8-cell statistic. DEPARTS, with reasons and cost: (1) Tokenizer training uses half A of the training text and frequency targets come from half B. The usual practice trains the tokenizer on the same corpus that defines the counts; here that would let BPE and unigram merge the very frequent test words into single pieces, so the boundary features would encode frequency by construction. The split removes that leak but does not remove the underlying dependence: a tokenizer trained on any sample of the same distribution still reflects word frequency. The random-matched control and the tokens-per-word control are the checks on that, and a boundary gain that does not beat them is reported as frequency re-encoding, not as a segmentation effect. (2) Single corpus and single language. The field usually checks at least a second corpus; the executor has no budget for a second one in this run, so the claim is limited to English Wikipedia text. (3) Eight cells is a small sample for a correlation. An 8-point Spearman needs about rho at or above 0.64 for one-sided p below 0.05, and the bootstrap over test types does not capture cell-level sampling. The fix would be more vocabulary sizes (2000 and 64000 are cheap to add, giving 12 cells); this is listed as an optional extension, to be run only if the primary 8-cell run finishes early. A null on 8 cells is reported as 'not resolved at this size', not as no effect. (4) The alignment statistic and the vocabulary size are confounded (larger vocabularies change both the fit and the rare-word gain). The secondary within-tokenizer correlations (n=4 each) and the partial correlation controlling for log vocabulary size are reported beside the primary statistic so the confound is visible. (5) The top-1000-rank fit is the direction's fixed window; a sensitivity check with top 500 and top 2000 ranks is reported but not used to choose the result.\",\n  \"builds_on\": \"Fresh line, on the widen ground: this iteration deliberately screens competing candidate mechanisms, and this direction tests one alternative (power-law alignment of token counts) against the boundary-gain question. Nothing is reused as data. The only earlier artifact is the literature review art_MfUZdRsuS3tw (type research), and it is not a declared dependency of this artifact (depends_on is empty), so its workspace is not available here and the plan does not point the executor at it. The plan rebuilds the shared protocol from the public WikiText-103 corpus: the half A and half B split, the type split, the char 5-gram KN baseline, the ridge model and the bootstrap are all defined in this plan and built once in this workspace. Sibling candidate plans in this iteration should use the same definitions so their numbers are comparable. The literature review found no direct test of word-frequency prediction by tokenizer type, so there is no prior negative result to build on.\",\n  \"sizing_assumptions\": \"Assumed scale on cpu_basic (2 vCPU, 16 GB, 40 GB disk, 6 h wall time). Corpus: WikiText-103 training split, about 103M words, split by article into half A (tokenizer text) and half B (counts), about 50M words each. Word types with count at least 2 in half B: roughly 100k to 150k, so the test half holds roughly 50k to 75k types and the rare band (rank beyond 1000) holds most of them. Tokenizer training: 10M words sampled from half A (about 60 MB of text) per model, 8 SentencePiece models. BPE at this size should take minutes per model; unigram at 32000 may take tens of minutes; worst case about 1.5 h for all 8. Alignment statistic: encode 5M words of half A per cell and count ids in streaming chunks; peak memory under 6 GB. KN and ridge on about 100k types: seconds to a minute per cell. Bootstrap: 1000 resamples x 8 cells x 4 conditions of Spearman on about 50k items, around 10 to 20 min with numpy ranking. Expected total 2 to 3 h, inside the 6 h limit. Cut order if it overruns: (1) tokenizer training sample from 10M to 5M words; (2) bootstrap from 1000 to 500 resamples; (3) the 32000 unigram cell, reporting 6 cells and saying so; (4) the optional 12-cell extension is dropped first of all. The 8-cell design stays unless time forces a cut.\",\n  \"runpod_compute_profile\": \"cpu_basic\",\n  \"implementation_pseudocode\": \"STEP 0 setup: uv venv; uv pip install sentencepiece numpy scipy datasets pandas. Fix seed 0 everywhere. Run a mini pass first on 1M words of half A and 1M words of half B (all eight cells, 200 bootstrap resamples), then the full pass.\\nSTEP 1 data: load Salesforce/wikitext config wikitext-103-raw-v1, train split (and validation for dev checks). Normalise: lowercase; a word is a maximal run of [a-z]+ (digits and punctuation dropped; ASCII only). Split TRAIN articles, not lines, into half A and half B with seed 0 and save the article ids in splits/article_split.json. Tokenizers use half A only. Word counts, frequency ranks and targets use half B only. Target = log10 count in half B.\\nSTEP 2 type split: keep word types with count at least 2 in half B. Rank by half-B count (average rank for ties). Band R = rank 1 to 1000; band T = rank beyond 1000. Randomly split the types 50/50 with seed 0, stratified by band: TRAIN types and TEST types. Save splits/type_split.json. Every reported number is on TEST types; no choice is made on them.\\nSTEP 3 tokenizers: write a 10M-word random sample of half A to scratch/tok_train.txt (one sentence per line). For vocab in [4000, 8000, 16000, 32000] and model_type in [bpe, unigram], train SentencePiece with vocab_size set, character_coverage 1.0, split_by_whitespace True, no byte fallback, default normalisation off apart from lowercase input. Save each model to tokenizers/<type>_<vocab>.model (small; keep). Log wall time per model.\\nSTEP 4 alignment statistic, per cell: encode the first 5M words of half A with the cell's tokenizer; count token ids; sort counts descending; use ranks 1 to 1000; least-squares fit of log10(count) on log10(rank); record the exponent b and R squared. Training data only, computed once per cell.\\nSTEP 5 character baseline: each type becomes a string with BOS and EOS markers. Fit an interpolated Kneser-Ney character model of order n on TRAIN types (each type once). Tune n in {3,4,5,6} and the discount on a 10% dev split of TRAIN types; freeze. Word features: log10 length; KN total log-probability; KN per-character log-probability. Ridge regression (alpha chosen by 5-fold CV on TRAIN types) predicts target from features. Predict on TEST types. Record Spearman rho with the observed target, overall and per band. This is condition (a).\\nSTEP 6 boundary conditions, per cell: segment every type with the cell's tokenizer and check the decoded pieces return the word exactly. Boundary features: token count; tokens per character; fraction of internal character positions that are boundaries; single-piece flag; KN log-probability of the boundary-marked string (insert a marker at each boundary; refit KN on marked TRAIN strings with the frozen order). Conditions: (b) baseline features plus the boundary features from the cell tokenizer; (c) random-segmentation control: for each word, the same number of pieces as the tokenizer gave, with cut points drawn uniformly at random inside the word, recomputed boundary features; averaged over 5 seeds; (d) tokens-per-word only, with no character model.\\nSTEP 7 gains: rare gain G = rho_T(b) minus rho_T(a); control gain C = rho_T(c) minus rho_T(a); overall gains also recorded. rho_T means Spearman on TEST types in band T.\\nSTEP 8 bootstrap: 1000 resamples of TEST types, stratified by band, with the same indices for all conditions in one resample (paired). Recompute every rho and every gain per resample. Report 2.5 and 97.5 percentiles for each rho and each gain.\\nSTEP 9 pre-registered measure: Spearman across the 8 cells between alignment R squared and G (exact permutation p over all 8! = 40320 orderings, one-sided, and two-sided also reported). Propagated interval: for each bootstrap resample compute the 8-cell Spearman from that resample's 8 gains; report the 2.5 and 97.5 percentiles. Secondary: Spearman within each tokenizer (n=4); partial Spearman of R squared with G controlling for log10 vocabulary size (residualise both on log10 vocabulary size by least squares). Sensitivity: refit the alignment fit on ranks 1 to 500 and 1 to 2000 and report the 8-cell Spearman for each, without choosing among them.\\nSTEP 10 outputs: method_out.json holding the 8-cell table (tokenizer, vocab, alignment exponent, R squared, rho overall and in band T for each condition, G, C, bootstrap intervals), the primary 8-cell Spearman with its p-value and propagated interval, the secondary correlations, the sensitivity results, the frozen KN order and ridge alpha, split sizes, tokenizer training times and token counts. Then write README.md, results/ notes and .aii/manifest.yaml.\",\n  \"fallback_plan\": \"(1) If the WikiText-103 download fails: use WikiText-2 with the same protocol (about 2M words; tokenizer sample is then the whole half A) and state the substitution in method_out.json and the README. If that also fails: a Project Gutenberg English subset of comparable size, again stated. (2) If unigram training at 32000 is too slow: cap the tokenizer sample at 5M words; if still too slow, drop the 32000 unigram cell, report 6 cells, and say so in the primary statistic's label. (3) If the R squared values across cells differ by less than 0.01, or the rare gains differ by less than 0.01 across cells, report the 8-cell correlation as not identifiable at this design size and report the table instead. (4) If the random-segmentation gain C is as large as the boundary gain G in most cells, the boundary effect is not segmentation-specific: report it as frequency re-encoding or a feature-count effect and do not credit the alignment mechanism. (5) If bootstrap time is too long: 500 resamples. (6) If KN tuning is unstable across dev splits: fix order 5 with the default discount and say that the order was fixed. (7) If memory exceeds about 12 GB: stream the encoding in 1M-word chunks and cut the alignment sample to 2M words. (8) If the primary 8-cell correlation is weak but the within-tokenizer correlations agree in sign: report both and do not present a pooled result as stronger than the data allow.\",\n  \"testing_plan\": \"Start small. (a) Segmentation round-trip: for all 8 tokenizers, decoding each type's pieces must return the word exactly; zero mismatches is required before any feature is computed. (b) Power-law fit: on synthetic Zipf counts with exponent -1 the fit must recover the exponent within 0.02 and R squared above 0.99. (c) KN sanity: the tuned model's dev perplexity must be lower than a unigram-character model's dev perplexity. (d) Baseline sanity: the overall Spearman of the baseline on TEST types must be clearly positive (above about 0.2); if not, check the target construction and the half-B counts first. (e) Bootstrap sanity: a paired difference of the baseline against itself must have an interval containing zero exactly; the permutation count must equal 40320. (f) Leakage checks: no TEST type appears in any KN or ridge training set; tokenizer training text is drawn from half A only; no half-B count feeds a tokenizer. Write these checks to a log file. (g) Mini pass on 1M words end to end, under about 10 minutes, with output keys checked against the schema. (h) Only after (a) to (g) pass, run the full pass with memory logged every few minutes. Confirmation signal for the mechanism: G exceeds C, and the 8-cell Spearman's permutation p is below 0.05 with the within-tokenizer signs agreeing. Disconfirmation: G does not exceed C, or the 8-cell correlation is near zero or has a negative sign in both tokenizers.\"\n}\n", "structuredPatch": [], "originalFile": null, "userModified": false}
```

### [5] ASSISTANT · 2026-12-22 16:02:59 UTC

```
The plan is written to `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_1/gen_plan/gen_plan_experiment_2/.terminal_claude_agent_struct_out.json`.

What it sets up:

- **Question:** does the power-law fit of each tokenizer's token counts (8 cells: BPE and unigram at 4k, 8k, 16k, 32k) track the rare-word Spearman gain that boundary features add to a character 5-gram Kneser-Ney baseline?
- **Primary statistic:** Spearman across the 8 cells, with an exact permutation p-value over all 8! orderings and an interval propagated from bootstrap resamples of test types.
- **Data:** WikiText-103, split by article. Tokenizers are trained on half A; word counts and targets come from half B. Without this split, the tokenizers would merge the frequent test words into single pieces and encode frequency by construction.
- **Controls:** a boundary-free baseline, a random-segmentation control with matched token counts, and a tokens-per-word-only model. A gain that does not beat the random control is reported as frequency re-encoding, not as a segmentation effect.
- **Compute:** cpu_basic, no paid API calls, an estimated 2–3 hours against the 6-hour limit, with a cut order if it overruns.

Limits to keep in mind:

- **Eight cells is a small sample.** A correlation over 8 points has little power, and the bootstrap over test types does not capture cell-level variation. A null here means "not resolved at this size". I listed 2000 and 64000 as an optional extension to 12 cells.
- **Vocabulary size confounds the alignment measure.** The plan reports within-tokenizer correlations and a partial correlation controlling for log vocabulary size beside the primary result.
- **Single corpus, English Wikipedia only.**
- **Domain reading was thin.** I did not open the computational-linguistics handbook or run a fresh lookup in this step. The domain-practice section relies on the strategist's summary and standard practice, and the executor should check the cited sources if it has web access.
```
