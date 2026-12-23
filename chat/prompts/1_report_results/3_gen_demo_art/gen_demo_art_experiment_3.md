# gen_demo_art_experiment_3 — report_results

> Phase: `gen_paper_repo` · `gen_demo_art`
> Run: `gen_paper_repo_335c74a8229e` — Unigram tokenization does not substantially improve word-frequency prediction over BPE
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_demo_art_experiment_3` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-12-23 14:46:57 UTC

````
<conversion_philosophy>
**MINIMAL CHANGES — PRESERVE THE ORIGINAL CODE**

The goal is to make the artifact's code READABLE, UNDERSTANDABLE, and RUNNABLE in a short time
to someone reviewing the research, with the option to easily scale parameters back to original
values for a full run (which can take much longer). Think of this as annotating and reformatting,
not refactoring.

**DO:**
- Split the original script into logical notebook cells (imports, setup, processing, results)
- Open with a markdown cell that explains the setup: the question this artifact answers, the
  data and model it runs on, and what the reader will see when it runs
- Add markdown cells BETWEEN code cells explaining what each section does and why
- Add inline comments where the logic is non-obvious
- Add a visualization/summary cell at the end showing key outputs, plotted from the real numbers
  the code computes
- Close with a markdown cell that interprets the results: what the printed numbers and plots
  show, and what they mean for the claim the artifact tests
- Fix hardcoded file paths to use the GitHub data loading pattern

**DO NOT:**
- Rewrite functions or change algorithms
- Rename variables or restructure logic
- Add error handling, type hints, or "improvements" that weren't in the original
- Simplify or "clean up" the original code
- Remove any original comments or logic
- Change the computational approach

The reader should recognize the original script when looking at the notebook — it's the
same code, just split into cells with explanatory markdown between sections.
</conversion_philosophy>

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
Your workspace: `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_W6i_c3XsbtmX`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_W6i_c3XsbtmX/`:
GOOD: `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_W6i_c3XsbtmX/file.py`, `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_W6i_c3XsbtmX/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace

Put downloads, unpacked archives, caches and intermediate files in `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_W6i_c3XsbtmX/scratch/`. A folder named `scratch` is never kept, anywhere: whatever a later step or a reader needs goes elsewhere in the workspace.

Delete files by their names, or write to a new folder: a wildcard delete such as `rm -f dir/*` is refused.
</workspace>
<disposable_outputs>
A SHARED CACHE ALREADY EXISTS FOR THIS RUN: `/work/work/run_KZgj4kxUrQzT/.shared_cache`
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

DELEGATION RULE. You have one subagent for this work: `local` (free, our own model). Start it with the Agent tool (subagent_type set to its name). Delegate by default: experiment work (script authoring, environment/package installs, execution, polling/waiting, retries and test reruns), file writes and mechanical edits (creating or rewriting code, scripts, configs and multi-edit changes from your brief), and routine Bash, file and code searches, sweeps and verbose log scans go to them. Ask for compact summaries and artifact paths, not raw logs. Start every piece on `local`. Check each result yourself against the brief (run the test, open the file); the subagent's own report is not the check. If `local` is unavailable, times out or gives no answer, it is down for the rest of this step: do this piece and the later ones yourself. Run at most 2 subagents at once. A subagent has a quarter of your time left, at most 45 minutes, and you wait while it works, so give it a part that fits. When it comes back unfinished, that is not a failed check: go on from its files, or hand the rest to a new one with what is done and what is left. When `local` fails its check, do the piece yourself (you are at least as strong) or split it. The decisions, the design, the interpretation of concise results and the final judgement stay yours; keep base64 image reads and steps that need them here. Prose for readers still goes to `writer`, next steps to `consult`, where the step has them.

WRITING RULE. You never write reader-facing prose yourself. Every piece of text a reader will see (summaries, abstracts, titles, descriptions, captions, report and README text, and any change to such text) is written by the `writer` subagent: start it with the Agent tool (subagent_type "writer"), give it the facts, the numbers, the audience and the file or field the text is for, and use the text it returns verbatim. To change text, brief the writer with the old text and the change, never edit the wording yourself. Each start is a new writer that sees only its brief, so the brief carries the full current text, and every change known at that point goes in that one brief. Code, data, JSON structure, file names and identifiers are yours, not the writer's.

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

<task>
Convert this artifact's Python script into a demo notebook with MINIMAL changes to the original code.
Split into cells, add markdown explanations between sections, add a visualization cell at the end.
Output: mini_demo_data.json + code_demo.ipynb (notebook that loads data from GitHub URL)
</task>

<artifact_info>
id: art_W6i_c3XsbtmX
type: experiment
title: Does word splitting change word-frequency guesses?
summary: >-
  Question: does the choice of subword tokenizer (BPE or unigram language model, both from sentencepiece) change how well
  a simple character-level model predicts how often English words occur? Setup: word types from WikiText-103 raw (218,744
  lowercased letter runs of length 2 or more, each seen at least 3 times). Tokenizers were trained on about 41 MB of public-domain
  Project Gutenberg English, disjoint from Wikipedia, at vocabularies of 8000 and 16000; the vocabularies were realised exactly.
  Each word was split into pieces, and the piece boundaries were turned into features. Predictors compared: word length, token
  count alone, a character 5-gram model (interpolated Kneser-Ney, cross-fitted), character model plus token count, and character
  model plus token count plus boundary gaps (BPE or unigram), with random-gap controls matched on token count. A histogram
  gradient boosting learner was used for all arms, with a small grid chosen on an inner split; five random halvings of the
  types; bootstrap over held-out rare types (2000 resamples). Main result, rare band (rank above 1000) Spearman rank correlation
  with ln(count): unigram minus BPE boundary effect +0.0046 at vocabulary 8000 and +0.0094 at 16000, with bootstrap intervals
  excluding zero in every split and the same sign at both sizes. Both fall below the pre-registered 0.02 margin, so the main
  hypothesis is disconfirmed by that criterion. Real boundaries beat matched random boundaries by 0.0008 to 0.0011 for BPE
  and 0.0028 to 0.0031 for unigram. Token count alone (about 0.25 to 0.30) trails the character plus boundary model by about
  0.09 to 0.13, so the pre-registered direction-3 rule fails: token count does not match the boundary model on rare words.
  Limits: English WikiText-103 only; no gold morphology, so boundary quality is not measured directly; tokenizers are out
  of domain for Wikipedia words, which may shrink any effect; one learner with a small grid; the bootstrap covers held-out
  types only; a same-corpus sensitivity arm was not run; the bootstrap ranks the rare band once instead of within each resample.
workspace_path: >-
  /work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_1/gen_art/gen_art_experiment_3
out_expected_files:
- method.py
- full_method_out.json
- mini_method_out.json
- preview_method_out.json
- reproducibility.md
out_demo_files:
- path: method.py
  description: Research methodology implementation
</artifact_info>

<github_repo>
Repo URL: https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency
Raw data URL: https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/main/round-1/experiment-3/demo/mini_demo_data.json

URLs won't work yet — files pushed to GitHub AFTER notebook creation.
Use local fallback pattern so notebook works locally (now) and in Colab (after deployment).
</github_repo>

<data_file_sizes>
Data files come in three sizes:
- preview_*_out.json — READ THIS to inspect the data structure
- mini_*_out.json (~3 examples) — use for prototyping/testing
- full_*_out.json (complete) — use for the final production run. NEVER open it directly (too large to read into context). Instead, extract values programmatically with shell commands (e.g. grep) or a Python script (use aii-long-running-tasks skill for scripts).
</data_file_sizes>

<install_dependencies_pattern>
Follow the aii-colab skill exactly. It has the install cell pattern, pre-installed package list, numpy 2.0 compat shims, and all Colab-specific rules.
</install_dependencies_pattern>

<data_loading_pattern>
`mini_demo_data.json` = curated subset for the demo.
Use this pattern for Colab compatibility (GitHub URL with local fallback):
```python
GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/main/round-1/experiment-3/demo/mini_demo_data.json"
import http.client
import json
import urllib.request
from pathlib import Path

def load_data():
    try:
        with urllib.request.urlopen(GITHUB_DATA_URL, timeout=15) as response:
            return json.loads(response.read().decode())
    # Network errors, timeouts, a placeholder URL, bad JSON, a cut-off response.
    except (OSError, ValueError, http.client.HTTPException) as e:
        print("GitHub data unavailable, using local mini_demo_data.json:", e)
    local = Path("mini_demo_data.json")
    if local.exists(): return json.loads(local.read_text())
    raise FileNotFoundError("Could not load mini_demo_data.json")
```
</data_loading_pattern>

<figure_style>
Every plot in every notebook of this run shares one style. Paste this block, verbatim, at the end
of the imports cell:
```python
import matplotlib.pyplot as plt

# One colour per role, the same in every notebook of this run and in the paper's figures.
COLOURS = {
    "method": "#0173B2",  # the paper's own method, model or condition
    "baseline": "#949494",  # the main baseline, control or reference
    "other_1": "#DE8F05",  # the first further comparator
    "other_2": "#029E73",  # the second
    "other_3": "#CC78BC",  # the third
    "other_4": "#CA9161",  # the fourth
    "other_5": "#56B4E9",  # the fifth
}
plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["CMU Serif", "Computer Modern Roman", "DejaVu Serif"],
    "mathtext.fontset": "cm",
    "font.size": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "axes.grid.axis": "y",
    "grid.color": "#CCCCCC",
    "grid.alpha": 0.6,
    "axes.axisbelow": True,
    "axes.prop_cycle": plt.cycler(color=list(COLOURS.values())),
    "image.cmap": "cividis",
    "legend.frameon": False,
    "figure.constrained_layout.use": True,
    "figure.dpi": 120,
})
```
Colour each series by its ROLE from `COLOURS` (the proposed method `COLOURS["method"]`, the main
baseline `COLOURS["baseline"]`, further comparators `other_1`, `other_2`, ... in order). Use the
default colormap (cividis) for magnitudes and "RdBu_r" for signed values. Set no colours, fonts,
sizes or style sheets of your own.
</figure_style>

<notebook_structure>
--- Setup ---
Cell 1 (markdown): Title, description, what this artifact does.
Cell 2 (code): Install dependencies — follow the aii-colab skill's install cell pattern exactly. Fill in all packages imported by the artifact's code.
Cell 3 (code): Imports — copy original import block as-is, plus any additional imports needed for the notebook (e.g. matplotlib for visualization), then the <figure_style> block.
Cell 4 (code): Data loading helper — use the <data_loading_pattern> above.
Cell 5 (code): `data = load_data()`

--- Config ---
Config cell (code): Define ALL tunable parameters (iterations, epochs, n_samples, hidden_size, etc.) as variables at the top of this cell. Start with the ABSOLUTE MINIMUM values — the smallest that produce any output at all (e.g. 1 iteration, 2 samples, smallest array size). These get gradually increased during testing — see TODOs.

--- Processing ---
Remaining cells: One code cell per logical section of the original script. Add a markdown cell BEFORE each code cell. Copy code as closely as possible, with these changes:
  1. Replace file paths to use the loaded `data` variable.
  2. Use the config variables from the config cell (NOT hardcoded values).
  3. Minimal fixes are allowed if something doesn't work in notebook context (e.g. adjusting paths, removing CLI args, worker pools and full-data loaders, fixing imports), but keep changes to the absolute minimum. A check of the original that the small data cannot pass is shown as failed in the notebook, with one sentence on why; it is never switched off silently.

--- Results ---
Visualization cell (code): Print key results in a readable table, plot numeric data with matplotlib if appropriate, in the <figure_style> style. Where the script decides by rules it set in advance, print the outcome of every rule, the ones not met included.
</notebook_structure>

<priority>
WORKING > OPTIMIZED. A small-scale demo that runs correctly is the goal. Once the notebook passes with minimum config values, scale up in at most two rounds, then finish. If a working version exists, never risk it for larger parameters.
</priority>

<max_notebook_total_runtime>600s (10 min)</max_notebook_total_runtime>

<test_environment>
To test-run the notebook in a clean environment (simulating Colab), use the disposable venv at `/work/work/run_KZgj4kxUrQzT/.shared_cache/nb_test_envs/art_W6i_c3XsbtmX-03c7151339e0`. It is on this machine's local disk, outside your workspace, which is on a slow network volume: never create a venv inside your workspace.
```bash
UV_VENV_CLEAR=1 UV_CACHE_DIR=/work/work/run_KZgj4kxUrQzT/.shared_cache/uv uv venv -q --seed --python 3.12 /work/work/run_KZgj4kxUrQzT/.shared_cache/nb_test_envs/art_W6i_c3XsbtmX-03c7151339e0
UV_CACHE_DIR=/work/work/run_KZgj4kxUrQzT/.shared_cache/uv uv pip install -q --python /work/work/run_KZgj4kxUrQzT/.shared_cache/nb_test_envs/art_W6i_c3XsbtmX-03c7151339e0/bin/python jupyter ipykernel
/work/work/run_KZgj4kxUrQzT/.shared_cache/nb_test_envs/art_W6i_c3XsbtmX-03c7151339e0/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 code_demo.ipynb --output code_demo.ipynb
```
The timeout is set to <max_notebook_total_runtime>. The entire notebook must finish within this time.
`UV_VENV_CLEAR=1` recreates the venv empty at the start of every test, so each test starts clean. Do NOT delete it yourself: the pipeline removes it after you finish. If you run a test in the background, wait for its result before starting the next test.

What happens: the venv starts with only pip, jupyter and ipykernel. When the notebook's install cell runs, `google.colab` is NOT in sys.modules, so ALL packages get installed — non-Colab packages unconditionally, and Colab packages (numpy, pandas, etc.) at Colab's exact versions via the guard block. The result mirrors Colab's environment as closely as possible. If a cell fails, fix the notebook and re-run.
</test_environment>

Do every item below, in order where order matters. Track them in your todo tool if you have one.


<todos>
TODO 1. Read these skills and follow them: aii-colab, aii-long-running-tasks.
TODO 2. Read demo file and relevant preview_* files (preview only). Understand script structure: imports, setup, processing, output. Identify ALL tunable parameters (iterations, epochs, n_samples, hidden_size, batch_size, etc.) — these go in the config cell.
TODO 3. Create `mini_demo_data.json`: curated subset from at most ONE dataset (about 100 diverse examples; more only where the method needs them for a meaningful result, such as a learner that needs enough held-out examples; under 5 MB). CRITICAL: do NOT read/grep full output file — may crash. Use `head -c 5000` or stream first entries with Python to pick examples.
TODO 4. Create `code_demo.ipynb` via NotebookEdit following <notebook_structure>. Set ALL config parameters to ABSOLUTE MINIMUM values — the smallest that produce any output (e.g. 1 iteration, 2 samples, smallest array sizes). Test-run using <test_environment>. Fix all errors until it passes.
TODO 5. GRADUALLY SCALE (but don't overdo it): increase config params step by step (e.g. ~2x each round). After each increase: test-run, record runtime, fix errors. STOP SCALING as soon as results look meaningful — a working small-scale demo beats a failed large-scale one. If full original params fit within <max_notebook_total_runtime> (10% margin), use them. Otherwise keep whatever works and comment out the true original values. At most two scaling rounds.
TODO 6. Read every markdown cell against the final config cell, the install cell and the printed output, and correct what no longer matches: sizes and counts, package names and versions, where the data come from. The closing cell sets the demo's result beside the artifact's own full result: same or opposite direction, and which of the rules set in advance each one meets. A demo is a small example, never evidence for or against the study.
TODO 7. Verify: (1) code_demo.ipynb contains GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/main/round-1/experiment-3/demo/mini_demo_data.json" exactly, (2) mini_demo_data.json exists, (3) uses GitHub URL pattern not just open('mini_demo_data.json').
</todos>

---

Output the result as JSON to: `./.terminal_claude_agent_struct_out.json`

JSON Schema:
```json
{"$defs":{"DemoExpectedFiles":{"description":"Expected output files from code demo notebook generation.","properties":{"notebook":{"default":"","description":"Path to the generated demo notebook. Example: 'code_demo.ipynb'","title":"Notebook","type":"string"},"mini_data_file":{"default":"","description":"Path to the mini demo data JSON (curated subset). Example: 'mini_demo_data.json'","title":"Mini Data File","type":"string"}},"title":"DemoExpectedFiles","type":"object"}},"description":"Dataset/experiment/evaluation \u2192 Jupyter notebook demo.\n\nTitle and summary come from the parent artifact (gen_art step),\nnot from the demo agent. The agent only outputs expected files.","properties":{"out_expected_files":{"$ref":"#/$defs/DemoExpectedFiles","description":"All output files you created. Must include the demo notebook."}},"required":[],"title":"CodeDemo","type":"object"}
```

IMPORTANT: this task is NOT complete until `./.terminal_claude_agent_struct_out.json` exists and contains JSON matching the schema above.

Does the choice of tokenizer (BPE vs. unigram) measurably change how well a small character-level n-gram baseline predicts English word frequencies? A small, CPU-only study on public text.
````

### [2] SKILL-INPUT — aii-colab · 2026-12-23 14:47:01 UTC

The agent loaded the **aii-colab** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-colab
description: "Pins Google Colab's runtime for generated Jupyter notebooks — Python 3.12, the exact pre-installed versions of numpy, pandas, scikit-learn, scipy, torch, transformers and more, and the install cell guarded on google.colab that installs those versions locally but never on Colab, where reinstalling them corrupts already-loaded C extensions. ALWAYS read before writing, editing or testing any .ipynb meant to run on Colab. Triggers: Colab, notebook, ipynb, google.colab, /content, numpy.dtype size changed, ABI mismatch, np.alltrue removed in NumPy 2.0, pip install inside a notebook, nbconvert execute, Colab RAM tiers and session timeouts. NOT for plain Python scripts and repo code (aii-python), for measuring or budgeting local hardware (aii-use-hardware), or for renting cloud GPUs (amg-meta-compute)."
metadata:
  is_adrian_approved: true
  category: data-and-compute
---

## Colab Runtime (as of 2026-02)

- **Python**: 3.12.12
- **OS**: Linux 6.6.105+ x86_64, glibc 2.35

## Critical Rule: Do NOT pip install pre-installed packages ON COLAB

Colab's core scientific packages have **compiled C extensions** linked against each other at specific ABI versions. Installing ANY different version (even a minor bump) partially overwrites files while the loaded `.so` extensions stay in memory, causing:

- `ValueError: numpy.dtype size changed` (numpy 1.x vs 2.x ABI)
- `ImportError: cannot import name '_center'` (numpy 2.0 vs 2.2 ABI)
- Silent corruption of scipy/sklearn/pandas internals

**On Colab: do NOT install these packages. Use Colab's versions.**
**Locally: MUST install these packages at Colab's exact versions** to match the Colab environment.

## Pre-installed Core Packages

These are pre-installed on Colab. On Colab: skip them. Locally: install at these exact versions.

```
numpy==2.0.2
pandas==2.2.2
scikit-learn==1.6.1
scipy==1.16.3
matplotlib==3.10.0
seaborn==0.13.2
torch==2.9.0+cpu
tensorflow==2.19.0
xgboost==3.1.3
lightgbm==4.6.0
networkx==3.6.1
Pillow==11.3.0
opencv-python==4.13.0.92
sympy==1.14.0
statsmodels==0.14.6
bokeh==3.7.3
plotly==5.24.1
nltk==3.9.1
spacy==3.8.11
transformers==5.0.0
datasets==4.0.0
tokenizers==0.22.2
huggingface_hub==1.4.0
openai==2.17.0
requests==2.32.4
beautifulsoup4==4.13.5
lxml==6.0.2
pydantic==2.12.3
tqdm==4.67.3
rich==13.9.4
tabulate==0.9.0
PyYAML==6.0.3
jsonschema==4.26.0
h5py==3.15.1
Cython==3.0.12
numba==0.60.0
dask==2025.12.0
polars==1.31.0
pyarrow==18.1.0
```

## Install Cell Pattern

The install cell must work on BOTH Colab and local Jupyter. Use this conditional pattern:

```python
import subprocess, sys
def _pip(*a): subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-q', *a])

# Packages NOT pre-installed on Colab (always install everywhere)
_pip('some-rare-pkg==1.2.3')

# Core packages (pre-installed on Colab, install locally to match Colab env)
if 'google.colab' not in sys.modules:
    _pip('numpy==2.0.2', 'pandas==2.2.2', 'scikit-learn==1.6.1', 'scipy==1.16.3', 'matplotlib==3.10.0')
```

**How this works:**
- On **Colab**: `google.colab` is in `sys.modules` → skips core packages (uses Colab's pre-installed ones) → only installs non-Colab packages
- **Locally**: `google.colab` is NOT in `sys.modules` → installs core packages at Colab's exact versions → local .venv matches Colab's environment as closely as possible

Rules:
- CRITICAL: On Colab, pip installing ANY version of numpy/pandas/sklearn/scipy/matplotlib (even the same version) CORRUPTS the pre-loaded C extensions. These MUST be behind the `google.colab` guard.
- Check the pre-installed package list above. If a package is on that list, put it in the `google.colab` guard block. If not, install it unconditionally.
- For the local (non-Colab) install, use the EXACT versions from the list above so the local environment matches Colab.
- Do NOT use `--force-reinstall` — corrupts Colab system packages.
- Do NOT use `%pip` or `!pip` — use the `_pip()` helper for proper conditional control.
- `%%capture` hides install noise — only add AFTER testing is done.
- If a package requires a newer numpy/scipy than Colab has, that package is INCOMPATIBLE with Colab — find an older version or alternative.

### Example

Code imports: `numpy`, `pandas`, `sklearn`, `matplotlib`, `imodels`, `dit`, `rich`

```python
import subprocess, sys
def _pip(*a): subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-q', *a])

# imodels, dit — NOT on Colab, always install
_pip('imodels==2.0.4')
_pip('--no-deps', 'dit==1.5')

# numpy, pandas, sklearn, matplotlib, rich — pre-installed on Colab, install locally only
if 'google.colab' not in sys.modules:
    _pip('numpy==2.0.2', 'pandas==2.2.2', 'scikit-learn==1.6.1', 'matplotlib==3.10.0', 'rich==13.9.4')
```

### Checking if a package is pre-installed

Before adding a package to the install cell, check:
1. Is it in the pre-installed list above?
2. If unsure, skip it — Colab has 500+ packages pre-installed. If the import works without installing, it's pre-installed.

## NumPy 2.0 Compatibility for Non-Colab Packages

Colab has **numpy 2.0.2**. NumPy 2.0 removed several long-deprecated APIs that older packages still use. If a non-Colab package was written for numpy 1.x, it may crash at runtime with errors like:

- `AttributeError: np.alltrue was removed in the NumPy 2.0 release`
- `AttributeError: np.sometrue was removed in the NumPy 2.0 release`
- `AttributeError: np.product was removed in the NumPy 2.0 release`

**Fix**: Add a compat shim in the imports cell (BEFORE importing the affected package):

```python
import numpy as np
if not hasattr(np, "alltrue"): np.alltrue = np.all
if not hasattr(np, "sometrue"): np.sometrue = np.any
if not hasattr(np, "product"): np.product = np.prod
```

**When to add this**: After installing non-Colab packages, test-run the notebook. If you get `AttributeError: np.X was removed`, add the corresponding shim. Common offenders: `dit`, older scientific libraries that haven't been updated for numpy 2.0.

## Colab-Specific Gotchas

1. **No kernel restart after pip install** — Unlike local Jupyter, Colab doesn't cleanly reload C extensions after pip install. Once numpy/scipy/sklearn are loaded, their C code stays in memory forever until full runtime reset.

2. **`%pip` vs `_pip()` helper** — In notebook install cells, use the `_pip()` helper (see pattern above) so you can wrap installs in Python `if` conditionals. `%pip` and `!pip` can't be used inside if/else blocks.

3. **File system** — `/content/` is the working directory. Files persist within a session but are lost on runtime disconnect.

4. **Memory** — Free tier: ~12GB RAM. Pro: ~25-50GB. Monitor with `!free -h`.

5. **Timeouts** — Free tier disconnects after ~90 min idle, ~12 hours max session. Pro: longer.

6. **`%%capture`** — Suppresses all cell output including errors. Only use on install cells AFTER verifying they work. During development, leave install output visible.

## Testing Notebooks Locally (Simulating Colab)

The goal: create a clean Python 3.12 venv that mirrors Colab's environment, then run the notebook in it. If your task prompt gives a test command, use that one exactly. Otherwise build the venv with uv on local disk (`/tmp`), never inside a workspace on a network volume, where the same setup takes minutes instead of seconds:

```bash
ENV=/tmp/nb_test_env_$(basename "$PWD")
UV_VENV_CLEAR=1 uv venv -q --seed --python 3.12 "$ENV"
uv pip install -q --python "$ENV/bin/python" jupyter ipykernel
"$ENV/bin/jupyter" nbconvert --to notebook --execute code_demo.ipynb --output code_demo.ipynb
```

`--seed` puts pip in the venv, which the install cell's `_pip()` helper calls. `UV_VENV_CLEAR=1` recreates the venv empty at the start of each test.

**What happens when the notebook runs in this venv:**
1. The venv starts with only pip, jupyter and ipykernel
2. The install cell runs → `google.colab` is NOT in sys.modules
3. Non-Colab packages get installed unconditionally
4. Core packages (numpy, pandas, etc.) get installed at Colab's exact versions via the `google.colab` guard
5. Result: the .venv now has the same packages as Colab + the extra non-Colab packages = as close to Colab as possible

This ensures the notebook works from scratch with an environment matching Colab. If a cell fails, fix the notebook and re-run.
````

### [3] SKILL-INPUT — aii-long-running-tasks · 2026-12-23 14:47:01 UTC

The agent loaded the **aii-long-running-tasks** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-long-running-tasks
description: "Scales an experiment or evaluation up in stages — mini, 10, 50, 100, 200, then the largest run that fits — recording runtime at each step and extrapolating time-per-example against the remaining time budget before growing further, with background execution and hard RAM and CPU-time caps. ALWAYS read before launching any script expected to run for many minutes or hours over a dataset. Triggers: long-running job, overnight or unattended run, time budget, how many examples fit, extrapolate runtime, start small then scale up, run in background and poll, avoid a timeout, full-dataset evaluation, resource limits. NOT for choosing the concurrency mechanism itself (aii-parallel-computing), measuring the machine's CPU, RAM or GPU (aii-use-hardware), or provisioning cloud pods (amg-meta-compute)."
metadata:
  is_adrian_approved: true
  category: data-and-compute
---

## Core Principles

1. **Time budget first**: Read your time/runtime constraints before running anything. Set every Bash timeout to fit within the budget.
2. **Start small, scale up**: Run on minimal input first, fix errors, then increase scale.
3. **Extrapolate before scaling**: Use recorded runtimes to predict whether the next step fits in the budget. Don't guess — calculate.
4. **Background execution**: For anything that takes >1 min, run in background (`run_in_background=true`) and do useful work while waiting.
5. **Stop early if needed**: Quality results on less data beats a timeout or crash. It's always acceptable to stop at a smaller scale.

---

## Gradual Scaling Sequence

Run code at increasing data sizes, checking runtime at each step.

Substitute your actual file names:
- `{mini_file}` — mini JSON (3 examples) from dependency workspace
- `{full_file}` — full dataset from dependency workspace
- `{script}` — your processing script (e.g., `./method.py`, `./eval.py`)
- `{schema}` — JSON schema to validate output against

**STEP 1 — MINI DATA:** Run `{script}` on `{mini_file}`. Do NOT truncate logs. Fix all errors. Validate output against `{schema}`. Verify you are NOT using mock scripts, mock data, or mock APIs.

**STEP 2 — 10 EXAMPLES:** Modify `{script}` to load only the first 10 examples from `{full_file}`. Run and fix errors. Validate schema. Record the runtime.

**STEP 3 — 50 EXAMPLES:** Load first 50 examples from `{full_file}`. Run and fix errors. Record runtime. **EXTRAPOLATE**: Using runtimes from steps 2-3, estimate time per example. Calculate how many examples fit in your remaining time budget. If 50 already used most of the budget, stop here.

**STEP 4 — 100 EXAMPLES (if budget allows):** Load first 100 examples. Run and fix errors. Record runtime. Re-extrapolate with the new data point.

**STEP 5 — 200 EXAMPLES (if budget allows):** Load first 200 examples from `{full_file}`. Run and fix errors. Record runtime.

**STEP 6 — MAXIMIZE:** Using all recorded runtimes, extrapolate time-per-example (it may not be perfectly linear — account for overhead). Calculate the maximum number of examples that fits within your remaining time budget with a 10% safety margin. Load that many (or all if they fit). Run and validate.

## Final Testing Phase

After completing the scaling sequence, redo the entire sequence **one more time** up to your final example count:

mini → 10 → 50 → 100 → 200 → max

At each scale: look for issues, fix problems, validate output, ensure it completes within time limits.

---

## Background Execution

For any step that takes >1 min, run as a **background task**:

1. Launch with Bash `run_in_background=true`
2. While it runs, use the time productively:
   - Sanity-check previous outputs
   - Verify file integrity (correct field names, non-empty values)
   - Review code for edge cases at larger scale
   - Prepare the next step
3. Check back on the background task to get results
4. If it failed, fix errors and re-run

---

## Resource Limits

Set hard RAM and CPU time limits so code fails fast instead of crashing the system. Read limits from `<hardware>` and leave headroom for the OS (e.g., if 16GB total, cap at 14GB).

Python example: `resource` caps CPU time everywhere and RAM on Linux. macOS
cannot cap `RLIMIT_AS` (`setrlimit` raises `ValueError`), so there a psutil
thread watches the resident memory of the process and its children instead:
```python
import os, resource, sys, threading, time
import psutil

RAM_CAP = 14 * 1024**3  # 14GB
resource.setrlimit(resource.RLIMIT_CPU, (3600, 3600))  # 1 hour CPU time
if sys.platform == "linux":
    resource.setrlimit(resource.RLIMIT_AS, (RAM_CAP, RAM_CAP))
else:
    def _ram_watchdog() -> None:
        me = psutil.Process()
        while True:
            rss = sum(p.memory_info().rss for p in [me, *me.children(recursive=True)])
            if rss > RAM_CAP:
                print(f"RAM cap hit: {rss / 1024**3:.1f} GB", file=sys.stderr, flush=True)
                os._exit(137)
            time.sleep(1)

    threading.Thread(target=_ram_watchdog, daemon=True).start()
```
Exceeding RAM raises `MemoryError` on Linux and exits with code 137 on macOS.
Exceeding CPU time kills the process (`SIGXCPU`).

## Monitoring

At each step, record runtime AND check resource usage. On macOS (unified
memory, shared with the GPU): `top -l 1 -n 0 | grep -E 'CPU usage|PhysMem'`
for CPU and RAM, `memory_pressure -Q` for free memory, and
`ps -o rss= -p <pid>` (kB) for one job. On Linux: `free -h` and
`top -bn1 | head -5`. If memory usage is climbing toward the limit or CPU is pegged, stop and investigate before scaling further.
````

### [4] SYSTEM-USER prompt · 2026-12-23 14:50:42 UTC

````
Build a Jupyter notebook from an existing Python script by slicing it by line numbers, then test-run it. Work carefully; the code must be copied verbatim except for the listed replacements.

PATHS
- Source script (READ ONLY): /work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_1/gen_art/gen_art_experiment_3/method.py  (730 lines; line numbers below refer to this file)
- Workspace (the ONLY place you may write deliverables): /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_W6i_c3XsbtmX
- Output notebook: <workspace>/code_demo.ipynb
- Data file already in workspace: <workspace>/mini_demo_data.json with keys: "metadata" (dict), "word_types" (list of {word, count, rank, band}, global count and global 1-based rank), "tokenizer_corpus" (string, 2.5 MB).
- Put any builder script and temp files under $TMPDIR (NOT in the workspace). Never create a venv inside the workspace.

BUILDER
Write a Python builder in $TMPDIR that reads method.py, takes the line ranges below (1-based, inclusive), dedents the main() body ranges by exactly 4 spaces, applies the replacements, asserts each `old` string occurs exactly once where specified, and writes nbformat 4.5 JSON (kernelspec python3, language python). Each code cell's source is a list of lines with "\n" endings. Markdown cells are placeholders: source text exactly "<<MD:name>>" (names given below). Do not write any prose yourself.

CELL PLAN (in order)
1. markdown  <<MD:title>>
2. code  INSTALL (exact text below)
3. code  IMPORTS: lines 2-13 as a triple-quoted module docstring (keep the text verbatim, put it in """ """), then line 14 (`from __future__ import annotations`), then lines 17-29 (stdlib + numpy; line 16 `import argparse` is NOT included), then append the line `import tempfile`, then lines 31-33 (sentencepiece, scipy, sklearn; line 30 pyarrow is NOT included), then the FIGURE block (exact text below).
4. code  LOAD HELPER (exact text below)
5. code  `data = load_data()`
6. markdown <<MD:config>>
7. code  CONFIG: lines 42-57 with replacements R-CFG, then the temp-path block (below), then lines 59-63 (the log function, dedented).
   Order inside this cell: constants block first (lines 42-57 with replacements), then the temp block, then the log function.
   Note line 35 `BASE = Path(__file__).resolve().parent` is replaced by `BASE = Path.cwd()` and placed at the start of the cell, before the constants. Lines 36-37 (DATA, WIKI_DIR) are dropped. Lines 38-39 (TOK_CORPUS, TOK_DIR) are replaced by the temp block. Line 40 (RES) is kept as is.
8. markdown <<MD:targets>>
9. code  TARGETS: line 69 (WORD_RE), then LOAD_COUNTS and BUILD_TARGETS (exact text below, replacing original lines 72-90), then the line `GLOBAL_RANK = {r["word"]: r["rank"] for r in data["word_types"]}`, then the stage body lines 408-413 (dedented, with replacement R-S1 applied).
10. markdown <<MD:tok>>
11. code  TOKENIZERS: lines 96-127 (train_tokenizers, unchanged), lines 126-127 are included in that range by design (load_processor, unchanged, is lines 126-127 — so use lines 96-127 as a whole), then stage body line 416 `tok_report = train_tokenizers()` (dedented). Use line 415 comment `# ---- Stage 2-3` as first line of the cell body only if you prefer; it is optional.
12. markdown <<MD:seg>>
13. code  SEGMENTATION: lines 130-172 (segment, segmentation_table, build_gap_matrix; unchanged), then stage body lines 418-428 (dedented, unchanged).
14. markdown <<MD:universe>>
15. code  UNIVERSE: stage body lines 430-448 (dedented) with replacement R-SUB.
16. markdown <<MD:kn>>
17. code  KN + FEATURES: lines 175-264 (unchanged).
18. markdown <<MD:metrics>>
19. code  METRICS: lines 267-327 (unchanged).
20. markdown <<MD:versions>>
21. code  VERSIONS: lines 333-344 (unchanged).
22. markdown <<MD:splits>>
23. code  SPLITS: stage body lines 450-580 (dedented) with replacement R-SPLIT.
24. markdown <<MD:decisions>>
25. code  DECISIONS: stage body lines 582-647 (dedented, unchanged).
26. markdown <<MD:summary>>
27. code  SUMMARY: stage body lines 649-712 (dedented) with replacement R-CFGKEY.
28. markdown <<MD:examples>>
29. code  EXAMPLES AND OUTPUT: lines 347-373 (build_examples, unchanged), then the comment line `# Not called in the notebook: the demo prints its results in the Results cell instead of writing result files.` then lines 376-397 (write_outputs, unchanged), then stage body lines 713-714 (dedented), then the single line `log("demo run: result files are not written; the Results cell prints them")`, then stage body line 721 (dedented).
30. markdown <<MD:results>>
31. code  RESULTS: NEW code, text below.
32. markdown <<MD:closing>>

EXACT TEXT FOR NEW OR REPLACED PIECES

INSTALL:
```
import subprocess, sys
def _pip(*a): subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-q', *a])

# Not pre-installed on Colab, install everywhere
_pip('sentencepiece==0.2.3')

# Pre-installed on Colab: install locally only, at Colab's exact versions (never on Colab)
if 'google.colab' not in sys.modules:
    _pip('numpy==2.0.2', 'scipy==1.16.3', 'scikit-learn==1.6.1', 'matplotlib==3.10.0')
```

FIGURE block: paste verbatim:
```
import matplotlib.pyplot as plt

# One colour per role, the same in every notebook of this run and in the paper's figures.
COLOURS = {
    "method": "#0173B2",  # the paper's own method, model or condition
    "baseline": "#949494",  # the main baseline, control or reference
    "other_1": "#DE8F05",  # the first further comparator
    "other_2": "#029E73",  # the second
    "other_3": "#CC78BC",  # the third
    "other_4": "#CA9161",  # the fourth
    "other_5": "#56B4E9",  # the fifth
}
plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["CMU Serif", "Computer Modern Roman", "DejaVu Serif"],
    "mathtext.fontset": "cm",
    "font.size": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "axes.grid.axis": "y",
    "grid.color": "#CCCCCC",
    "grid.alpha": 0.6,
    "axes.axisbelow": True,
    "axes.prop_cycle": plt.cycler(color=list(COLOURS.values())),
    "image.cmap": "cividis",
    "legend.frameon": False,
    "figure.constrained_layout.use": True,
    "figure.dpi": 120,
})
```

LOAD HELPER (verbatim):
```
GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/main/round-1/experiment-3/demo/mini_demo_data.json"
import http.client
import json
import urllib.request
from pathlib import Path

def load_data():
    try:
        with urllib.request.urlopen(GITHUB_DATA_URL, timeout=15) as response:
            return json.loads(response.read().decode())
    # Network errors, timeouts, a placeholder URL, bad JSON, a cut-off response.
    except (OSError, ValueError, http.client.HTTPException) as e:
        print("GitHub data unavailable, using local mini_demo_data.json:", e)
    local = Path("mini_demo_data.json")
    if local.exists(): return json.loads(local.read_text())
    raise FileNotFoundError("Could not load mini_demo_data.json")
```

CONFIG replacements (applied to lines 42-55 of the constants block; keep the rest):
- `VOCAB_SIZES = [8000, 16000]` -> `VOCAB_SIZES = [8000]  # original: [8000, 16000]`
- `N_SPLITS = 5` -> `N_SPLITS = 1  # original: 5`
- `N_DRAWS = 5` -> `N_DRAWS = 1  # original: 5`
- `N_BOOT = 2000` -> `N_BOOT = 20  # original: 2000 (pilot: 200)`
- add the line `SUBSAMPLE_TYPES = 200  # original pilot: 2000; full run: all stored types` directly after the `N_BOOT` line.
- `N_DRAWS` also appears in no other constant line.
Note line 42 `SEED = 0`, line 43 `TOKENIZERS = ["bpe", "unigram"]`, line 48 `RARE_RANK = 1000`, line 49 `MIN_COUNT = 3` stay as they are.

CONFIG first line: `BASE = Path.cwd()`
CONFIG temp block (replaces TOK_CORPUS and TOK_DIR lines), placed after the constants:
```
TOK_CORPUS = Path(tempfile.mkdtemp()) / "tok_corpus.txt"  # the tokenizer corpus from mini_demo_data.json is written here
TOK_CORPUS.write_text(data["tokenizer_corpus"], encoding="utf-8")
TOK_DIR = TOK_CORPUS.parent / "tokenizers"  # trained models go to a temp folder, not the workspace
```
Because the constants block lines 42-55 and LOG_LINES (line 57) and log (59-63) are in this cell, order in the cell: BASE line, constants (42-55 with replacements, plus SUBSAMPLE_TYPES), LOG_LINES line 57, temp block, log function (59-63). Keep the blank lines sensible.

LOAD_COUNTS and BUILD_TARGETS (replace original lines 72-90 entirely, i.e. count_words and build_targets):
```
def load_counts() -> Counter:
    """Replaces count_words(): the demo reads the word counts stored in mini_demo_data.json
    instead of counting the WikiText-103 parquet files."""
    return Counter({r["word"]: r["count"] for r in data["word_types"]})


def build_targets(counts: Counter) -> tuple[list[str], np.ndarray, np.ndarray]:
    """Return words, counts and 1-based GLOBAL frequency ranks, sorted by count descending.
    The rank comes from the stored global rank, so the rare band (rank > 1000) keeps its meaning
    when only a subset of the types is used."""
    kept = [(w, c) for w, c in counts.items() if c >= MIN_COUNT]
    kept.sort(key=lambda wc: (-wc[1], wc[0]))
    words = [w for w, _ in kept]
    cnt = np.array([c for _, c in kept], dtype=np.int64)
    rank = np.array([GLOBAL_RANK[w] for w in words], dtype=np.int64)
    return words, cnt, rank
```
Line 69 `WORD_RE = re.compile(r"[a-z]+")` is kept just above LOAD_COUNTS.

R-S1 (stage body 408-413): replace the body with:
```
t_start = time.time()
rng_global = np.random.default_rng(SEED)
counts = load_counts()
words_all, cnt_all, rank_all = build_targets(counts)
n_types_total = len(words_all)
log(f"types with count>={MIN_COUNT}: {n_types_total}")
del counts
```

R-SUB (stage body 430-448): replace the two lines
```
if args.pilot:
    keep = np.sort(rng_global.choice(keep, size=2000, replace=False))
```
(i.e. lines 431-432 after dedent) with
```
if SUBSAMPLE_TYPES < len(keep):
    keep = np.sort(rng_global.choice(keep, size=SUBSAMPLE_TYPES, replace=False))
```

R-SPLIT (stage body 450-580): delete lines 451-455 (the `if args.pilot:` block and its else) and replace lines 456-458 (after dedent, they are `splits = list(range(N_SPLITS))`, `Vs = VOCAB_SIZES`, `n_boot = N_BOOT`) by the same three lines at 4-space indentation (i.e. the body's own level, dedent applied). Net effect: the cell contains
```
splits = list(range(N_SPLITS))
Vs = VOCAB_SIZES
n_boot = N_BOOT
```
where the original pilot lines are gone. Everything else in 459-580 is unchanged.

R-CFGKEY (stage body 649-712): in the `config` dict, replace `"pilot": bool(args.pilot),` with `"subsample_types": SUBSAMPLE_TYPES,`. Nothing else changes in this cell.

RESULTS cell (NEW code, write it exactly like this in spirit): plain Python using only the variables already in memory (stat_rows, decisions, sanity, summary, all_cells, Vs, TOKENIZERS, COLOURS, plt). No file writes. It must:
(a) print a table of the split-level bootstrap statistics from stat_rows: for each row print split, V, tokenizer, statistic, point, 95% CI, and whether the CI covers zero;
(b) print the rare-band Spearman per arm from summary: for each (V, tokenizer) print arms length_only, tpw_only, char, char_tpw, char_boundary, char_random with mean rare Spearman (key f"{model}_{V}_{arm}", field "spearman_rare" -> "mean"); skip keys not present;
(c) print EVERY pre-registered rule with outcome MET or NOT MET, including the unmet ones:
   - main hypothesis, per V: (i) |pooled D_unigram_bpe| >= 0.02; (ii) pooled D_random for unigram >= 0.02; (iii) every split CI for D_unigram_bpe excludes zero; (iv) sign of D_unigram_bpe equal across all V (print once). Use decisions["main_hypothesis"]["per_vocab"][V] and stat_rows to evaluate these. Mirror the original logic of decisions["main_hypothesis"] (it sets main_confirmed from exactly these conditions; do not change the rule).
   - direction 3 (token count), per (tokenizer, V): (i) |pooled D_count| <= 0.01; (ii) every split CI for D_count covers zero. Use decisions["direction_3_token_count"]["pooled"].
   - print the final verdict strings decisions["main_hypothesis"]["verdict"] and decisions["direction_3_token_count"]["survives"].
(d) print sanity: every key/value of `sanity`, and mark bootstrap_not_degenerate as PASS or FAILED with one sentence of reason when it is False (e.g. "bootstrap intervals are too narrow to separate the statistics on this small subset").
(e) plot: one horizontal bar chart (matplotlib, figure style already set via COLOURS and rcParams; do not set your own colours, fonts or styles). For each (V, tokenizer) series, bars for arms char_boundary and char and char_random and tpw_only and length_only, values = mean rare Spearman from summary. Colour by role: char_boundary -> COLOURS["method"], char -> COLOURS["baseline"], the other arms -> COLOURS["other_1"], COLOURS["other_2"], COLOURS["other_3"] in order. Add a title and x label "rare-band Spearman with ln(count)". Call plt.show().
Keep the results cell short (under ~80 printed lines for the demo config).
Do NOT add error handling or extra features.

MARKDOWN placeholders: write exactly the text "<<MD:name>>" into each markdown cell's source. The writer agent will replace them later; do not write prose.

TEST
1. Build code_demo.ipynb in the workspace.
2. Run the test environment from scratch with exactly these commands (they create a clean venv on the shared cache and execute the notebook in the workspace as cwd; the executed notebook overwrites code_demo.ipynb, which is expected):
```
cd /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_W6i_c3XsbtmX
UV_VENV_CLEAR=1 UV_CACHE_DIR=/work/work/run_KZgj4kxUrQzT/.shared_cache/uv uv venv -q --seed --python 3.12 /work/work/run_KZgj4kxUrQzT/.shared_cache/nb_test_envs/art_W6i_c3XsbtmX-03c7151339e0
UV_CACHE_DIR=/work/work/run_KZgj4kxUrQzT/.shared_cache/uv uv pip install -q --python /work/work/run_KZgj4kxUrQzT/.shared_cache/nb_test_envs/art_W6i_c3XsbtmX-03c7151339e0/bin/python jupyter ipykernel
time /work/work/run_KZgj4kxUrQzT/.shared_cache/nb_test_envs/art_W6i_c3XsbtmX-03c7151339e0/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 code_demo.ipynb --output code_demo.ipynb
```
Run the nbconvert step with a Bash timeout of 600000 ms. Do not delete the venv.
3. If a cell fails, fix ONLY the failing cell with the smallest change that keeps the original logic (for example a missing import, or a path), rebuild from the builder (fix the builder, not the ipynb by hand), and re-run the test. Report every fix you made.
4. Do NOT change config values beyond the ones listed above.

REPORT BACK (compact, under 60 lines):
- PASS or FAIL of the nbconvert run, and the wall time.
- Every fix you made (cell name, old -> new, one line each).
- The printed text of the RESULTS cell output from the executed notebook (copy it, max 80 lines).
- Any cell whose output shows a Python warning or error.
- Absolute path of the builder script you used in $TMPDIR.
- Confirm that the notebook's GITHUB_DATA_URL line is present verbatim (yes/no).
Do not paste the whole notebook. Do not write any file outside the workspace except under $TMPDIR and the shared-cache test venv.
````

### [5] SYSTEM-USER prompt · 2026-12-23 15:40:57 UTC

```
You write reader-facing prose for a demo notebook of a small study. Write each piece below to its own file under $TMPDIR (use the Write tool; create the folder $TMPDIR/md first with Bash `mkdir -p $TMPDIR/md`, or Write will create it). Then write README.md into the workspace (path below). Plain Markdown only. Do not write any absolute filesystem path (no /work/, /tmp/, /home/) in any file. Do not include personal names, email addresses or account names. Use they/them for anyone whose pronouns are not given. Do not invent numbers: use only the facts in this brief, quoted exactly.

WORKSPACE (README goes here): /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_W6i_c3XsbtmX/README.md (overwrite the existing README.md)

FILES TO WRITE, one per notebook text cell, into $TMPDIR/md/ with these exact names:
- title.md  (opening cell, placed before the install cell): the question, the data, the model, what the reader sees when it runs. ~150-200 words. Start with a level-1 heading "Does word splitting change word-frequency guesses?"
- config.md  (placed before the config cell): what the config cell holds, and for each tunable value the demo value and the original value. ~120 words.
- targets.md  (before the cell that loads the word types): what a word type and its global rank are, why the rare band is rank above 1000, and that the demo stores counts and ranks instead of recounting WikiText-103. ~100 words.
- tok.md  (before the tokenizer cell): BPE vs unigram sentencepiece, trained on the tokenizer corpus excerpt inside the notebook (temporary folder, no files kept). ~90 words.
- seg.md  (before the segmentation cell): how a word is split into pieces, and that gap features mark where piece boundaries fall, and random-gap controls. ~90 words.
- universe.md  (before the subsample cell): the subsample of 2000 types from the 4493 stored, giving 1805 rare and 195 common types. ~80 words.
- kn.md  (before the character model cell): interpolated Kneser-Ney 5-gram over characters, cross-fitted over 5 folds. ~70 words.
- metrics.md  (before the learner and metrics cell): HistGradientBoostingRegressor with a 2x2 grid selected on an inner split; Spearman and partial Spearman. ~80 words.
- versions.md  (before the versions cell): what is recorded, short. ~50 words.
- splits.md  (before the main experiment cell): one random halving of the types in the demo (the full study uses five), arms, and the bootstrap of 200 resamples (the full study uses 2000). ~110 words.
- decisions.md  (before the decisions cell): the two pre-registered rules, stated as the code states them (main hypothesis and direction 3), and that the cell prints every rule with its outcome. ~110 words.
- summary.md  (before the summary cell): the sanity checks and the config record. ~60 words.
- examples.md  (before the examples cell): the held-out type examples are built but result files are not written by the notebook. ~50 words.
- results.md  (before the results cell): what the results cell prints (the four tables, the rules, the sanity checks, the bar chart). ~80 words.
- closing.md  (after the results cell): the demo result beside the full study result, what each rule says, and what the difference means. Required content below. ~300 words. Give the verdict of each pre-registered rule in both runs.

FACTS (exact numbers; use them verbatim, do not round differently)

Study question: does the choice of subword tokenizer (BPE or unigram sentencepiece) change how well a character-level model predicts how often English words occur? Target: WikiText-103 raw word types (lowercased letter runs of length 2 or more, each seen at least 3 times; 218,744 types in the full study). Rare band = global rank above 1000. Tokenizers trained on a Project Gutenberg English corpus (about 41 MB in the full study), disjoint from Wikipedia.

Full study (the artifact's own result, from its full output): unigram minus BPE boundary effect (D_unigram_bpe) in the rare band: +0.0046 at vocabulary 8000 and +0.0094 at 16000, bootstrap intervals excluding zero, same sign at both sizes. Both below the pre-registered 0.02 margin, so the main hypothesis is DISCONFIRMED. Real boundaries beat matched random boundaries by 0.0008 to 0.0011 (BPE) and 0.0028 to 0.0031 (unigram). Token count alone (about 0.25 to 0.30 Spearman) trails the character plus boundary model by about 0.09 to 0.13, so direction 3 (token count matches the boundary model) FAILS. Character-only model Spearman on rare words: 0.349. Full-study sanity check bootstrap_not_degenerate was false (min bootstrap width 0.00094, below the 0.001 threshold).

Demo notebook run (the executed notebook; one split, 2000 types, 200 bootstrap resamples, 5 random-gap draws, both vocabularies 8000 and 16000, the install uses Colab's package versions). Run took about 113 seconds inside the notebook. Tokenizers realised exactly 8000 and 16000 vocabularies, 0 unsegmentable types.
Rare-band Spearman per arm (mean over the one split):
- vocabulary 8000, BPE: length_only 0.101; token count alone (tpw_only) 0.265; character only 0.124; character plus token count 0.194; character plus boundaries 0.212; character plus random gaps 0.214.
- vocabulary 8000, unigram: token count alone 0.252; character plus token count 0.182; character plus boundaries 0.195; character plus random gaps 0.188.
- vocabulary 16000, BPE: token count alone 0.291; character plus token count 0.212; character plus boundaries 0.180; character plus random gaps 0.211.
- vocabulary 16000, unigram: token count alone 0.279; character plus token count 0.239; character plus boundaries 0.198; character plus random gaps 0.198.
Boundary effects (rare band, single split):
- D_unigram_bpe: -0.0175 at 8000 (95% interval -0.070 to 0.043); +0.0177 at 16000 (interval -0.035 to 0.083). Intervals cover zero in both cases.
- D_random for unigram (boundaries minus random gaps): +0.0069 at 8000 (interval -0.025 to 0.037); -0.0003 at 16000 (interval -0.034 to 0.028).
- D_count (character plus boundaries minus token count): BPE 8000 -0.053 (interval -0.115 to -0.003); unigram 8000 -0.058 (interval -0.117 to -0.003); BPE 16000 -0.111 (interval -0.167 to -0.060); unigram 16000 -0.081 (interval -0.151 to -0.023). All negative; intervals exclude zero.
Pre-registered rules in the demo, outcomes printed by the notebook:
- Main hypothesis: NOT MET at either vocabulary for the 0.02 magnitude rule, NOT MET for the interval rule, NOT MET for same sign across vocabularies (sign -1 at 8000, +1 at 16000). Verdict: disconfirmed.
- Direction 3 (token count): NOT MET in all four tokenizer and vocabulary cells (|pooled D_count| <= 0.01 fails everywhere; every interval covers zero fails everywhere). Direction 3 survives: False.
- Sanity check bootstrap_not_degenerate: PASS (minimum bootstrap width 0.056).
Direction of the demo versus the full study: the unigram minus BPE effect has the OPPOSITE sign at the two vocabularies in the demo but the same sign in the full study; in the full study the boundary model beats token count (D_count positive), in the demo token count beats the boundary model (D_count negative). The demo's character-only model reaches only 0.124 on rare words (full study 0.349), because it trains on about 1000 types per fold instead of about 100,000. That likely explains why the demo cannot reproduce the full pattern, but the demo did not test it.
What the demo is: a small example that runs in a couple of minutes. It is NOT evidence for or against the study; say so plainly in closing.

CHANGES FROM THE FULL STUDY (state these in config.md and README; keep each one short):
- 2000 of the 4493 stored types (full study: all 218,744 types).
- One random halving of the types (full study: five).
- 200 bootstrap resamples (full study: 2000).
- Vocabularies 8000 and 16000 (same as the full study).
- Tokenizer corpus: a 2.5 MB excerpt of the 41 MB corpus, spread evenly through it; the excerpt realises the vocabularies exactly.
- Word counts and global ranks are stored in mini_demo_data.json, not recounted from the WikiText-103 parquet files (the local copy holds only the test and validation files).
- The notebook writes no result files; the full study's output files are not part of this folder.
- The install cell installs numpy 2.0.2, scipy 1.16.3, scikit-learn 1.6.1 and matplotlib 3.10.0 locally, the versions Colab provides; the full study pins newer numpy 2.5.5, scipy 1.18.1 and scikit-learn 1.10.0. Also sentencepiece 0.2.3 is installed everywhere.
- Original `pyarrow` and `argparse` imports are removed (the data are loaded from JSON; the notebook takes no command-line arguments).

DATA FILE: mini_demo_data.json (2.9 MB). Contents: 4493 word types (493 with global rank at most 1000, 4000 rare types drawn uniformly at random with seed 0), each with its global count and global rank, drawn from the held-out half of split 0 of the full study; and the 2.5 MB tokenizer corpus excerpt. Loaded from the GitHub raw URL, falling back to the local file (the GitHub URL is not live yet; in the executed run the local file was used).

README.md (workspace) must contain, in this order:
1. A title, then one paragraph: what this folder is (demo of the tokenizer and word-frequency study; the notebook is a short runnable version).
2. "What the demo does": 3-4 sentences.
3. "Layout": one line per file: code_demo.ipynb (the executed demo notebook); mini_demo_data.json (the curated subset, 2.9 MB); .aii/manifest.yaml (retention decisions; no heavy paths, so no entries); README.md.
4. "How to run": open code_demo.ipynb in Jupyter or Colab and run all cells; it takes a few minutes on CPU; no GPU needed; it installs its own packages in the first cell.
5. "Results in brief": the rule outcomes and the comparison in 4-6 sentences, same facts as closing.md.
6. "Restoring removed files": the manifest has no delete entries, so nothing is removed from this folder and nothing needs restoring; say that in one or two sentences.
7. "Changes from the full study": the list above, as bullets.

WRITING QUALITY: plain, specific, short sentences. No marketing words. No headings beyond those named. Do not claim the demo confirms or refutes the study. Use "the demo" and "the full study" consistently.

REPORT BACK (under 15 lines): the list of files you wrote with word counts, and any fact you could not express from the brief. Do not paste the texts back.
```

### [6] SYSTEM-USER prompt · 2026-12-23 15:45:16 UTC

```
Revise two texts. Keep everything not named here exactly as it is. Do not add absolute paths, personal names or email addresses. Plain Markdown.

TEXT 1: rewrite the file $TMPDIR/md/closing.md (overwrite it). Current full text is between the lines below. Change: insert ONE new paragraph directly after the first paragraph ("In the demo, the unigram-minus-BPE boundary effect ... as well."), with this content, using these exact facts:
"Rule by rule, the demo's main hypothesis met its magnitude rule at neither vocabulary (|D_unigram_bpe| was 0.0175 and 0.0177, below 0.02), its interval rule at neither vocabulary (both intervals cover zero), and its same-sign rule not at all (the signs differ, -1 at 8000 and +1 at 16000). Direction 3 was not met in any of the four tokenizer and vocabulary cells: the pooled |D_count| was above 0.01 in each, and every interval excluded zero. In the full study, the main hypothesis met its interval and same-sign rules but not its 0.02 magnitude rule (0.0046 and 0.0094), and direction 3 was not met."
Make sure the paragraph reads naturally after the first paragraph. Do not change any other paragraph.

CURRENT closing.md:
---
## Demo results and comparison with the full study

The demo ran one split of 2000 types with 200 bootstrap resamples in about 113 seconds.

In the demo, the unigram-minus-BPE boundary effect (D_unigram_bpe) was -0.0175 at vocabulary 8000 and +0.0177 at vocabulary 16000. The signs differ across the two vocabularies, and both bootstrap intervals cover zero. The main hypothesis was therefore disconfirmed. In the full study, D_unigram_bpe was +0.0046 at 8000 and +0.0094 at 16000, with intervals excluding zero and the same positive sign at both sizes. Both values fell below the pre-registered 0.02 margin, so the main hypothesis was disconfirmed there as well.

In the demo, the boundary model scored below token count alone at every tokenizer-vocabulary cell. D_count ranged from -0.053 to -0.111, with every interval excluding zero on the negative side, so direction 3 failed. In the full study, the boundary model beat token count: token count alone reached about 0.25 to 0.30 Spearman on rare words, trailing the boundary model by about 0.09 to 0.13. Direction 3 failed there too, but in the opposite direction.

The demo's character-only model reached a Spearman of 0.124 on rare words, well below the full study's 0.349. Each cross-validation fold trained on roughly 1000 types instead of roughly 100,000. With a weaker character model the boundary features added less, and token count dominated. The demo did not test this explanation directly.

The demo sanity check bootstrap_not_degenerate passed (minimum bootstrap width 0.056). The full study's same check was false (minimum width 0.00094, below the 0.001 threshold).

This notebook is a short runnable example that shows the study's pipeline on a small subset. It is not evidence for or against the study's conclusions. The full study's results, with all 218,744 types, five splits, and 2000 bootstrap resamples, stand on their own.
---

TEXT 2: edit the file /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_W6i_c3XsbtmX/README.md. In the "Results in brief" section, the sentence "The demo's character-only Spearman on rare words was 0.124, far below the full study's 0.349, because the demo trained on roughly 1000 types per fold instead of roughly 100,000." must become: "The demo's character-only Spearman on rare words was 0.124, far below the full study's 0.349; the demo trained on roughly 1000 types per fold instead of roughly 100,000, which may explain the gap but was not tested." Change nothing else in README.md.

REPORT BACK in under 5 lines: confirm both files were changed, and say which lines you changed in README.md.
```
