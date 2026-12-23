# gen_demo_art_experiment_4 — report_results

> Phase: `gen_paper_repo` · `gen_demo_art`
> Run: `gen_paper_repo_335c74a8229e` — Unigram tokenization does not substantially improve word-frequency prediction over BPE
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_demo_art_experiment_4` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-12-23 14:47:13 UTC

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
Your workspace: `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_J3CbJciWjz78`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_J3CbJciWjz78/`:
GOOD: `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_J3CbJciWjz78/file.py`, `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_J3CbJciWjz78/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace

Put downloads, unpacked archives, caches and intermediate files in `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_J3CbJciWjz78/scratch/`. A folder named `scratch` is never kept, anywhere: whatever a later step or a reader needs goes elsewhere in the workspace.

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
id: art_J3CbJciWjz78
type: experiment
title: Tokenizer choice and word frequency prediction on WikiText-103
summary: >-
  The artifact asks how the choice between BPE and unigram tokenization affects the prediction of corpus word frequency (log
  count of rare English types in WikiText-103 raw train). The design crosses two text sizes (10 MB, 50 MB), four vocabulary
  sizes (4k to 32k), and two learners (ridge regression and histogram gradient boosting), yielding 16 cells. Each cell evaluates
  the Spearman correlation between predicted and observed log frequency on held-out rare types, using a cross-fitted split
  that removes scored types from the tokenizer training text. A paired bootstrap (2000 resamples) over held-out items gives
  95 percent intervals. The decision rule, fixed before scoring, requires every cell to show a unigram-minus-BPE advantage
  of at least +0.02 with bootstrap lower bound above zero and consistent sign. The result is NULL: 13 of 16 cells are negative
  and 3 are positive. Only one cell passes (50 MB, vocabulary 32,000, ridge, +0.0297, interval +0.0260 to +0.0332). Gradient
  boosting is negative in all eight of its cells, between -0.0030 and -0.0305. Caveats: the frequency construct is corpus
  count, not a human familiarity norm; the corpus is English WikiText-103 only; bootstrap intervals cover item resampling
  only.
workspace_path: >-
  /work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_2/gen_art/gen_art_experiment_4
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
Raw data URL: https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/main/round-2/experiment-4/demo/mini_demo_data.json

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
GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/main/round-2/experiment-4/demo/mini_demo_data.json"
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
To test-run the notebook in a clean environment (simulating Colab), use the disposable venv at `/work/work/run_KZgj4kxUrQzT/.shared_cache/nb_test_envs/art_J3CbJciWjz78-47a10023de40`. It is on this machine's local disk, outside your workspace, which is on a slow network volume: never create a venv inside your workspace.
```bash
UV_VENV_CLEAR=1 UV_CACHE_DIR=/work/work/run_KZgj4kxUrQzT/.shared_cache/uv uv venv -q --seed --python 3.12 /work/work/run_KZgj4kxUrQzT/.shared_cache/nb_test_envs/art_J3CbJciWjz78-47a10023de40
UV_CACHE_DIR=/work/work/run_KZgj4kxUrQzT/.shared_cache/uv uv pip install -q --python /work/work/run_KZgj4kxUrQzT/.shared_cache/nb_test_envs/art_J3CbJciWjz78-47a10023de40/bin/python jupyter ipykernel
/work/work/run_KZgj4kxUrQzT/.shared_cache/nb_test_envs/art_J3CbJciWjz78-47a10023de40/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 code_demo.ipynb --output code_demo.ipynb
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
TODO 7. Verify: (1) code_demo.ipynb contains GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/main/round-2/experiment-4/demo/mini_demo_data.json" exactly, (2) mini_demo_data.json exists, (3) uses GitHub URL pattern not just open('mini_demo_data.json').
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

### [2] SKILL-INPUT — aii-colab · 2026-12-23 14:47:17 UTC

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

### [3] SKILL-INPUT — aii-long-running-tasks · 2026-12-23 14:47:17 UTC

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

### [4] SYSTEM-USER prompt · 2026-12-23 14:48:45 UTC

```
Write the reader-facing markdown cells for a Jupyter demo notebook that runs a small version of a research pipeline. Write the result as a JSON file at:
/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_J3CbJciWjz78/scratch/md_cells.json

The file must be a JSON object mapping each key below to a markdown string (use \n for line breaks inside the strings, valid JSON only). Keys and what each cell must cover:

- "title": Cell 1. Title, then what the artifact does: the question (does the choice between BPE and unigram sentencepiece tokenization change how well a character 5-gram Kneser-Ney baseline predicts corpus word frequency, measured as Spearman correlation on held-out rare word types, WikiText-103 raw train), the design (2 corpus sizes x 4 vocab sizes x 2 learners = 16 cells, cross-fitted halves so scored types are removed from tokenizer training text, paired bootstrap 95% intervals), the decision rule fixed in advance (every cell needs mean unigram-minus-BPE >= +0.02, bootstrap lower bound > 0, same sign throughout; otherwise NULL), and the full result (NULL: 13 of 16 cells negative, 3 positive, only 50 MB / vocab 32,000 / ridge passes at +0.0297, CI +0.0260 to +0.0332; all 8 gradient-boosting cells negative). Then say what this demo does differently: it runs on a curated 1.5 MB slice of the corpus (about 3,300 lines from the first Hugging Face shard, file mini_demo_data.json), with a reduced grid set in the config cell, so its numbers are NOT the study's numbers and are not evidence for or against it. Say the full run needs the complete corpus and the full grid, and that the code is the original method.py split into cells.
- "config": Explains the config cell: every tunable parameter lives there; the demo starts from the smallest values that produce output; the full-run values are written in comments next to them; the sizes keep their original labels (10MB, 50MB) but the demo corpus is smaller so the byte limits are scaled down, and say why. Keep it to what the variables are; do not state specific numbers beyond these: the full-run values are sizes 10 MB and 50 MB, vocab sizes 4000, 8000, 16000, 32000, two halves, 2000 bootstrap resamples, 5 random-cut seeds.
- "types": Corpus counting, word types, and the split. Word type = maximal lowercase [a-z]+ run, length >= 2, corpus count >= 3; rank by count; common band rank <= 1000, rare band rank > 1000; stratified split into two halves with RandomState(0).
- "tokenizer_text": For each held-out half, the corpus with that half's rare types removed, then sentencepiece BPE and unigram models trained on a small and a large prefix of that text. Note the one documented deviation: only the rare held-out types are removed, because removing all held-out types removed about 45% of text.
- "letter_score": Character 5-gram interpolated Kneser-Ney style LM with absolute discounting 0.75; mean character log-probability per letter; out-of-fold for training-side rows.
- "segmentation_features": How each tokenizer segments each word; feature sets a (length and piece count), b (a plus letter score), c (b plus boundary indicators from the tokenizer), d (b plus random cuts matched on piece count, averaged over seeds); the boundary-gain control.
- "learners_bootstrap": Ridge and histogram gradient boosting; inner 80/20 split to pick the setting; Spearman on held-out rare types; paired bootstrap over held-out items (rank-once approximation, stated as a deviation); point estimates use exact Spearman.
- "run_half": Trains the tokenizers for one half and one size/vocab pair, fits each feature set, and scores it on held-out rare types.
- "summary_decision": Cell summaries and the decision function: the per-cell mean unigram-minus-BPE, bootstrap interval, and pass/fail for the margin+CI rule; the decide() function returns CONFIRMED, NULL, or INCOMPLETE when a grid cell is missing (which the demo always is, because it runs a reduced grid).
- "grid": The main loop over sizes, vocabs and halves; writes results/method_out.json and results/config_and_decision_rule.json (the latter is written before any scoring, as in the original).
- "results_intro": Introduces the results cell: a table of every cell with its rule outcome, including the cells that fail, and a plot of the unigram-minus-BPE differences with intervals. Say the rule outcome for each cell is printed whether it passes or not.
- "results_close": LEAVE THIS KEY OUT for now (I will request it later after the run).

Rules for the writer: plain, precise English; no hype; no claims that the demo confirms or refutes the study; do not invent numbers; mention the construct is corpus frequency (log count), not a human familiarity norm; do not include any personal information, paths to the author's machine, or emails. Do not write any code. Open the source to check facts: /work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_2/gen_art/gen_art_experiment_4/method.py (docstring and functions) and /work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_2/gen_art/gen_art_experiment_4/README.md (Design, Result, Deviations sections). Keep each cell 60-250 words. Verify the file parses as JSON after writing (python3 -c "import json;json.load(open(PATH))"). Reply with only "done" and the list of keys written.
```

### [5] SYSTEM-USER prompt · 2026-12-23 14:54:15 UTC

````
Build a Jupyter demo notebook and test it. Work only inside the workspace W=/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_J3CbJciWjz78 (absolute paths; never write outside it; never create a venv inside it). Do not delete any venv yourself.

INPUTS (read only):
- Original script: /work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_2/gen_art/gen_art_experiment_4/method.py (639 lines). Copy its code as closely as possible; do not rewrite functions or change algorithms.
- Markdown texts: W/scratch/md_cells.json (JSON object; keys title, config, types, tokenizer_text, letter_score, segmentation_features, learners_bootstrap, run_half, summary_decision, grid, results_intro). Use them verbatim as markdown cells. Do not edit their wording.
- Demo corpus: W/mini_demo_data.json, already made: {"metadata": {...}, "examples": [{"text": line}, ...]} (3269 lines, 1.5 MB of WikiText-103 text).
- Helper to write the notebook: write it as W/scratch/build_nb.py using nbformat (install nbformat in your test venv if needed, or write the JSON directly). Output: W/code_demo.ipynb.

OUTPUT: W/code_demo.ipynb, plus W/results/ produced by the run. Do not put any other reader-facing prose in the notebook.

NOTEBOOK CELLS, IN ORDER:
1. markdown: md_cells["title"]
2. code: install cell. Exactly:
```
import subprocess, sys
def _pip(*a): subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-q', *a])

# Not pre-installed on Colab: always install
_pip('loguru==0.8.0', 'sentencepiece==0.2.3')

# Pre-installed on Colab: install locally only, at Colab's exact versions
if 'google.colab' not in sys.modules:
    _pip('numpy==2.0.2', 'pyarrow==18.1.0', 'scipy==1.16.3', 'scikit-learn==1.6.1', 'matplotlib==3.10.0')
```
3. code: original imports (method.py lines 18-35 verbatim, including `import pyarrow.parquet as pq`), then the matplotlib figure-style block below verbatim:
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
Also add `import numpy as np` etc. only if already in the original imports (it is).
4. code: data loading helper, verbatim from this pattern:
```
GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/main/round-2/experiment-4/demo/mini_demo_data.json"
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
5. code: `data = load_Data()` -> write `data = load_data()` exactly.
6. markdown: md_cells["config"]
7. code: CONFIG cell. Contains the original constants from method.py lines 46-60 (WORD_RE, MIN_LEN, MIN_COUNT, COMMON_RANK, ORDER, DISC, ALPHABET_SIZE, KINDS, RIDGE_GRID, HGB_GRID, TOKS, BOUND_K, MB, DECISION_MARGIN, CI_LEVEL) verbatim, then these demo settings, with the full-run values in a comment after each:
```
SIZES_MB = {"10MB": 0.25, "50MB": 0.5}   # full run: {"10MB": 10, "50MB": 50}; demo corpus is 1.5 MB, so the byte limits are scaled
VOCABS = [4000]                           # full run: [4000, 8000, 16000, 32000]
HALVES = [0]                              # full run: [0, 1]
N_BOOT = 200                              # bootstrap resamples; full run 2000
N_SEEDS = 1                               # random-cut seeds; full run 5
SCRATCH = Path.cwd() / "scratch"  # (not kept; see README)
```
Paths: WS = Path.cwd(); SCR = WS/"scratch"; TEXT, MODELS, CACHE, RES=WS/"results", LOGS=WS/"logs" as in the original (drop DATA; drop `pathlib.Path(__file__)`).
8. markdown: md_cells["types"]; code: corpus-reading and types/split functions. Take original functions iter_lines, count_types, build_types, split_halves verbatim EXCEPT iter_lines, which becomes:
```
def iter_lines():
    """Yield stripped non-empty lines of the demo corpus (the loaded data), in order."""
    for ex in data["examples"]:
        for line in ex["text"].split("\n"):
            s = line.strip()
            if s:
                yield s
```
9. markdown: md_cells["tokenizer_text"]; code: write_tokenizer_text generalised to the SIZES_MB dict. Original behaviour: write the largest size file while streaming the corpus with held-out rare types replaced by a space, stop at the limit; the smaller files are byte prefixes cut at a newline; verify zero leakage in the largest file; write removal stats json. Keep the body, the per-file names TEXT/f"h{h}_{size_name}.txt" (run_half reads that name), the leak assertion and the removal_h{h}.json write. Signature: write_tokenizer_text(h, words, half, rare, sizes) where sizes = {name: int(mb*MB)} from SIZES_MB; largest byte limit is the streaming limit. Skip writing if all files exist (as original).
10. markdown: md_cells["letter_score"]; code: CharKN class and letter_scores verbatim.
11. markdown: md_cells["segmentation_features"]; code: bfeat, segment, random_cuts verbatim.
12. markdown: md_cells["learners_bootstrap"]; code: make_model, fit_predict, spear, select_cfg, boot_derived verbatim.
13. markdown: md_cells["run_half"]; code: run_half verbatim.
14. markdown: md_cells["summary_decision"]; code: cell_summary, decide, write_method_out verbatim.
15. markdown: md_cells["grid"]; code: main() with argparse removed: replace the argparse block with the config values (sizes = list(SIZES_MB), vocabs = VOCABS, halves = HALVES, args.boot -> N_BOOT, args.seeds -> N_SEEDS, mini flag removed, no `--mini` branch: drop the mini branches). In main, `write_tokenizer_text(h, words, half, rare)` becomes write_tokenizer_text(h, words, half, rare, {k: int(v*MB) for k,v in SIZES_MB.items()}). Replace `if __name__ == "__main__": main()` with a plain call `main()` in its own final code cell? No: keep the call inside this same cell as the last line `main()`. Logger: logger.remove(); logger.add(sys.stdout, level="INFO"); logger.add(LOGS/"run.log", ...) as in the original, minus the mini variant.
16. markdown: md_cells["results_intro"]; code (new, the visualization cell): read RES/"method_out.json" and print a table with one row per cell: size, vocab, learner, unigram-minus-BPE mean, 95% CI, and the three sub-rules of the decision (mean >= DECISION_MARGIN: True/False; CI lower bound > 0: True/False; sign). Print EVERY cell, passing or not. Then print the decision verdict and the missing-cells list from the file's decision field. Then a matplotlib plot: horizontal bars or points of the unigram-minus-BPE mean per cell with error bars from the CI; colour signed values with plt.cm.RdBu_r normalised about 0 (use the figure-style defaults; no other fonts or sizes), draw a vertical line at 0 and at DECISION_MARGIN. Use `plt.show()`. If the cell list is empty, print that and skip the plot.
17. (later, not now) results_close markdown: leave it out.

KEEP ORIGINAL LOGIC. Allowed fixes only: replacing `__file__`, DATA/parquet reading (iter_lines), argparse, the 10MB/50MB sizes (via SIZES_MB), and anything that fails in notebook context. Do not add error handling. Do not rename functions or variables beyond the above. Keep the original comments.

TESTING: Round 0 (the config above as written) must pass. Test with the environment command, exactly:
```
UV_VENV_CLEAR=1 UV_CACHE_DIR=/work/work/run_KZgj4kxUrQzT/.shared_cache/uv uv venv -q --seed --python 3.12 /work/work/run_KZgj4kxUrQzT/.shared_cache/nb_test_envs/art_J3CbJciWjz78-47a10023de40
UV_CACHE_DIR=/work/work/run_KZgj4kxUrQzT/.shared_cache/uv uv pip install -q --python /work/work/run_KZgj4kxUrQzT/.shared_cache/nb_test_envs/art_J3CbJciWjz78-47a10023de40/bin/python jupyter ipykernel
cd W && /work/work/run_KZgj4kxUrQzT/.shared_cache/nb_test_envs/art_J3CbJciWjz78-47a10023de40/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 code_demo.ipynb --output code_demo.ipynb
```
Run the nbconvert step with a Bash timeout of 600000 ms; if it could take longer, run it in the background with PID tracking (`cmd & PID=$!`; `wait $PID`). Never kill processes by name. If a cell errors, fix the notebook code and rerun; report each error and fix in one line each.

Do not stop at the first error. After Round 0 passes, report the runtime (wall clock of the nbconvert step) and the printed results table (the table text only). Then Round 1: set SIZES_MB = {"10MB": 0.5, "50MB": 1.5}, VOCABS = [4000, 8000], HALVES = [0, 1], N_BOOT = 500, N_SEEDS = 2 in the config cell, and rerun with the same test command (delete W/results and W/scratch/cache, W/scratch/text, W/scratch/models first so the run starts clean; never delete anything else). Report the runtime and the result table again. If Round 1 runtime is under 300 s, stop there; else keep Round 1 values and report runtime. Do not add further rounds. Leave the final round's config in the notebook.

Also make sure: the notebook contains exactly the string GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/main/round-2/experiment-4/demo/mini_demo_data.json".

REPORT (keep it short, under 300 words): final config values, runtime per round, whether each round passed, any deviation from the original you made (one line each), the path of the notebook, and the printed results table. Do not paste raw logs. Also do not write README or any prose.
````

### [6] SYSTEM-USER prompt · 2026-12-23 15:15:24 UTC

```
Write two pieces of reader-facing text for a demo of a research artifact. Workspace (cwd for the README): /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_J3CbJciWjz78

FACTS.
- Original study (artifact): does the choice of tokenizer, BPE vs unigram sentencepiece, change how well a character 5-gram Kneser-Ney letter score plus segmentation features predicts corpus word frequency (log count, WikiText-103 raw train, rare word types, Spearman on held-out items)? Design: 2 corpus sizes (10 MB, 50 MB) x 4 vocab sizes (4k, 8k, 16k, 32k) x 2 learners (ridge, histogram gradient boosting) = 16 cells, two cross-fitted halves, paired bootstrap 2000 resamples. Decision rule fixed in advance: CONFIRMED only if every cell has mean unigram-minus-BPE >= +0.02, bootstrap 95% lower bound > 0, and one sign throughout. Full result: NULL. 13 of 16 cells negative, 3 positive; only 50 MB / 32k / ridge passes (+0.0297, CI +0.0260 to +0.0332). All 8 gradient-boosting cells are negative (-0.0030 to -0.0305).
- The demo (notebook code_demo.ipynb, cell-by-cell version of the original method.py): uses a curated 1.5 MB, 3,269-line slice of the first WikiText-103 shard (mini_demo_data.json, sampled every 60th non-empty line). Config actually run: size labels 10MB and 50MB with byte limits 0.5 MB and 1.5 MB (the demo corpus is smaller), vocab sizes 4000 and 8000 only, both halves, 500 bootstrap resamples, 2 random-cut seeds. So 8 of 16 cells were run; the 8 vocab-16000 and vocab-32000 cells are missing, so the demo's decision verdict is INCOMPLETE (not CONFIRMED and not NULL). Run time about 157 s on a 2-vCPU CPU-only machine (the notebook's limit is 600 s).
- Demo printed results (unigram minus BPE, mean over halves; 95% paired bootstrap interval; margin rule met: mean >= +0.02; CI rule met: lower bound > 0):
  10MB 4000 ridge +0.0394 [+0.0210, +0.0563] margin True, CI True
  10MB 4000 hgb +0.0030 [-0.0192, +0.0234] margin False, CI False
  10MB 8000 ridge +0.0297 [+0.0136, +0.0455] True, True
  10MB 8000 hgb +0.0516 [+0.0332, +0.0708] True, True
  50MB 4000 ridge +0.0574 [+0.0361, +0.0773] True, True
  50MB 4000 hgb +0.0249 [+0.0040, +0.0483] True, True
  50MB 8000 ridge +0.0511 [+0.0339, +0.0692] True, True
  50MB 8000 hgb +0.0869 [+0.0645, +0.1091] True, True
  Sign: all 8 run cells positive. 7 of 8 pass both sub-rules.
- Read the notebook if you need exact wording: /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_J3CbJciWjz78/code_demo.ipynb (markdown cells) and /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_J3CbJciWjz78/README.md (old draft, to be replaced).

TASK 1: write /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_J3CbJciWjz78/scratch/close_cell.md : the closing markdown cell for the notebook (60-150 words). It must say, in plain words: the demo's direction (all 8 cells it ran are positive, unigram above BPE) is the OPPOSITE of the full study's majority (13 of 16 negative); the full study's one passing cell is not reproduced here because the demo does not run that cell; which of the rules set in advance the demo meets (margin and CI for 7 of 8 run cells, the hgb 10MB 4000 cell fails both; the all-cells-present and single-sign rule cannot be checked on the demo since 8 cells are missing, so the verdict is INCOMPLETE); and that the demo is a small example, never evidence for or against the study. Do not hedge the facts into vagueness; do not write numbers not listed above.

TASK 2: write /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_J3CbJciWjz78/README.md (this is the GitHub-style README of the workspace folder, 250-500 words). Sections: what was done (the notebook is the original method.py split into cells, with the same logic and reduced demo config; the data file is a curated slice); layout (one line each): code_demo.ipynb, mini_demo_data.json, results/ (method_out.json, config_and_decision_rule.json, predictions_*.npz per size, vocab and half, about 250 KB each, kept in this repository), logs/run.log, tools/make_mini.py (builds mini_demo_data.json from the WikiText-103 first shard), tools/build_nb.py (builds the notebook from the markdown texts), scratch/ (tokenizer text, sentencepiece models, caches; not kept); how to run (open code_demo.ipynb in Jupyter or Colab and run all cells; on Colab the GitHub copy of mini_demo_data.json is used when available, otherwise the local file); the demo's printed results (the table above, shortened to one sentence plus the verdict); a section titled exactly "Restoring removed files" that says: scratch/ is regenerable by running `jupyter nbconvert --to notebook --execute code_demo.ipynb --output code_demo.ipynb` from this folder (about 3 minutes on a 2-vCPU CPU-only machine, after `pip` installs the packages in the notebook's install cell; the notebook downloads nothing except the install packages); tools/make_mini.py needs the WikiText-103 train shard, which is downloaded with `curl -sL -o scratch/data/train-00000.parquet https://huggingface.co/datasets/Salesforce/wikitext/resolve/main/wikitext-103-raw-v1/train-00000-of-00002.parquet`. State the limits: one corpus (English), corpus frequency as the construct (not a human norm), demo not evidence. The README must not include any absolute server path, e-mail address, or user name. Use only relative paths.

Keep the notebook's results and file paths relative. Reply with only "done" and the two paths.
```
