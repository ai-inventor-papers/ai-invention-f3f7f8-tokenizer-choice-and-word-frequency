# gen_demo_art_experiment_2 — report_results

> Phase: `gen_paper_repo` · `gen_demo_art`
> Run: `run_zN-FaQtCzg-4` — BPE versus unigram tokenization changes character-model word-frequency predictions by small amounts whose sign varies with design
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_demo_art_experiment_2` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-12-23 02:54:36 UTC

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
Your workspace: `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_Z0mnFASLt1PZ`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_Z0mnFASLt1PZ/`:
GOOD: `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_Z0mnFASLt1PZ/file.py`, `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_Z0mnFASLt1PZ/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace

Put downloads, unpacked archives, caches and intermediate files in `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_Z0mnFASLt1PZ/scratch/`. A folder named `scratch` is never kept, anywhere: whatever a later step or a reader needs goes elsewhere in the workspace.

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

DELEGATION RULE. You have these subagents on one ladder, cheapest rung first: `local` (free, our own model) and `haiku`. Start each with the Agent tool (subagent_type set to its name). Delegate by default: experiment work (script authoring, environment/package installs, execution, polling/waiting, retries and test reruns), file writes and mechanical edits (creating or rewriting code, scripts, configs and multi-edit changes from your brief), and routine Bash, file and code searches, sweeps and verbose log scans go to them. Ask for compact summaries and artifact paths, not raw logs. Start every piece on `local`. Check each result yourself against the brief (run the test, open the file); the subagent's own report is not the check. Go up one rung (`haiku`) only when the rung below it failed that check, and send the same brief with what failed added. Never skip a rung, and never start a higher one because a piece looks hard. The one exception: a rung that is unavailable, times out or gives no answer is down for the rest of this step, so this piece and the later ones start on the next rung, or with you when it was `haiku`. A usage-limit, rate-limit or overload error is not a failed check and never a reason to go up. Run at most 2 subagents at once. When `haiku` fails its check too, do the piece yourself (you are at least as strong) or split it. Begin the description of every call that is not `local` with the rung's reason, for example "haiku: local missed 2 of 5 files". The decisions, the design, the interpretation of concise results and the final judgement stay yours; keep base64 image reads and steps that need them here. Prose for readers still goes to `writer`, next steps to `consult`, where the step has them.

WRITING RULE. You never write reader-facing prose yourself. Every piece of text a reader will see (summaries, abstracts, titles, descriptions, captions, report and README text, and any change to such text) is written by the `writer` subagent: start it with the Agent tool (subagent_type "writer"), give it the facts, the numbers, the audience and the file or field the text is for, and use the text it returns verbatim. To change text, brief the writer with the old text and the change, never edit the wording yourself. Code, data, JSON structure, file names and identifiers are yours, not the writer's.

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
id: art_Z0mnFASLt1PZ
type: experiment
title: Tokenizer choice and word-frequency prediction
summary: >-
  This artifact tests whether the choice of subword tokenizer changes how well a small character-level n-gram model predicts
  English word frequencies. The corpus is WikiText-103 (training split, about 83.7 million words after normalisation to lowercase
  a-z words); articles are split into two halves, one used to train the tokenizers and count token frequencies, the other
  used to count the target word frequencies. Eight tokenizers (BPE and unigram SentencePiece models at vocabulary sizes 4000,
  8000, 16000 and 32000) add boundary features to an interpolated Kneser-Ney character 6-gram baseline with ridge regression.
  Controls are a random-segmentation baseline with the same piece count per word and a tokens-per-word-only model. On 99,359
  held-out test word types in the rare band (rank beyond 1000), the baseline reaches Spearman 0.348; boundary features raise
  it to 0.363 to 0.484, but the random-segmentation control matches the gain in all eight cells. The pre-registered 8-cell
  Spearman between the power-law alignment R squared and the rare-word gain is -0.714 (exact permutation p = 0.977 one-sided,
  0.058 two-sided), and the R squared values differ by less than 0.01, so the statistic is reported as not identifiable at
  this size. The results are limited to English Wikipedia text and eight cells.
workspace_path: >-
  /work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_1/gen_art/gen_art_experiment_2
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
Repo URL: https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency
Raw data URL: https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/main/round-1/experiment-2/demo/mini_demo_data.json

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
GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/main/round-1/experiment-2/demo/mini_demo_data.json"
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
    "method": "#56B4E9",  # the paper's own method, model or condition
    "baseline": "#949494",  # the main baseline, control or reference
    "other_1": "#CA9161",  # the first further comparator
    "other_2": "#029E73",  # the second
    "other_3": "#0173B2",  # the third
    "other_4": "#DE8F05",  # the fourth
    "other_5": "#CC78BC",  # the fifth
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
  3. Minimal fixes are allowed if something doesn't work in notebook context (e.g. adjusting paths, removing CLI args, fixing imports), but keep changes to the absolute minimum.

--- Results ---
Visualization cell (code): Print key results in a readable table, plot numeric data with matplotlib if appropriate, in the <figure_style> style.
</notebook_structure>

<priority>
WORKING > OPTIMIZED. A small-scale demo that runs correctly is the goal. Once the notebook passes with minimum config values, scale up only if time permits — do NOT spend multiple retries chasing larger parameters. If a working version exists, finish and move on.
</priority>

<max_notebook_total_runtime>600s (10 min)</max_notebook_total_runtime>

<test_environment>
To test-run the notebook in a clean environment (simulating Colab), use the disposable venv at `/work/work/run_zN-FaQtCzg-4/.shared_cache/nb_test_envs/art_Z0mnFASLt1PZ-407e6dd0f257`. It is on this machine's local disk, outside your workspace, which is on a slow network volume: never create a venv inside your workspace.
```bash
UV_VENV_CLEAR=1 UV_CACHE_DIR=/work/work/run_zN-FaQtCzg-4/.shared_cache/uv uv venv -q --seed --python 3.12 /work/work/run_zN-FaQtCzg-4/.shared_cache/nb_test_envs/art_Z0mnFASLt1PZ-407e6dd0f257
UV_CACHE_DIR=/work/work/run_zN-FaQtCzg-4/.shared_cache/uv uv pip install -q --python /work/work/run_zN-FaQtCzg-4/.shared_cache/nb_test_envs/art_Z0mnFASLt1PZ-407e6dd0f257/bin/python jupyter ipykernel
/work/work/run_zN-FaQtCzg-4/.shared_cache/nb_test_envs/art_Z0mnFASLt1PZ-407e6dd0f257/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 code_demo.ipynb --output code_demo.ipynb
```
The timeout is set to <max_notebook_total_runtime>. The entire notebook must finish within this time.
`UV_VENV_CLEAR=1` recreates the venv empty at the start of every test, so each test starts clean. Do NOT delete it yourself: the pipeline removes it after you finish. If you run a test in the background, wait for its result before starting the next test.

What happens: the venv starts with only pip, jupyter and ipykernel. When the notebook's install cell runs, `google.colab` is NOT in sys.modules, so ALL packages get installed — non-Colab packages unconditionally, and Colab packages (numpy, pandas, etc.) at Colab's exact versions via the guard block. The result mirrors Colab's environment as closely as possible. If a cell fails, fix the notebook and re-run.
</test_environment>

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.


<todos>
TODO 1. Read and STRICTLY follow these skills: aii-colab, aii-long-running-tasks.
TODO 2. Read demo file and relevant preview_* files (preview only). Understand script structure: imports, setup, processing, output. Identify ALL tunable parameters (iterations, epochs, n_samples, hidden_size, batch_size, etc.) — these go in the config cell.
TODO 3. Create `mini_demo_data.json`: curated subset from at most ONE dataset (no more than 100 diverse examples). CRITICAL: do NOT read/grep full output file — may crash. Use `head -c 5000` or stream first entries with Python to pick examples.
TODO 4. Create `code_demo.ipynb` via NotebookEdit following <notebook_structure>. Set ALL config parameters to ABSOLUTE MINIMUM values — the smallest that produce any output (e.g. 1 iteration, 2 samples, smallest array sizes). Test-run using <test_environment>. Fix all errors until it passes.
TODO 5. GRADUALLY SCALE (but don't overdo it): increase config params step by step (e.g. ~2x each round). After each increase: test-run, record runtime, fix errors. STOP SCALING as soon as results look meaningful — a working small-scale demo beats a failed large-scale one. If full original params fit within <max_notebook_total_runtime> (10% margin), use them. Otherwise keep whatever works and comment out the true original values. Do NOT spend more than 2-3 scaling rounds.
TODO 6. Verify: (1) code_demo.ipynb contains GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/main/round-1/experiment-2/demo/mini_demo_data.json" exactly, (2) mini_demo_data.json exists, (3) uses GitHub URL pattern not just open('mini_demo_data.json').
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

### [2] SKILL-INPUT — aii-colab · 2026-12-23 02:54:38 UTC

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

### [3] SKILL-INPUT — aii-long-running-tasks · 2026-12-23 02:54:38 UTC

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

### [4] SYSTEM-USER prompt · 2026-12-23 02:55:50 UTC

```
Write reader-facing Jupyter markdown cell texts for a demo notebook. Write the result as a JSON file at /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_Z0mnFASLt1PZ/scratch/md_texts.json, a JSON object mapping each key below to its markdown string (use GitHub markdown, plain sentences, no emojis, no invented numbers, no claims about results because the run has not happened yet). Keep each cell short (2-6 sentences, or a short bullet list where it helps). Keys and what each cell covers:

- "title": Title and description of the whole notebook. Title: "Tokenizer choice and word-frequency prediction". Question: does the choice of subword tokenizer (BPE versus unigram SentencePiece) change how well a small character n-gram model predicts English word frequencies, and does the tokenizer's power-law fit (alignment R squared) predict the gain its boundary features add? CPU-only, public text (WikiText-103, English Wikipedia).
- "install": Explains the install cell: installs the non-Colab package sentencepiece; core packages are installed at Colab's versions only when running outside Colab.
- "imports": Explains the imports cell and the plotting style block.
- "data_loading": Explains that the notebook loads mini_demo_data.json from GitHub, with a local fallback; the file holds 100 whole WikiText-103 training articles (raw lines, headings kept).
- "config": Explains the config cell: all tunable parameters live here; the defaults are the smallest that run quickly; the study's original values (8 cells, 1000 bootstrap resamples, full WikiText-103 with 83.7 million words) are noted in comments and are far beyond a 10-minute CPU run.
- "corpus_split": Explains splitting the 100 articles into two halves by word count with a fixed seed: half A trains tokenizers and gives alignment counts, half B gives word-type counts. A word is a maximal run of lowercase a-z letters after lowercasing.
- "tokenizer_text": Explains building the tokenizer training text and the alignment text from half A, and the leakage check that all tokenizer text comes from half A.
- "type_split": Explains counting word types in half B (types with count at least 2), ranking them, splitting them into a rare band (rank beyond 1000, the band the study reports) and the rest, and splitting into train and test types with no overlap.
- "tokenizer_training": Explains training the BPE and unigram SentencePiece tokenizers at each vocabulary size in the config.
- "kn_baseline": Explains the interpolated Kneser-Ney character model: its order and discount are chosen on a dev split of training types, then frozen, and a ridge regression on word-length features gives the baseline prediction of log10 word frequency.
- "cell_features": Explains the per-tokenizer-cell job: alignment statistic (power-law fit of token-count rank-frequency, R squared), boundary features from the tokenizer segmentation, and two controls: random segmentation with the same number of pieces (several seeds) and tokens-per-word only.
- "bootstrap": Explains the bootstrap over test types, stratified by band, with the same resample indices for every condition, giving 95% intervals for the rare-band gain.
- "statistics": Explains the pre-registered measure: Spearman correlation across the tokenizer cells between alignment R squared and the rare-band gain, with an exact permutation p value over all orderings of the cells, and the fallback identifiability rule.
- "results": Explains the closing results table and figure.
- "interpretation": LEAVE OUT (written later).

Return to the caller only the path of the JSON file and the number of keys written.
```

### [5] SYSTEM-USER prompt · 2026-12-23 02:56:10 UTC

```
Create the file /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_Z0mnFASLt1PZ/mini_demo_data.json. Work only inside that workspace directory; never write anywhere else. Use absolute paths. Use `uv` for any Python environment (create one inside the workspace's scratch folder or use the system python3 with pyarrow if already importable; if pyarrow is missing run `uv venv /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_Z0mnFASLt1PZ/scratch/venv --python 3.12` and `uv pip install --python <that venv>/bin/python pyarrow`; set UV_CACHE_DIR=/work/work/run_zN-FaQtCzg-4/.shared_cache/uv).

Steps:
1. Download the first training shard of WikiText-103 raw into <workspace>/scratch/wt103/train-00000-of-00002.parquet, unless it already exists and is non-empty. URL: https://huggingface.co/datasets/Salesforce/wikitext/resolve/main/wikitext-103-raw-v1/train-00000-of-00002.parquet (use curl -sL -o). If the download fails, report the error and stop.
2. Read the parquet column "text" (a list of lines; WikiText raw lines, including empty strings and headings like " = Title = ").
3. Split into articles: a new article starts at a line that satisfies is_heading: line.startswith(" = ") and not line.startswith(" = =") and line.rstrip().endswith(" ="). Lines before the first heading are dropped. Keep the raw lines (no normalisation) for each article, including the heading line and empty lines, in order.
4. Keep only articles with at least one word, where words are re.findall(r"[a-z]+", line.lower()) over all lines of the article.
5. Choose exactly 100 articles spread evenly across the list of kept articles: indices = numpy linspace(0, n-1, 100) rounded to int, unique. Record their original article indices.
6. Write JSON (UTF-8, indent=1 is fine, ensure_ascii=False) with this exact structure:
{
  "metadata": {
    "dataset": "WikiText-103 (Salesforce/wikitext, wikitext-103-raw-v1), train split, first shard",
    "description": "100 whole articles spread evenly over the first training shard. Each example is one article: its raw lines in order, headings included.",
    "source_shard": "train-00000-of-00002.parquet",
    "n_articles_in_shard": <kept count>,
    "selected_article_indices": [..100 ints..],
    "n_words_total": <total [a-z]+ words across the 100 articles>
  },
  "datasets": [
    {
      "dataset": "WikiText-103 train articles",
      "examples": [
        {"input": "<heading title with the surrounding ' = ' stripped>", "text": ["raw line", "raw line", ...]}
        ... 100 items in order ...
      ]
    }
  ]
}
7. Verify: the file loads with json.load, has exactly 100 examples, each example's text is a non-empty list of strings, and the file size is under 5 MB. Print the file size and n_words_total.
8. Delete the downloaded shard folder <workspace>/scratch/wt103 and the venv if you created one under scratch, so that scratch/ holds nothing afterwards (rm of named files/dirs only).

Report back in at most 6 lines: the output path, file size in bytes, n_articles, n_words_total, and whether verification passed. Do not paste the data.
```

### [6] SYSTEM-USER prompt · 2026-12-23 03:05:10 UTC

````
Write reader-facing Jupyter markdown cell texts for a demo notebook. Do NOT write any file. Return the result as one JSON object in your final reply (inside a ```json block), mapping each key below to its markdown string. Use GitHub markdown, plain sentences, no emojis, no invented numbers, no claims about results (the run has not happened yet). Keep each cell short (2-6 sentences, or a short bullet list where it helps).

Keys and what each cell covers:
- "title": Title and description of the whole notebook. Title: "Tokenizer choice and word-frequency prediction". Question: does the choice of subword tokenizer (BPE versus unigram SentencePiece) change how well a small character n-gram model predicts English word frequencies, and does the tokenizer's power-law fit (alignment R squared) predict the gain its boundary features add? CPU-only, public text (WikiText-103, English Wikipedia).
- "install": The install cell installs sentencepiece, which is not on Colab; the core scientific packages are installed at Colab's exact versions only when the notebook runs outside Colab.
- "imports": The imports cell, and the plotting style block that sets one colour per role.
- "data_loading": The notebook loads mini_demo_data.json from GitHub with a local fallback; the file holds 100 whole WikiText-103 training articles (raw lines, headings kept).
- "config": All tunable parameters live here; defaults are the smallest that run quickly; the study's original values (8 tokenizer cells, 1000 bootstrap resamples, full WikiText-103 of about 83.7 million words) are noted in comments and are far beyond a 10-minute CPU run.
- "corpus_split": The 100 articles are split into two halves by word count with a fixed seed: half A trains tokenizers and gives alignment counts, half B gives word-type counts. A word is a maximal run of lowercase a-z letters after lowercasing.
- "tokenizer_text": Building the tokenizer training text and the alignment text from half A, with a leakage check that all tokenizer text comes from half A.
- "type_split": Counting word types in half B (count at least 2), ranking them, marking the rare band (rank beyond 1000) and the rest, and splitting into train and test types with no overlap.
- "tokenizer_training": Training BPE and unigram SentencePiece tokenizers at each vocabulary size in the config.
- "kn_baseline": The interpolated Kneser-Ney character model: order and discount chosen on a dev split of training types, then frozen; a ridge regression on word-length and model features gives the baseline prediction of log10 word frequency.
- "cell_features": The per-tokenizer-cell job: the alignment statistic (power-law fit of token-count rank-frequency, R squared), boundary features from the tokenizer segmentation, and two controls: random segmentation with the same number of pieces (several seeds) and tokens-per-word only.
- "bootstrap": The bootstrap over test types, stratified by band, with the same resample indices for every condition, giving 95% intervals for the rare-band gain.
- "statistics": The pre-registered measure: Spearman correlation across tokenizer cells between alignment R squared and the rare-band gain, with an exact permutation p value over all orderings of the cells, and the identifiability fallback rule.
- "results": The closing results table and figure.

Your final reply must contain only the JSON block.
````

### [7] SYSTEM-USER prompt · 2026-12-23 03:07:12 UTC

````
GOAL: create /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_Z0mnFASLt1PZ/code_demo.ipynb (a Jupyter notebook, nbformat 4, python3 kernel) that converts the original script /work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/method.py into notebook cells with MINIMAL code changes. Read method.py first (it is 890 lines). Write files only inside the workspace (the directory above); the original script is read-only, do not modify it. Use absolute paths. Do not use or create any venv inside the workspace.

The workspace already contains mini_demo_data.json (100 WikiText-103 articles, format: {"metadata":{...}, "datasets":[{"dataset":..., "examples":[{"input": title, "text": [raw lines]} x100]}]}). Do not change it.

NOTEBOOK CELL PLAN (in this order). Markdown cells are given in the MARKDOWN block below; use those strings verbatim as the markdown cell source for the keys named. Code cells:

1. [markdown: title] 
2. [markdown: install] then CODE install cell, exactly:
```python
import subprocess, sys
def _pip(*a): subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-q', *a])

# sentencepiece is NOT pre-installed on Colab: always install
_pip('sentencepiece==0.2.3')

# Core packages (pre-installed on Colab, install locally to match Colab env)
if 'google.colab' not in sys.modules:
    _pip('numpy==2.0.2', 'scipy==1.16.3', 'matplotlib==3.10.0')
```
3. [markdown: imports] then CODE imports cell: the original import block of method.py (lines 14-36 without the `import pyarrow.parquet as pq` line and without the os.environ BLAS loop changes: keep the BLAS env loop as is, it is original), add `import re` (used by load_articles), then the figure-style block verbatim from this brief (below, FIGURE STYLE). Put `import matplotlib.pyplot as plt` in the figure block as given.
4. [markdown: data_loading] then CODE: GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/main/round-1/experiment-2/demo/mini_demo_data.json" followed by the load_data helper exactly as given (see LOADER block below). The helper imports `http.client`, `urllib.request`, `json`, `Path`.
5. CODE: `data = load_data()`
6. [markdown: config] then CODE config cell (see CONFIG block below).
7. Processing cells, each preceded by a markdown cell with the key listed. Each code cell is the ORIGINAL code of method.py for that section, DEDENTED out of main() (main() no longer exists; the body becomes top-level code). Sections, by the original line numbers of method.py:
   a. key "tokenizer_text"? NO — use these keys in this order: 
   - setup (lines 627-638 of main minus the args/--finalize/--worker branches, plus the dirs mkdir and setup_logging and t_start/checks and the synthetic check at lines 634-638). Markdown key: "corpus_split" is for the split section; for the setup part put NO markdown: merge setup into the cell with split.
   - "corpus_split": original main lines 640-668 (STEP 1 data), with `arts = load_articles("train")` replaced by `arts = load_articles(data["datasets"][0]["examples"])`.
   - "tokenizer_text": original lines 670-689.
   - "type_split": original lines 691-732 (count types, split, leakage check).
   - "tokenizer_training": original lines 734-743 but NOT the spawn process: replace with `train_times = train_tokenizers(cfg, tok_file)` (train_tokenizers already writes train_times.json and returns times). Remove the spawn/get_context lines.
   - "kn_baseline": original lines 745-771.
   - "cell_features": original lines 772-830? NO: lines 772-780 (shared state; state pickling removed: keep `_G.update(...)`, drop the pickle lines 775-777, keep `state_path = None` no, drop state_path), then the run_workers replacement (below), then `done = run_workers("cell", None, cfg)` and `cell_res = [...]` lines 779-781, then point estimates lines 783-808. Put the whole thing under the markdown key "cell_features".
   - "bootstrap": original lines 811-831 (run_workers("boot", None, cfg) etc.).
   - "statistics": original lines 833-852 with the fix below (permutation count).
   - "results": original lines 854-885 (build result object, write output json, checks, logging). Then the visualization cell (see VIZ) also under "results".
   The markdown key "config", "data_loading", "imports", "install", "title" are used before their cells as described. You may add the key "kn_baseline" etc. exactly as the keys dictate; if a section has no key, use the nearest key.

MINIMAL FIXES (these are the ONLY allowed changes beyond dedent/split; list any others you make):
   (i) Replace `WS = Path(__file__).resolve().parent` with `WS = Path.cwd() / "demo_run"`. All outputs go to WS (so under demo_run/). Do not use any directory named `scratch` anywhere: in the cfg below use `WS / "work"` instead of `WS / "scratch"` everywhere (cfg["scratch"]=WS/"work", the sub dirs "preds", "cell", "boot" etc. stay as in the original code). In the original code `DATA_DIR = WS / "scratch" / "wt103"` is removed (the parquet is no longer used). Also in the original `cell_job` the path is cfg["scratch"]/"preds"; keep.
   (ii) load_articles(examples): replace the body so it iterates over the examples list: for each example, start a new article `cur = []`, append it to `arts`, then for each line in example["text"], `words = pat.findall(line.lower())` with `pat = re.compile(r"[a-z]+")`, and if words: cur.append(" ".join(words)). Keep the docstring and the error check removed. Keep is_heading (unused now, leave it defined).
   (iii) make_cfg is removed: replace by the config cell (below) which defines cfg as a dict with the same keys as original make_cfg(mini=False) branch: mini=False, pool_words=None, align_words=ALIGN_WORDS, count_words=COUNT_WORDS, tok_words=TOK_WORDS, n_boot=N_BOOT, workers=1, scratch=WS/"work", tokdir=WS/"work"/"tokenizers", results_dir=WS/"results", out_json=WS/"results"/"demo_method_out.json", log=WS/"logs"/"run.log", checks=WS/"logs"/"checks.log".
   (iv) run_workers: replace the subprocess version with an in-process version with the same signature, defined in the CONFIG cell or the cell_features cell, that does:
```python
def run_workers(kind: str, state_path, cfg: dict) -> dict:
    """In-notebook replacement for the subprocess workers: runs one job per cell sequentially."""
    out_dir = cfg["scratch"] / kind
    out_dir.mkdir(parents=True, exist_ok=True)
    done = {}
    for mt, V in CELLS:
        tag = f"{mt}_{V}"
        if kind == "cell":
            out = out_dir / f"{tag}.json"
            out.write_text(json.dumps(cell_job((mt, V)), default=float))
        else:
            out = out_dir / f"{tag}.npy"
            np.save(out, boot_job((mt, V)))
        done[tag] = out
        log.info("%s %s done", kind, tag)
    return done
```
   The original `_G` mechanism is kept: `_G.update(cfg=cfg, ...)` in the cell_features code. Do not use multiprocessing.
   (v) In the statistics cell: the original `checks.append(f"(e) permutation count = {nperm} PASS" if nperm == 40320 else f"(e) permutation count {nperm} FAIL")` and `assert nperm == 40320` must use `math.factorial(len(CELLS))` instead of 40320. The check in perm_stats uses factorial already (keep as is).
   (vi) CELLS: in the config cell, define `VOCAB_SIZES` and `CELLS = [(mt, v) for mt in ("bpe", "unigram") for v in VOCAB_SIZES]`. The original line 41 CELLS is removed (replaced by this definition in config). The original 8-cell design is VOCAB_SIZES = [4000, 8000, 16000, 32000]. Keep the original comment in a comment line.
   (vii) Remove the argparse/--finalize/--worker/--mini/--skip-train code entirely and remove `if __name__ == "__main__":` and main(). The `build_schema_doc` function is kept unchanged, and `load_test_items` and `--finalize` are removed (not needed).
   (viii) The synthetic check: keep. The `perm_stats`, `partial_corr` helpers stay in the helper cell.
   (ix) `log` in train_tokenizers: unchanged.
   (x) Helper functions (everything from line 40s-520s of method.py, i.e. ROOT_SEED, CELLS constants, ALPHAS, N_SEEDS_RANDOM, N_FOLDS, RANK_CUT, KN_ORDERS, KN_DISCOUNTS, _G, log, CharKN, kn_perplexity, kn_crossfit, ridge_fit, ridge_cv_predict, spearman, segment, random_cuts, marked, bfeat, cell_job, boot_job, setup_logging, is_heading, load_articles, take_words, n_words, powerlaw_fit, perm_stats, partial_corr, train_tokenizers, build_schema_doc): these go into ONE code cell called "helpers" placed after the config cell and BEFORE the processing cells, with NO markdown key (use markdown: "The helper functions below are copied unchanged from method.py; they are the same statistics, models and output schema.") — add that as a markdown cell right before the helper cell, not in the MARKDOWN block. Keep their bodies unchanged except the fixes above (CELLS and N_FOLDS definitions move to config where they are constants; keep the names identical). Remove `from scipy.stats import rankdata` ONLY if unused — it is used; keep. Also `load_test_items` is removed.

   Split of constants: the config cell defines: ROOT_SEED=0, VOCAB_SIZES, CELLS, ALPHAS, N_SEEDS_RANDOM=5, N_FOLDS=5, RANK_CUT=1000, KN_ORDERS=(3,4,5,6), KN_DISCOUNTS=(0.5,0.75,0.9), N_BOOT, ALIGN_WORDS, COUNT_WORDS, TOK_WORDS, WS, cfg. Note ALIGN_WORDS / COUNT_WORDS / TOK_WORDS are word counts or None (None = all words). Comment each with the original value (for example `# original full run: 5_000_000`, `# original: 10_000_000`, `# original: 1000 bootstrap resamples`, `# original: 4000, 8000, 16000, 32000`).

CONFIG CELL demo values for the FIRST test (absolute minimum): VOCAB_SIZES=[4000], N_BOOT=2, ALIGN_WORDS=20000, TOK_WORDS=20000, COUNT_WORDS=None. Test. Then SCALE (do at most 3 rounds, each a full nbconvert run, record the wall time of each run from `time`):
   round 2: VOCAB_SIZES=[4000, 8000], N_BOOT=50, ALIGN_WORDS=None, TOK_WORDS=None.
   round 3: VOCAB_SIZES=[4000, 8000, 16000, 32000] if it trains without error on this data (sentencepiece may fail with a vocabulary too large for the data; if so, keep the largest vocab that works and report which failed), N_BOOT=200.
   Stop scaling as soon as any round fails or the time for that round exceeds 300 s, and keep the last successful config. The notebook must run end to end in under 480 s on this machine, measured with the test command below. If round 3 fails, keep round 2.

TEST COMMAND (run from inside the workspace directory, as the cwd):
```
cd /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_Z0mnFASLt1PZ
UV_VENV_CLEAR=1 UV_CACHE_DIR=/work/work/run_zN-FaQtCzg-4/.shared_cache/uv uv venv -q --seed --python 3.12 /work/work/run_zN-FaQtCzg-4/.shared_cache/nb_test_envs/art_Z0mnFASLt1PZ-407e6dd0f257
UV_CACHE_DIR=/work/work/run_zN-FaQtCzg-4/.shared_cache/uv uv pip install -q --python /work/work/run_zN-FaQtCzg-4/.shared_cache/nb_test_envs/art_Z0mnFASLt1PZ-407e6dd0f257/bin/python jupyter ipykernel
time /work/work/run_zN-FaQtCzg-4/.shared_cache/nb_test_envs/art_Z0mnFASLt1PZ-407e6dd0f257/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 code_demo.ipynb --output code_demo.ipynb
```
The first command recreates the venv each time; the env is installed in test 1 (install cell runs there and installs packages from the internet; may take several minutes; this is expected). Run the test commands in the background if they take more than 2 minutes, and wait for the result. Do NOT delete the venv. Run one test at a time. On error: read the traceback in the nbconvert output (the executed notebook code_demo.ipynb contains the error output in the failing cell), fix the notebook, re-run. Do not change the algorithms.

The notebook writes results to <workspace>/demo_run/results/demo_method_out.json and logs to demo_run/logs. Keep the outputs of the final executed notebook in code_demo.ipynb (nbconvert --output overwrites it with executed outputs; that is intended).

After the final successful run: verify that the file contains these exact strings using grep: `GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/main/round-1/experiment-2/demo/mini_demo_data.json"` and `mini_demo_data.json`. Verify that there is no string `open('mini_demo_data.json')` used as the only loader.

Also add a visualization cell at the end (after the results cell) with the figure style: a 1x2 subplot; left: per tokenizer cell, a grouped bar chart of the rare-band gain for boundary features (colour COLOURS["method"]) and the random-segmentation control gain (COLOURS["baseline"]); right: a scatter of the alignment R2 (x) vs rare-band gain (y) per cell in COLOURS["method"], labelled with the cell name. Plot from the real numbers in the `cells_out` list (c["G_rare_gain"], c["C_random_control_gain"], c["alignment"]["main"]["R2"]). Print a table with a header line: tokenizer, target vocab, actual vocab, alignment R2, rare gain, control gain, baseline rare Spearman (c["rho_band_T"]["a"]). Use plain print with f-strings for the table. Do not set any colours/fonts/sizes beyond the figure style block (plt.subplots(1, 2) is fine). Do not add error handling.

WRITE the notebook with a Python script that builds the notebook JSON (nbformat v4.5, cells with ids, metadata kernelspec {"name":"python3","display_name":"Python 3","language":"python"}, language_info python 3.12). Write the script at /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_Z0mnFASLt1PZ/build_notebook.py (keep it in the workspace, it is part of the deliverable). Put the cell sources in a Python list; you may keep the original code text by reading method.py and slicing lines (by line number) if that is easier and more faithful — then apply the fixes with str.replace and assert each replacement happened exactly once.

REPORT when finished (max 12 lines): the final VOCAB_SIZES and N_BOOT, the wall time of the last successful nbconvert run, whether the final run passed (exit status 0), each minimal fix you made (one line each), and the path of the notebook. If a round failed, say which config and the error line.

MARKDOWN block (use verbatim; keys named in the plan). The config one will be corrected later; use it as is:
<markdown_json>
{
  "title": "# Tokenizer choice and word-frequency prediction\n\nThis notebook asks how the choice of subword tokenizer (BPE versus unigram SentencePiece) changes how well a small character n-gram model predicts English word frequencies. It also tests whether the tokenizer's power-law fit, measured as the alignment R-squared of its token-count rank-frequency curve, predicts the gain that boundary features add for rare words. All experiments run on CPU using public text from WikiText-103 and English Wikipedia.",
  "install": "## Install dependencies\n\nThe cell below installs `sentencepiece`, which is not included in the default Colab environment. When the notebook runs outside Colab, it also installs the core scientific packages at the exact versions Colab provides.",
  "imports": "## Imports and plotting style\n\nThe cell below loads all packages used in this notebook and sets one fixed colour per experimental role (baseline, BPE boundaries, unigram boundaries, random-segmentation control, tokens-per-word control). Colour assignments stay constant across every figure.",
  "data_loading": "## Load the demo corpus\n\nThe cell loads `mini_demo_data.json` from GitHub, with a local fallback if the download fails. The file holds 100 whole WikiText-103 training articles as raw lines with headings kept.",
  "config": "## Configuration\n\nAll tunable parameters live in this cell. The defaults are the smallest values that still run quickly on a single CPU.\n\n- **Vocabulary sizes**: 2 tokenizer cells (the study used 8)\n- **Bootstrap resamples**: 50 (the study used 1000)\n- **Corpus scale**: 100 articles, roughly a few hundred thousand words (the study used all of WikiText-103, about 83.7 million words)\n\nA full replication at the study's original values runs far longer than ten minutes on CPU.",
  "corpus_split": "## Split articles into two halves\n\nThe 100 articles are split into two halves by cumulative word count, using a fixed random seed. Half A trains the tokenizers and supplies alignment token counts. Half B supplies the word-type frequency counts used for prediction. A word is defined as a maximal run of lowercase a-z letters after lowercasing the text.",
  "tokenizer_text": "## Build tokenizer training text\n\nThis cell extracts the plain text that will train each SentencePiece tokenizer and the separate alignment text used to count token frequencies, both drawn from half A only. A leakage check confirms that no text from half B enters either set.",
  "type_split": "## Count word types and split into train and test\n\nThe cell counts every word type that appears at least twice in half B and ranks the types by frequency. Types with rank beyond 1000 are marked as the rare band; the rest form the common band. Train and test sets are drawn with no overlap between them, so every test type is unseen during fitting.",
  "tokenizer_training": "## Train BPE and unigram tokenizers\n\nFor each vocabulary size in the config, the cell trains one BPE and one unigram SentencePiece tokenizer on the half-A training text. Each trained model is kept in memory for the feature-extraction step that follows.",
  "kn_baseline": "## Baseline: interpolated Kneser-Ney character model\n\nAn interpolated Kneser-Ney character n-gram model is fitted on the training word types. The model order and discount are chosen on a held-out dev split of the training types and then frozen. A ridge regression on word length together with the character-model features gives the baseline prediction of log10 word frequency.",
  "cell_features": "## Extract per-tokenizer-cell features\n\nFor each tokenizer cell (tokenizer type times vocabulary size), this step computes three things.\n\n- **Alignment statistic**: the R-squared of a power-law fit to the token-count rank-frequency distribution.\n- **Boundary features**: features derived from where the tokenizer places subword boundaries within each word.\n- **Controls**: a random-segmentation control that matches the number of pieces per word (averaged over several seeds) and a tokens-per-word-only feature.",
  "bootstrap": "## Bootstrap confidence intervals\n\nThe cell runs a bootstrap over test types, stratified by band (rare versus common), to build 95 percent confidence intervals for the rare-band gain each condition adds over the baseline. The same resample indices are used for every condition, so differences between conditions reflect the features, not sampling variation.",
  "statistics": "## Pre-registered statistical test\n\nThe pre-registered measure is the Spearman rank correlation across tokenizer cells between the alignment R-squared and the rare-band gain. Statistical significance is assessed with an exact permutation p-value computed over all orderings of the cells. If the number of cells is too small for the correlation to reach significance, an identifiability fallback rule is applied instead.",
  "results": "## Results\n\nThe cell below prints a summary table of the rare-band gain and alignment R-squared for each tokenizer cell and condition, followed by a figure that plots alignment against gain."
}
</markdown_json>

FIGURE STYLE block (paste verbatim into the imports cell, at its end):
```python
import matplotlib.pyplot as plt

# One colour per role, the same in every notebook of this run and in the paper's figures.
COLOURS = {
    "method": "#56B4E9",  # the paper's own method, model or condition
    "baseline": "#949494",  # the main baseline, control or reference
    "other_1": "#CA9161",  # the first further comparator
    "other_2": "#029E73",  # the second
    "other_3": "#0173B2",  # the third
    "other_4": "#DE8F05",  # the fourth
    "other_5": "#CC78BC",  # the fifth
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

LOADER block (verbatim; cell 4 after GITHUB_DATA_URL):
```python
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
Note: in this notebook the working directory is the workspace, so the local fallback finds mini_demo_data.json.
````

### [8] SYSTEM-USER prompt · 2026-12-23 03:40:00 UTC

````
Write reader-facing text for the demo notebook and README of this run. Facts are below; use them exactly, do not add numbers that are not listed, and do not claim the demo reproduces the paper's numbers (it is a reduced-scale demo; the absolute numbers are not comparable to the full study).

Two outputs:

(A) Return in your final reply, inside a ```json block, one object with the key "interpretation": a markdown string for the closing cell of a notebook (title line "## What the results mean", then 1-3 short paragraphs and a short bullet list). It interprets the printed table and figure: boundary features add a gain over the baseline for rare words in every cell here (the rare-band baseline Spearman is 0.208; gains range from 0.092 to 0.192); the random-segmentation control matches the gain in every cell (differences at most 0.003); alignment R squared is between 0.9921 and 0.9971 across the 8 cells (a spread below 0.01 is required for the statistic to be identifiable, and the identifiability rule was not met); the pre-registered 8-cell Spearman between R squared and the gain is 0.542 with an exact one-sided permutation p of 0.085 over 40,320 orderings (two-sided 0.171); so in this demo the statistic is not identifiable and the gain is explained by the segmentation pieces rather than by the tokenizer's alignment. Note the unigram 16000 and 32000 settings trained to an actual vocabulary of 8498 pieces, and that the corpus is 100 WikiText-103 articles (about 129,000 words in half B), not the full 83.7 million word corpus of the study. Keep the claim scoped: this is a demonstration of the method running end to end, not a replication of the paper's numbers.

(B) Write a file README.md at /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_Z0mnFASLt1PZ/README.md (overwrite the existing one; it was written by another agent and is out of date) and also return its full text in your reply. Write it as if the folder were a GitHub repository for this demo: a title; what the study asks; what the demo does (the method, the reduced scale and the 8 cells: BPE and unigram SentencePiece at vocabulary sizes 4000, 8000, 16000, 32000; character Kneser-Ney 6-gram baseline; ridge regression; boundary features; random-segmentation control; bootstrap 1000 resamples; exact permutation test); "How to run" (open code_demo.ipynb in Google Colab or run `jupyter nbconvert --to notebook --execute code_demo.ipynb` in this folder; runtime about 2-5 minutes on a 2-CPU machine; it loads mini_demo_data.json from GitHub with a local fallback); "Layout" with one line per important path: code_demo.ipynb (executed notebook with outputs), mini_demo_data.json (100 WikiText-103 articles, the demo input), build_notebook.py (script that built the notebook from the original method.py with minimal changes), run_logs/ (logs of the test runs), demo_run/results/demo_method_out.json (full result object and per-word-type examples), demo_run/logs/ (run and check logs), demo_run/splits/ (article split, type split, type table), demo_run/work/ (tokenizer models and intermediate predictions, regenerated on each run); "Results" short pointer to the notebook's closing cell and to demo_run/results/demo_method_out.json; and "Restoring removed files" saying that nothing was deleted from this folder and no restore step is needed; running the notebook recreates demo_run/. No absolute paths, no user names, no e-mail addresses. Keep it under 120 lines.

Return the JSON block in your reply (A) and confirm (B) the README file path in one line, with its first line.
````

### [9] SYSTEM-USER prompt · 2026-12-23 03:40:22 UTC

````
Workspace: /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_Z0mnFASLt1PZ (cwd for all commands; absolute paths only; write nothing outside it; no venv inside it).

Task: in the notebook code_demo.ipynb, the config cell sets `N_BOOT = 200                      # original: 1000 bootstrap resamples`. Change it to `N_BOOT = 1000`, keeping the comment as is. Make the same change in build_notebook.py if that script contains the same line (keep it consistent). Edit the notebook JSON source with a small Python script (json load, modify the cell whose source contains "N_BOOT = 200", json dump with indent=1 and ensure_ascii=False, trailing newline), and verify with grep that "N_BOOT = 1000" is present and "N_BOOT = 200" is absent.

Then run the test (one run, in the background, wait for it to finish; do not run two tests at once; do not delete the venv):
```
cd /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_Z0mnFASLt1PZ
UV_VENV_CLEAR=1 UV_CACHE_DIR=/work/work/run_zN-FaQtCzg-4/.shared_cache/uv uv venv -q --seed --python 3.12 /work/work/run_zN-FaQtCzg-4/.shared_cache/nb_test_envs/art_Z0mnFASLt1PZ-407e6dd0f257
UV_CACHE_DIR=/work/work/run_zN-FaQtCzg-4/.shared_cache/uv uv pip install -q --python /work/work/run_zN-FaQtCzg-4/.shared_cache/nb_test_envs/art_Z0mnFASLt1PZ-407e6dd0f257/bin/python jupyter ipykernel
time /work/work/run_zN-FaQtCzg-4/.shared_cache/nb_test_envs/art_Z0mnFASLt1PZ-407e6dd0f257/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 code_demo.ipynb --output code_demo.ipynb
```
Save the nbconvert output to run_logs/round4_boot1000.log (inside the workspace).

Pass criteria: exit status 0; the executed notebook has no error outputs (check cell outputs with a small python script); wall time of the nbconvert command under 480 s. If the wall time is over 480 s or the run fails: restore N_BOOT = 200 in both files, re-run ONCE with the restored value so that code_demo.ipynb ends with a passing executed run, and report that. Do not change anything else.

Report in at most 6 lines: final N_BOOT value in code_demo.ipynb, exit status, wall time in seconds, error count in executed notebook, and the final value of results primary rho and p_one_sided_exact_perm read from demo_run/results/demo_method_out.json (metadata.result.primary).
````

### [10] SYSTEM-USER prompt · 2026-12-23 03:48:46 UTC

```
Rewrite one notebook markdown cell. Do not write any file. Return in your final reply only a JSON block with the key "config" whose value is the markdown string (GitHub markdown, title line "## Configuration", then 1-2 short sentences and a bullet list, plain sentences, no emojis).

Facts that the cell must state (use them exactly):
- All tunable settings are in this cell; the values are the study's own settings where they fit a CPU run.
- Vocabulary sizes: all four vocabulary sizes (4000, 8000, 16000, 32000) for both BPE and unigram SentencePiece, which is 8 tokenizer cells, as in the study. Note that on this small corpus the unigram 16000 and 32000 settings train to an actual vocabulary of 8498 pieces; the notebook reports both target and actual sizes.
- Bootstrap resamples: 1000, as in the study.
- Corpus: all words of the 100 demo articles are used (about 140,000 words in half A and 129,000 in half B), with no subsampling. The study used the full WikiText-103 training split of about 83.7 million words, which is not run here.
- The settings are in the cell so a reader can scale them up; the full study corpus is not included in this repository.

Return only the JSON block.
```
