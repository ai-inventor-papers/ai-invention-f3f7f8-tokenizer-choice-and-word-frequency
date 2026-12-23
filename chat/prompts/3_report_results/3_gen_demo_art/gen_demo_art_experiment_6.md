# gen_demo_art_experiment_6 — report_results

> Phase: `gen_paper_repo` · `gen_demo_art`
> Run: `run_zN-FaQtCzg-4` — BPE versus unigram tokenization changes character-model word-frequency predictions by small amounts whose sign varies with design
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_demo_art_experiment_6` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-12-23 03:10:32 UTC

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
Your workspace: `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_zeFVpPlIN4Ry`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_zeFVpPlIN4Ry/`:
GOOD: `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_zeFVpPlIN4Ry/file.py`, `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_zeFVpPlIN4Ry/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace

Put downloads, unpacked archives, caches and intermediate files in `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_zeFVpPlIN4Ry/scratch/`. A folder named `scratch` is never kept, anywhere: whatever a later step or a reader needs goes elsewhere in the workspace.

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
id: art_zeFVpPlIN4Ry
type: experiment
title: Tokenizer choice and character-level word frequency prediction
summary: |-
  This artifact reports whether the tokenizer algorithm changes how well a character-level language model predicts word frequency. The two algorithms are Byte-Pair Encoding and unigram language model tokenization. A 5-gram model with Kneser-Ney smoothing provides the character-level features, and the target is log word frequency over 218,224 English word types in WikiText-103.

  Eight cells cross two training text sizes (10 and 50 megabytes), two vocabulary sizes (8,000 and 16,000 tokens), and two learners (ridge regression and gradient-boosted trees). Two-fold cross-fitting holds out test words from the tokenizer training text. Each cell includes a random-cut control that places boundaries at random positions within the word, a shuffled-label placebo, and a paired bootstrap with 2,000 resamples.

  The main contrast is the difference in Spearman correlation gain over each tokenizer's own piece-count baseline between unigram and Byte-Pair Encoding boundaries. In all eight cells the unigram gain exceeds the Byte-Pair Encoding gain by +0.002 to +0.006 Spearman, and every 95 percent bootstrap interval excludes zero. The pre-registered direction rule therefore holds. The pre-registered 0.02 margin fails in every cell, so the effect is real but small.

  The random-cut control matches or exceeds the real boundary gain in several cells. Boundary identity therefore adds little beyond the piece count itself. On the rare-word band (217,224 types) the pattern is the same. On the common-word band (1,000 types) the direction reverses in some cells, so the unigram advantage is specific to rare and overall word populations.

  One deviation remains unresolved. The ridge rare-band value falls below an earlier round's range.
workspace_path: >-
  /work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/gen_art/gen_art_experiment_6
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
Raw data URL: https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/main/round-2/experiment-6/demo/mini_demo_data.json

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
GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/main/round-2/experiment-6/demo/mini_demo_data.json"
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
To test-run the notebook in a clean environment (simulating Colab), use the disposable venv at `/work/work/run_zN-FaQtCzg-4/.shared_cache/nb_test_envs/art_zeFVpPlIN4Ry-66d02f24fb59`. It is on this machine's local disk, outside your workspace, which is on a slow network volume: never create a venv inside your workspace.
```bash
UV_VENV_CLEAR=1 UV_CACHE_DIR=/work/work/run_zN-FaQtCzg-4/.shared_cache/uv uv venv -q --seed --python 3.12 /work/work/run_zN-FaQtCzg-4/.shared_cache/nb_test_envs/art_zeFVpPlIN4Ry-66d02f24fb59
UV_CACHE_DIR=/work/work/run_zN-FaQtCzg-4/.shared_cache/uv uv pip install -q --python /work/work/run_zN-FaQtCzg-4/.shared_cache/nb_test_envs/art_zeFVpPlIN4Ry-66d02f24fb59/bin/python jupyter ipykernel
/work/work/run_zN-FaQtCzg-4/.shared_cache/nb_test_envs/art_zeFVpPlIN4Ry-66d02f24fb59/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 code_demo.ipynb --output code_demo.ipynb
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
TODO 6. Verify: (1) code_demo.ipynb contains GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/main/round-2/experiment-6/demo/mini_demo_data.json" exactly, (2) mini_demo_data.json exists, (3) uses GitHub URL pattern not just open('mini_demo_data.json').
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

### [2] SKILL-INPUT — aii-colab · 2026-12-23 03:10:36 UTC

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

### [3] SKILL-INPUT — aii-long-running-tasks · 2026-12-23 03:10:36 UTC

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

### [4] SYSTEM-USER prompt · 2026-12-23 03:12:21 UTC

```
Write the reader-facing markdown for a Jupyter demo notebook of a research script. Write ONE file: /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_zeFVpPlIN4Ry/scratch/notebook_md.json . It must be a JSON object mapping each key below to a Markdown string (plain prose, short paragraphs, no emojis, no code except inline backticks for names). Do not invent numbers; the facts you need are below and in these files (read them if needed, read only): /work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/gen_art/gen_art_experiment_6/results/method_out.json (full-run numbers) and /work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/gen_art/gen_art_experiment_6/README.md.

FACTS.
Question: does the tokenizer algorithm (Byte-Pair Encoding, BPE, versus unigram language-model tokenization, both via SentencePiece) change how well a character-level 5-gram Kneser-Ney model plus tokenizer boundary features predicts log word frequency of English word types?
Population: 218,224 lowercase [a-z]{2,} runs with corpus count >= 3 from WikiText-103 raw train; 1,000 common types (rank 1 to 1000) and 217,224 rare types. Two-fold cross-fitting over types; each tokenizer is trained on text from which the held-out fold's types were removed.
Design: 8 cells = 2 tokenizer-training text sizes (10 MB, 50 MB) x 2 vocabulary sizes (8,000, 16,000) x 2 learners (ridge regression, histogram gradient boosting). Controls: random-cut boundaries (5 seeds), label-permutation placebo (3 seeds), piece-count-only baselines. Main contrast D = (Spearman gain from unigram boundaries over the unigram piece-count baseline) minus (same gain for BPE). Paired stratified bootstrap, 2,000 resamples in the full run, 95% percentile intervals.
Full-run results: D is positive in all 8 cells, point values about +0.002 to +0.006 Spearman, and every 95% interval excludes zero. The pre-registered 0.02 margin is not met in any cell, so the effect is real but small. Random-cut gains match or exceed the real boundary gains in several cells, so boundary identity adds little beyond piece count. The rare band shows the same pattern. The common band (1,000 types) has wide intervals, its direction reverses in some cells, and it is not used for pass/fail. Unresolved: ridge rare-band Spearman at 10 MB / vocabulary 8,000 is about 0.28 to 0.30, below the 0.320 to 0.333 range of an earlier round; the HGB learner reaches 0.34 to 0.35 in that cell.
Known deviations: HGB uses one fixed setting with no inner grid search; random-cut and placebo predictions are averaged across seeds before Spearman; the character model is trained at type level; tokenizer text is lowercased; SentencePiece exposes no random_seed option in this build.
Demo configuration (what the notebook actually runs): a REDUCED run, 1 MB tokenizer-training text, vocabulary 8,000, ridge only, 10 bootstrap resamples, a 2,000-type subset (all 1,000 common types plus 1,000 rare types). Its numbers will differ from the full run and show that the pipeline runs end to end; they are not the study's result. The notebook loads the full-run reference numbers from mini_demo_data.json and prints them beside the demo numbers. The WikiText-103 corpus is downloaded from Hugging Face (Salesforce/wikitext) when the notebook runs; it is not shipped.

KEYS (each a Markdown string):
"title": cell 1. Title, what the notebook does, the question it answers, the data and model, what the reader sees when it runs (printed counts, a decision summary, a results table and a figure), and that the demo is a reduced run that takes minutes while the full study took many hours on a 2-vCPU machine.
"install": explains the install cell: packages not on Colab are always installed; core packages are installed at Colab's versions only when run outside Colab.
"imports": explains the imports and the figure style shared by the run's notebooks.
"data": explains loading mini_demo_data.json from the GitHub URL with a local fallback, and that it carries the full-run reference numbers (the corpus itself is downloaded later).
"config": explains the config cell: the values are the smallest that run, the original full-run values are commented beside them, and how to raise them step by step.
"defs": the character Kneser-Ney model and the helper functions (correlation, gap positions, boundary matrices, random cuts, learner fitting, bootstrap, contrasts).
"stagefuncs": the pipeline stage functions (corpus download, type counting, leakage-free text building, tokenizer training, segmentation, out-of-fold Kneser-Ney scores, export).
"setup": the output folder and logging.
"runconfig": the run settings and the recorded deviations from the plan.
"types": counting word types, assigning cross-fitting folds, writing the per-type table and the integrity checks.
"folds": per fold: build tokenizer text without the held-out types, Kneser-Ney scores, train BPE and unigram tokenizers, segment, build boundary features, and fit arms A0, A1u, A1b, A2, A3, A4, A5, A6u, A6b and P (A1 = length + Kneser-Ney + piece count; A2/A3 add boundary vectors; A4/A5 random cuts; A6 piece count without Kneser-Ney; P placebo).
"pool": pooling out-of-fold predictions and the paired bootstrap for every contrast.
"decision": the pre-registered decision rules, and what is saved to disk.
"results": before the results cell: what the table and figure show (reference full-run D per cell in grey, demo D in blue).
"interpret": closing interpretation: what the full-run reference numbers mean for the claim, what the reduced demo run can and cannot show, and the unresolved ridge rare-band deviation.

Write the file with the Write tool, then reply with only the file path and the number of keys.
```

### [5] SYSTEM-USER prompt · 2026-12-23 03:12:41 UTC

```
Create one JSON file: /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_zeFVpPlIN4Ry/mini_demo_data.json

Source directory (READ ONLY): /work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/gen_art/gen_art_experiment_6
- results/method_out.json : analysis summary (small, ~60 KB). Read it in Python with json.load.
- full_method_out.json : 54 MB. NEVER print it or cat/read it into context. Load it only inside a Python script with json.load and print only counts.
Structure of full_method_out.json: {"metadata": {"method_name", "headline_cell", "headline_arms", "analysis_summary": <the content of results/method_out.json>}, "datasets": [{"dataset": "<name>", "examples": [ ... 218224 dicts ... ]}]}. Each example has keys input (word), output, metadata_fold (int), metadata_band ("common" or "rare"), predict_A1u, predict_A2, predict_A1b, predict_A3, predict_P (strings). Examples are ordered by rank (common ones first).

Task: write a Python script (put it at .../art_zeFVpPlIN4Ry/scratch/build_mini.py, run it with `uv run --no-project python` is NOT needed; use the system python3 with the standard library only) that:
1. Loads full_method_out.json and results/method_out.json.
2. Picks exactly 100 examples from datasets[0].examples: 50 with metadata_band == "common" and 50 with metadata_band == "rare". For each band, take the list in its existing order and select 50 indices evenly spaced: idx = [round(i * (n - 1) / 49) for i in range(50)] (n = number of examples in that band). Keep the examples in the selected order, common first, then rare. Assert both folds (metadata_fold 0 and 1) occur among the selected 100; assert len == 100.
3. Writes mini_demo_data.json in the workspace root (the path above) with json.dumps(obj, ensure_ascii=False, indent=1) where obj is:
{"metadata": {"method_name": <from full metadata>, "headline_cell": <from full metadata>, "headline_arms": <from full metadata>, "selection": "100 examples: 50 evenly spaced common-band types and 50 evenly spaced rare-band types from the full run's per-type table; the full run covers all 218,224 types", "analysis_summary": <the full results/method_out.json object, unchanged>}, "datasets": [{"dataset": <datasets[0]["dataset"]>, "examples": <the 100 selected examples, unchanged>}]}
4. Verify: the file exists, parses with json.load, has metadata.analysis_summary.cells with 8 keys, has len(datasets[0].examples) == 100, and its size is under 1,000,000 bytes. Print those checks and the file size.

Do not modify any other file in the source directory. Write only inside the workspace path given above. Reply with: the output path, the 4 check results, and the file size. Keep the reply under 15 lines.
```

### [6] SYSTEM-USER prompt · 2026-12-23 03:19:48 UTC

````
Build a Jupyter notebook `code_demo.ipynb` and test-run it. Work only inside W=/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_zeFVpPlIN4Ry . Do not write anywhere else. Do not touch README.md, .aii/, or mini_demo_data.json (that file is done; read it only).

SOURCE (read only): S=/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/gen_art/gen_art_experiment_6/method.py . Do not edit it.
MARKDOWN TEXT (read only): W/scratch/notebook_md.json , a JSON object with keys title, install, imports, data, config, defs, stagefuncs, setup, runconfig, types, folds, pool, decision, results, interpret. Each value is the Markdown for the cell. Use them verbatim.
REFERENCE DATA: W/mini_demo_data.json (read-only).

GOAL: a notebook that runs the ORIGINAL method.py code, split into cells, with minimal changes. Write a builder script W/scratch/build_nb.py (standard library only, write nbformat 4 JSON directly with "nbformat": 4, "nbformat_minor": 4, cells with no "id" field, code cells with "execution_count": null and "outputs": []; kernelspec python3). The builder reads S and the markdown JSON, extracts the line ranges below, and writes W/code_demo.ipynb. Re-running the builder must regenerate the notebook identically. Extract line ranges programmatically (1-indexed, inclusive) and assert the replaced text looks right.

CELLS, in order (markdown key first, then code):
1. md "title" (no code).
2. md "install"; code INSTALL (exact text below).
3. md "imports"; code IMPORTS = lines 15-20 of S (the os env-pinning loop, keep exactly) + lines 22-38 of S (the original import block, keep exactly) + the figure style block below.
4. md "data"; code LOADER = the data loader below, exact.
5. code `data = load_data()` (no markdown).
6. md "config"; code CONFIG (exact below).
7. md "defs"; code DEFS = lines 40-251 of S, with the single line `WS = Path(__file__).resolve().parent` replaced by `WS = Path.cwd()  # notebook: working directory (script used Path(__file__))`.
8. md "stagefuncs"; code STAGE = lines 253-488 of S, unchanged.
9. md "setup"; code = lines 505-517 of S, dedented by exactly 4 spaces (remove the leading 4 spaces from every line; these lines are inside main()), and with the first line changed from `out_dir = Path(args.out_dir)` to `out_dir = Path(OUT_DIR)`.
10. md "runconfig"; code = lines 519-530 of S, dedented by 4 spaces.
11. md "types"; code = lines 532-548 of S, dedented by 4 spaces.
12. md "folds"; code = lines 552-622 of S, dedented by 4 spaces (contains the `for k in (0, 1):` loop).
13. md "pool"; code = lines 624-654 of S, dedented by 4 spaces.
14. md "decision"; code = lines 656-701 of S, dedented by 4 spaces.
15. md "results"; code RESULTS (exact below).
16. md "interpret" (markdown only, no code).

In the dedented code of cells 9-14, replace these identifiers (they are argparse attributes in the original): args.out_dir -> OUT_DIR, args.sizes -> SIZES, args.vocabs -> VOCABS, args.learners -> LEARNERS, args.boot -> BOOT, args.type_subset -> TYPE_SUBSET, args.tok_cap -> TOK_CAP, args.seed -> SEED. After replacement assert that the string `args.` does not occur in any code cell. Do NOT change anything else in the original code.

INSTALL (exact):
```
import subprocess, sys
def _pip(*a): subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-q', *a])

# Not pre-installed on Colab: always install
_pip('sentencepiece==0.2.3', 'loguru==0.8.0')

# Pre-installed on Colab: install locally at Colab's exact versions only
if 'google.colab' not in sys.modules:
    _pip('numpy==2.0.2', 'pandas==2.2.2', 'scikit-learn==1.6.1', 'scipy==1.16.3', 'matplotlib==3.10.0', 'pyarrow==18.1.0', 'huggingface_hub==1.4.0')
```

LOADER (exact):
```
GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/main/round-2/experiment-6/demo/mini_demo_data.json"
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

IMPORTS: the os lines and the original import block, then this figure style block verbatim:
```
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
Note: the original line 13 `from __future__ import annotations` must NOT be in the imports cell (it must be the first statement of a file); drop it, the defs cell annotations work without it on Python 3.12 except `list[str]` which is fine on 3.12.

CONFIG (exact):
```
# Config: the smallest values that produce output. Raise them step by step (see the notes).
# Original full-run values are in the comments beside each line.
OUT_DIR = "results"          # output folder (original default: results/)
SIZES = "1"                  # tokenizer-training text sizes in MB (original full run: "10,50")
VOCABS = "8000"              # SentencePiece vocabulary sizes (original full run: "8000,16000")
LEARNERS = "ridge"           # learners (original full run: "ridge,hgb")
BOOT = 10                    # bootstrap resamples (original full run: 2000)
TYPE_SUBSET = 2000           # word types kept: all common types plus random rare types (original full run: 0 = all 218,224 types)
TOK_CAP = 2_000_000          # SentencePiece input_sentence_size (original default)
SEED = 0                     # random seed (original default)
```

RESULTS (exact):
```
# Reference: the full run's numbers from mini_demo_data.json, and this demo run's numbers.
ref_cells = data["metadata"]["analysis_summary"]["cells"]
print(f"{'cell':<22}{'source':<12}{'D overall':>11}{'95% lo':>10}{'95% hi':>10}")
for key, c in ref_cells.items():
    d = c["contrasts"]["overall"]["D_gain_unigram_minus_bpe"]
    print(f"{key:<22}{'full run':<12}{d['point']:>11.5f}{d['ci95_lo']:>10.5f}{d['ci95_hi']:>10.5f}")
for key, c in all_out.items():
    d = c["contrasts"]["overall"]["D_gain_unigram_minus_bpe"]
    print(f"{key:<22}{'this demo':<12}{d['point']:>11.5f}{d['ci95_lo']:>10.5f}{d['ci95_hi']:>10.5f}")
print("Demo decision:", decision["verdict_1_direction"])
print("Full-run decision:", data["metadata"]["analysis_summary"]["decision"]["verdict_1_direction"])

# Figure: D with 95% bootstrap interval, full-run reference (baseline colour) and this demo (method colour).
fig, ax = plt.subplots(figsize=(7, 1.2 + 0.45 * (len(ref_cells) + len(all_out))))
rows = [(f"{k} (full run)", c["contrasts"]["overall"]["D_gain_unigram_minus_bpe"], COLOURS["baseline"]) for k, c in ref_cells.items()]
rows += [(f"{k} (this demo)", c["contrasts"]["overall"]["D_gain_unigram_minus_bpe"], COLOURS["method"]) for k, c in all_out.items()]
for i, (label, d, colour) in enumerate(rows):
    ax.errorbar(d["point"], i, xerr=[[d["point"] - d["ci95_lo"]], [d["ci95_hi"] - d["point"]]], fmt="o", color=colour, capsize=3)
ax.set_yticks(range(len(rows)))
ax.set_yticklabels([r[0] for r in rows])
ax.invert_yaxis()
ax.axvline(0, color="black", linewidth=0.8)
ax.set_xlabel("D = unigram boundary gain minus BPE boundary gain (Spearman)")
ax.set_title("Tokenizer contrast by design cell")
plt.show()
```
(Note: the RESULTS code uses `decision` and `all_out` from the decision/pool cells; `data` from cell 5.)

Also: if you find `ax.errorbar` with xerr producing negative values, that is fine, but ensure intervals are non-negative (they are, since lo <= point <= hi).

TEST (must pass): build the notebook, then test in the clean env exactly as follows. Use W as the cwd.
```
E=/work/work/run_zN-FaQtCzg-4/.shared_cache/nb_test_envs/art_zeFVpPlIN4Ry-66d02f24fb59
UV_VENV_CLEAR=1 UV_CACHE_DIR=/work/work/run_zN-FaQtCzg-4/.shared_cache/uv uv venv -q --seed --python 3.12 $E
UV_CACHE_DIR=/work/work/run_zN-FaQtCzg-4/.shared_cache/uv uv pip install -q --python $E/bin/python jupyter ipykernel
cd W && $E/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 code_demo.ipynb --output code_demo.ipynb
```
Run the nbconvert step in the background with a PID and poll with `kill -0 $PID` and `sleep`. Do NOT use pkill/killall or grep on process names. Record the wall-clock runtime (`date +%s` before and after). Do NOT delete the venv. If a run fails: read the traceback, fix the BUILDER (or the notebook through the builder), rebuild, rerun. Do not fix by hand-editing the .ipynb. Keep fixes minimal and do not change the algorithm. Typical expected issue: the first run may need a shim or import tweak; report any you make.

When the run passes: verify (a) code_demo.ipynb contains the exact string https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/main/round-2/experiment-6/demo/mini_demo_data.json, (b) W/mini_demo_data.json exists, (c) the notebook loads via load_data() (GitHub URL pattern), (d) no cell contains `args.` or `__file__`.

REPORT (under 25 lines): pass or fail; total wall-clock seconds of the nbconvert run; each fix you made (cell and what); the printed results table from the executed notebook (read it from the output of the executed code_demo.ipynb cell that prints the table, do not paste the whole notebook); and whether checks (a)-(d) passed. Do not print full logs; if you need output details, grep for the relevant lines.
````

### [7] SYSTEM-USER prompt · 2026-12-23 03:51:57 UTC

```
Scale-up round for the demo notebook. Workspace W=/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_zeFVpPlIN4Ry . Work only there.

Current state: W/scratch/build_nb.py builds W/code_demo.ipynb. Its CONFIG cell text sets SIZES = "1", VOCABS = "8000", LEARNERS = "ridge", BOOT = 10, TYPE_SUBSET = 2000, TOK_CAP = 2_000_000, SEED = 0 (the minimum config, which PASSED in 100 s).

Step 1: copy the current notebook: `cp W/code_demo.ipynb W/scratch/code_demo_min.ipynb` (keep as fallback).
Step 2: in build_nb.py, change ONLY the values in the CONFIG cell text: SIZES = "10", BOOT = 100, TYPE_SUBSET = 50000. Keep VOCABS "8000", LEARNERS "ridge", TOK_CAP, SEED unchanged. Keep the comments (update the comments only if they became wrong; the original full-run values stay in comments). Rebuild with `python3 W/scratch/build_nb.py`.
Step 3: test-run in the clean env exactly as follows (the venv already exists from an earlier run; reuse it, it will be recreated by the command below):
E=/work/work/run_zN-FaQtCzg-4/.shared_cache/nb_test_envs/art_zeFVpPlIN4Ry-66d02f24fb59
UV_VENV_CLEAR=1 UV_CACHE_DIR=/work/work/run_zN-FaQtCzg-4/.shared_cache/uv uv venv -q --seed --python 3.12 $E
UV_CACHE_DIR=/work/work/run_zN-FaQtCzg-4/.shared_cache/uv uv pip install -q --python $E/bin/python jupyter ipykernel
cd W && $E/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 code_demo.ipynb --output code_demo.ipynb
Run the nbconvert step in the background, save its PID with `& PID=$!`, poll with `kill -0 $PID`, then `wait $PID; echo $?`. Never use pkill, killall, or grep on process names. Record wall-clock seconds with `date +%s` before and after.

Step 4: decide.
- If it PASSES and wall-clock total (venv setup + nbconvert) is <= 480 s: KEEP. Report the runtime and the printed results table (the cell that prints the table in the executed notebook).
- If it FAILS, or passes but takes more than 480 s: REVERT. Copy scratch/code_demo_min.ipynb back to code_demo.ipynb, and set the CONFIG values back to the minimum in build_nb.py (SIZES "1", BOOT 10, TYPE_SUBSET 2000) so the builder again reproduces the minimum notebook. Do not run another test after reverting. Report the failure traceback (last 15 lines only) or the runtime.

Do not change any code beyond the CONFIG values. Do not hand-edit the .ipynb. Do not touch README.md, .aii/, mini_demo_data.json. Do not delete the venv.

Report (under 15 lines): KEEP or REVERT, the reason, the runtime in seconds, the key printed lines (the demo rows only, plus the decision line), and the final SIZES, BOOT, TYPE_SUBSET values now present in code_demo.ipynb.
```

### [8] SYSTEM-USER prompt · 2026-12-23 04:02:41 UTC

```
Write the README.md for a demo folder. Target file: /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_zeFVpPlIN4Ry/README.md . It already exists with a draft from an earlier agent: Read it first, then overwrite it with the Write tool. Write it as the README of a GitHub repository folder. Do not use absolute paths. Do not mention internal agents, pipelines, subagents, or the word "scratch build". Keep it concise (about 60-90 lines of Markdown).

FACTS.
Study: does the tokenizer algorithm (Byte-Pair Encoding, BPE, versus unigram language-model tokenization, both via SentencePiece) change how well a character-level 5-gram Kneser-Ney model plus tokenizer boundary features predicts log word frequency? Population: 218,224 lowercase [a-z]{2,} word types with corpus count >= 3 in WikiText-103 raw train (1,000 common, 217,224 rare). Two-fold cross-fitting over types; tokenizers trained on text from which the held-out fold's types were removed. Full study: 8 cells (tokenizer-training text 10 or 50 MB x vocabulary 8,000 or 16,000 x learner ridge or histogram gradient boosting). Main contrast D = unigram boundary gain minus BPE boundary gain over each tokenizer's piece-count baseline, Spearman, paired bootstrap with 2,000 resamples, 95% intervals. Full-study result: D is positive in all 8 cells (about +0.002 to +0.006), all intervals exclude zero, the pre-registered 0.02 margin is not met, so the effect is real but small. Random-cut controls match or exceed the real boundary gain in several cells. Unresolved: ridge rare-band Spearman at 10 MB / 8,000 is about 0.28 to 0.30, below an earlier round's 0.320 to 0.333.
Full study outputs live in the source experiment (not in this folder).

This folder: a Jupyter notebook that runs the same code as a reduced demo. Demo configuration (set in the config cell): 10 MB tokenizer-training text, vocabulary 8,000, ridge only, 100 bootstrap resamples, a 50,000-type subset (all 1,000 common types plus 49,000 random rare types). Measured on this 2-vCPU machine: about 230 seconds end to end, including downloading WikiText-103 the first time. The demo's overall D for the 10 MB / 8,000 / ridge cell is +0.00837 with 95% interval [+0.00606, +0.01146]; it is not the study's result, the full-run reference values are in mini_demo_data.json and are printed beside the demo values by the notebook. The demo's decision line reads "same sign and interval excludes zero", matching the full run for that cell.

LAYOUT (one line per item):
- code_demo.ipynb: the notebook. Cells follow the original script's sections: install, imports, data, config, character model, stage functions, setup, run settings, word types and folds, fold loop (tokenizer text, Kneser-Ney scores, tokenizers, segmentation, boundary features, learners), pooling and bootstrap, decision and outputs, results figure and table. Outputs from the last run are saved in the notebook.
- mini_demo_data.json: 100 curated word types (50 common, 50 rare, folds mixed) with full-run predictions, plus the full run's analysis summary under metadata.analysis_summary. The notebook loads it from GitHub with a local fallback.
- results/checks.json: integrity checks (folds disjoint, zero held-out-type occurrences in tokenizer text, boundary vectors match piece counts). Last run: all true.
- results/text_stats.json: corpus statistics per fold.
- results/method_out.json: demo results and decision.
- results/type_table.csv: per-type table (word, count, rank, band, fold) for the demo's 50,000 types.
- results/oof_predictions_10MB_v8000_ridge.npz: out-of-fold predictions for the demo cell.
- logs/run_results.log: log of the last run.
- scratch/: downloaded WikiText-103 and intermediate tokenizer text. It is removed when the folder is packaged and is rebuilt by running the notebook.

HOW TO RUN. Open code_demo.ipynb in Jupyter or Colab and run all cells, or from this folder: `jupyter nbconvert --to notebook --execute code_demo.ipynb --output code_demo.ipynb` (needs Python 3.12). To scale toward the full study, edit the values in the config cell one step at a time (SIZES, BOOT, TYPE_SUBSET; the full-run values are in comments beside them).

RESTORING REMOVED FILES. Give this exact section (keep the heading "Restoring removed files"): scratch/ holds the WikiText-103 raw train split (about 300 MB) downloaded from the Hugging Face dataset Salesforce/wikitext, plus temporary tokenizer text. Restore it by running the notebook (command above), or only the corpus with: `python -c "from huggingface_hub import snapshot_download; snapshot_download(repo_id='Salesforce/wikitext', repo_type='dataset', allow_patterns=['wikitext-103-raw-v1/train-*'], local_dir='scratch/wikitext')"`.

Also state in one sentence: results/ files are small text and kept, the figure and table are regenerated by the notebook, and .aii/ holds only the manifest of removable folders and is not needed to reproduce.

Reply with only the path and the number of lines written.
```
