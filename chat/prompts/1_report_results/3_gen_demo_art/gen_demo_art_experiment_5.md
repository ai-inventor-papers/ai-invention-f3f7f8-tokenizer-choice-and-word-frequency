# gen_demo_art_experiment_5 — report_results

> Phase: `gen_paper_repo` · `gen_demo_art`
> Run: `gen_paper_repo_335c74a8229e` — Unigram tokenization does not substantially improve word-frequency prediction over BPE
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_demo_art_experiment_5` (terminal_claude_agent)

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
Your workspace: `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_F4ORJqwVs9Ey`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_F4ORJqwVs9Ey/`:
GOOD: `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_F4ORJqwVs9Ey/file.py`, `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_F4ORJqwVs9Ey/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace

Put downloads, unpacked archives, caches and intermediate files in `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_F4ORJqwVs9Ey/scratch/`. A folder named `scratch` is never kept, anywhere: whatever a later step or a reader needs goes elsewhere in the workspace.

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
id: art_F4ORJqwVs9Ey
type: experiment
title: Tokenizer choice and word-frequency prediction on public English books
summary: >-
  This artifact tests whether the choice of subword tokenizer, BPE or unigram from sentencepiece at vocabulary sizes 8000
  and 16000, changes how well a frozen character-level predictor ranks English word frequencies. The predictor combines an
  interpolated Kneser-Ney character 5-gram with ridge regression on tokenizer boundary indicators, piece count and word length.
  It is trained on 193,287 word types from the WikiText-103 raw train split (after removing rare-band types) and scored on
  26,970 rare-band types drawn from 50 newly sampled Project Gutenberg English texts. The rare band consists of word types
  ranked beyond 1000 in the Gutenberg vocabulary. The tokenizers were trained on 50 MB of WikiText text with all rare-band
  words removed, and zero rare-band occurrences in the training text were verified. The decision rule, fixed before running,
  required the unigram-minus-BPE difference on the boundary condition to be at least +0.02 with a 95% bootstrap interval entirely
  above zero in both vocabulary-size cells. The result was not confirmed. At vocabulary 8000 the Spearman boundary condition
  was 0.227 for BPE and 0.206 for unigram, giving a difference of -0.021 with a 95% interval of -0.030 to -0.013. At vocabulary
  16000 the values were 0.211 for BPE and 0.190 for unigram, with a difference of -0.021 and interval -0.031 to -0.012. Both
  intervals lie entirely below zero, opposite to the hypothesised direction. Gains of real tokenizer boundaries over random
  cuts of the same count were about zero in all cells. An independent re-derivation using scipy spearmanr and a paired bootstrap
  on the raw scores file reproduced both contrasts and intervals, and a placebo test with 200 permuted rare-band label sets
  showed the difference centring on zero with no permuted draw reaching +0.02. Run-to-run variation from two full runs moved
  unigram values by up to about 0.003 while BPE values moved by less than 0.002, and both runs gave the same decision. The
  main limitations are that only one learner (ridge regression) was tested, piece counts differ in meaning between predictor-population
  and rare-band words because predictor words were in the tokenizer training text while rare-band words were removed from
  it, and the full distribution of tokenizer-training variance is not known because only two runs were done.
workspace_path: >-
  /work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_2/gen_art/gen_art_experiment_5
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
Raw data URL: https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/main/round-2/experiment-5/demo/mini_demo_data.json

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
GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/main/round-2/experiment-5/demo/mini_demo_data.json"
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
To test-run the notebook in a clean environment (simulating Colab), use the disposable venv at `/work/work/run_KZgj4kxUrQzT/.shared_cache/nb_test_envs/art_F4ORJqwVs9Ey-8478b96c2ca5`. It is on this machine's local disk, outside your workspace, which is on a slow network volume: never create a venv inside your workspace.
```bash
UV_VENV_CLEAR=1 UV_CACHE_DIR=/work/work/run_KZgj4kxUrQzT/.shared_cache/uv uv venv -q --seed --python 3.12 /work/work/run_KZgj4kxUrQzT/.shared_cache/nb_test_envs/art_F4ORJqwVs9Ey-8478b96c2ca5
UV_CACHE_DIR=/work/work/run_KZgj4kxUrQzT/.shared_cache/uv uv pip install -q --python /work/work/run_KZgj4kxUrQzT/.shared_cache/nb_test_envs/art_F4ORJqwVs9Ey-8478b96c2ca5/bin/python jupyter ipykernel
/work/work/run_KZgj4kxUrQzT/.shared_cache/nb_test_envs/art_F4ORJqwVs9Ey-8478b96c2ca5/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 code_demo.ipynb --output code_demo.ipynb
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
TODO 7. Verify: (1) code_demo.ipynb contains GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/main/round-2/experiment-5/demo/mini_demo_data.json" exactly, (2) mini_demo_data.json exists, (3) uses GitHub URL pattern not just open('mini_demo_data.json').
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

### [2] SKILL-INPUT — aii-colab · 2026-12-23 14:47:18 UTC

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

### [3] SKILL-INPUT — aii-long-running-tasks · 2026-12-23 14:47:18 UTC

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

### [4] SYSTEM-USER prompt · 2026-12-23 14:49:00 UTC

```
You write reader-facing markdown for a Jupyter demo notebook. Output the text for the cells listed below as a JSON array of objects {"id": "...", "text": "..."} and ALSO write that same JSON array to the file /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_F4ORJqwVs9Ey/build/md_cells.json. Each "text" is GitHub-flavoured markdown (no code fences needed unless you show a command). Keep each cell short: 2 to 6 sentences or a short bullet list. Plain, precise, no hype. Use they/them for any unspecified person.

AUDIENCE: a reviewer who wants to run a small version of the study in under 10 minutes on a laptop/Colab CPU.

WHAT THE STUDY IS (facts, use exactly):
- Question: does the choice of subword tokenizer (BPE vs unigram, from sentencepiece, at vocabulary sizes 8000 and 16000) change how well a frozen character-level predictor ranks English word frequencies?
- Predictor: interpolated Kneser-Ney character 5-gram plus ridge regression on tokenizer boundary indicators, piece count and word length.
- Predictor training types: WikiText-103 raw train word types (count >= 3), excluding the rare band. Rare band: word types ranked beyond 1000 in a Gutenberg vocabulary built from 50 public-domain English Project Gutenberg texts (newly sampled).
- Full run: 193,287 predictor types; 26,970 rare-band types; tokenizer text 50 MB of WikiText with rare-band words removed (verified zero rare-band occurrences).
- Pre-registered decision rule: the unigram-minus-BPE difference in Spearman on the boundary condition (C3) must be at least +0.02 with a 95% paired-bootstrap interval above zero, in both vocabulary cells; overall confirmation also needs the same sign and a positive gain over random cuts.
- Full-run result: NOT confirmed. Vocabulary 8000: BPE Spearman 0.2273, unigram 0.2059, unigram-minus-BPE = -0.0214, 95% CI [-0.0298, -0.0126]. Vocabulary 16000: BPE 0.2111, unigram 0.1900, difference = -0.0211, 95% CI [-0.0305, -0.0118]. Both intervals lie below zero, opposite to the hypothesised direction. Gains of real boundaries over random cuts were about zero. Placebo test: no permuted draw reached +0.02.

THE NOTEBOOK DEMO (what the reader will run):
- Runs the same code as the study, on a curated subset: 1,000 predictor types sampled at random (seed 0) from the 193,287, and 300 rare-band types sampled at random (seed 0) from the 26,970. Both subsets come from the study's own saved outputs; no internet download.
- Tokenizer text in the demo is a stand-in: a shuffled list of the 1,000 predictor words (repeated by count, capped), NOT WikiText sentences. Rare-band words are absent from it by construction, and the leakage check still runs.
- Tokenizer vocabulary in the demo is 1,000 (the full study uses 8000 and 16000). Bootstrap resamples in the demo: 200 (full study: 2000). Random-cut seeds: 5 (same as full study).
- Demo output is a small example of the pipeline, NOT evidence for or against the study. Its numbers will differ from the full run, and it should be read as a check that the code runs and that the decision rules are applied.
- The data are loaded from a GitHub raw URL, with a local file fallback named mini_demo_data.json.
- Install cell: installs sentencepiece 0.2.0 and loguru 0.7.3 always; numpy 2.0.2, scipy 1.16.3, pyarrow 18.1.0 and matplotlib 3.10.0 only when not running on Colab (Colab already has them). Python 3.12.
- Download functions from the original script (Gutenberg and WikiText) are kept in the notebook but are not called.

CELLS TO WRITE (ids in this exact order):
1. "title": H1 title "Tokenizer choice and word-frequency prediction (demo)", then a short description of the question, the data, the model, and what the reader will see when it runs (a table of printed rule outcomes and two plots), and how long it takes.
2. "setup_install": what the install cell does and why core packages are guarded.
3. "setup_imports": the imports and the figure style block used for every plot in this run.
4. "data_load": what load_data() does: tries the GitHub URL, falls back to the local mini_demo_data.json.
5. "config": explains the config cell: the smallest values that run, and that the full study values (8000, 16000 vocabularies; 2000 resamples; 50 MB tokenizer text) are written in comments. Say the demo reduces vocabulary to 1000 and resamples to 200.
6. "setup_run": explains the logging, the output folder and the deviations list (download functions kept, not called; tokenizer text is a stand-in; the Gutenberg-based quantiles now describe only the sampled rare band).
7. "stage_rare_band": what the rare-band types and their Gutenberg counts and ranks are, and why ranks are taken from the saved full run.
8. "stage_predictor": the predictor types and their WikiText counts; overlap statistics (rare band and predictor set are disjoint).
9. "stage_tokenizer_text": tokenizer text construction, the stand-in, and the zero-leakage assertion.
10. "stage_tokenizers": training sentencepiece BPE and unigram at each vocabulary, and segmenting every word into pieces and internal cut positions.
11. "stage_char_kn": the interpolated Kneser-Ney 5-gram: out-of-fold scores for predictor types, scores for rare-band types, and the top-1000 sanity diagnostic (a diagnostic, not a gate).
12. "stage_ridge": the predictor sets C0 to C4 (C0 character model only; C1 length and piece count; C2 adds KN; C3 adds boundary gaps; C4 adds random cuts matched on count, averaged over seeds), ridge fits with alpha chosen by 5-fold CV, and the paired bootstrap over rare-band types.
13. "stage_decision": the decision: the pre-registered rule, each rule's outcome, outputs written to the demo output folder.
14. "results_intro": introduction to the results table and plots: what each row is (every rule, including those not met).
Do not write a closing or interpretation cell; that comes later.

Return the JSON array in your final message as well.
```

### [5] SYSTEM-USER prompt · 2026-12-23 14:51:46 UTC

```
Build a Jupyter notebook demo and test-run it. Work only inside the workspace W=/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_F4ORJqwVs9Ey . Do not write anywhere else except the disposable test venv named below (it is created by the test command). Do not create a folder named scratch. Do not touch .aii or any other existing file except as stated.

INPUTS (read-only):
- Original script: /work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_2/gen_art/gen_art_experiment_5/method.py (795 lines). Its stages are in main(); helper functions are at module level (lines ~1-400ish).
- Curated data already built: W/mini_demo_data.json (keys: metadata, predictor_types [{input, wikitext_count}] x1000, rare_band_types [{input, gutenberg_count, gutenberg_rank, wikitext_count}] x300, full_run_reference). Do not edit it.
- Markdown cell texts: W/build/md_cells.json, a JSON array of {"id","text"}. Use these texts verbatim as markdown cells, in this order of ids: title, setup_install, setup_imports, data_load, config, setup_run, stage_rare_band, stage_predictor, stage_tokenizer_text, stage_tokenizers, stage_char_kn, stage_ridge, stage_decision, results_intro. Do not edit wording. (Known wording issues to be fixed later by the author; leave as is.)

OUTPUT: W/code_demo.ipynb (nbformat 4, kernel python3). Build it with a generator script W/build/make_notebook.py that you write (plain json, no nbformat dependency needed). Cell order:
1. markdown title
2. markdown setup_install, then code INSTALL
3. markdown setup_imports, then code IMPORTS
4. markdown data_load, then code DATA_LOAD
5. markdown config, then code CONFIG
6. markdown setup_run, then code SETUP_RUN
7. (the helper functions) code FUNCTIONS: all module-level defs from method.py copied unchanged (strip_gutenberg, http_get, build_reserve, count_text, load_wikitext_articles, wikitext_counter, write_tokenizer_text, leakage_scan, train_sentencepiece, segment, gap_matrix, random_gap_matrix, class CharKN, fit_ridge, pred_ridge, select_alpha, oof_ridge, spearman, pearson_fast, paired_bootstrap, quantiles, _truncate_strings, write_schema_outputs) plus the constants block (RARE_RANK ... PREREGISTERED_RULE, and the regex constants WS/URLs too). Put this cell right after the imports cell actually: order = title, install, imports, FUNCTIONS, data_load, config, setup_run, ... Do NOT include the `def main` or `if __name__` block.
8. markdown stage_rare_band, code STAGE_RARE
9. markdown stage_predictor, code STAGE_PREDICTOR
10. markdown stage_tokenizer_text, code STAGE_TOKTEXT
11. markdown stage_tokenizers, code STAGE_TOKENIZERS
12. markdown stage_char_kn, code STAGE_KN
13. markdown stage_ridge, code STAGE_RIDGE
14. markdown stage_decision, code STAGE_DECISION
15. markdown results_intro, code RESULTS (table + plots)

CODE CELL CONTENTS:

INSTALL (exact pattern):
import subprocess, sys
def _pip(*a): subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-q', *a])
_pip('sentencepiece==0.2.0', 'loguru==0.7.3')
if 'google.colab' not in sys.modules:
    _pip('numpy==2.0.2', 'scipy==1.16.3', 'pyarrow==18.1.0', 'matplotlib==3.10.0')

IMPORTS: the original import block from method.py unchanged (argparse, csv, gc, gzip, io, json, math, pickle, random, re, sys, time, urllib.request, collections.Counter, pathlib.Path, numpy as np, pyarrow.parquet as pq, sentencepiece as spm, loguru logger, scipy.stats rankdata), plus `import tempfile`, then `import http.client` and `import urllib.request` already present, then the figure_style block below copied VERBATIM at the end of this cell:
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
Also set at the top of the FUNCTIONS cell: WS = Path.cwd()  (replaces Path(__file__).resolve().parent; __file__ does not exist in a notebook).

FUNCTIONS: copied unchanged from method.py (see above). Do not alter bodies.

DATA_LOAD: exactly this:
GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/main/round-2/experiment-5/demo/mini_demo_data.json"
then the load_data() function exactly as:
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
data = load_data()

CONFIG (absolute minimum values, originals in comments):
VOCABS = [1000]            # full study: [8000, 16000]
B_RESAMPLES = 200          # bootstrap resamples; full study: 2000
SEEDS = 5                  # random-cut seeds (same as full study)
TOK_MB = 2                 # cap on tokenizer text, MB; full study: 50

SETUP_RUN: 
random.seed(0); np.random.seed(0)
OUT_DIR = WS / "demo_out"; OUT_DIR.mkdir(parents=True, exist_ok=True); (OUT_DIR / "logs").mkdir(exist_ok=True)
SCRATCH = Path(tempfile.mkdtemp(prefix="tok_demo_"))   # never inside the workspace
TOK_BYTES = int(TOK_MB * 1024 * 1024)
setup_logging(OUT_DIR)
t0 = time.time()
deviations = [ the 8 original deviation strings from main() verbatim, then these notebook deviations:
 "Notebook demo: Gutenberg and WikiText downloads are not run; the rare band and predictor counts come from mini_demo_data.json, a random sample (seed 0) of 1000 predictor types and 300 rare-band types from the full run's saved outputs.",
 "Notebook demo: tokenizer text is a stand-in built from the predictor words (each repeated up to 20 times, shuffled, 12 words per line), not WikiText sentences; rare-band words are absent by construction and the leakage scan still runs.",
 "Notebook demo: vocabulary 1000 (full study 8000, 16000); bootstrap resamples 200 (full study 2000).",
 "Notebook demo: Gutenberg quantiles describe only the 300 sampled rare-band types.",
]
Note: the original's `if small:` branch and the "SMALL MODE" line are NOT included.

STAGE_RARE (replaces main() stage 1 build_reserve call; the download function stays unused):
G = {t["input"]: t["gutenberg_count"] for t in data["rare_band_types"]}
G_rank = {t["input"]: t["gutenberg_rank"] for t in data["rare_band_types"]}   # ranks from the full run, all > 1000
G_order = sorted(G, key=lambda w: (G_rank[w]))
T = sorted(G, key=lambda w: G_rank[w]); T_set = set(T)
assert all(G_rank[w] > RARE_RANK for w in T)
(OUT_DIR / "gutenberg_counts.json").write_text(json.dumps({"rule": "...same string as original...", "n_books": "demo sample", "rare_band_size": len(T), "types": [[w, G_rank[w], G[w]] for w in G_order]}))
logger.info(f"Gutenberg sample: |T|={len(T)}")
Keep the original rule string from method.py.

STAGE_PREDICTOR (replaces the load_wikitext_articles / wikitext_counter calls, and builds the W/P sets; keep the rest of the original main() body lines for W, W_order, W_rank, P, overlap, logger.info(overlap), quant):
predictor_counts = {p["input"]: p["wikitext_count"] for p in data["predictor_types"]}
rare_wc = {t["input"]: t["wikitext_count"] for t in data["rare_band_types"]}
wc = Counter({**predictor_counts, **rare_wc})
W = {w: c for w, c in wc.items() if c >= MIN_COUNT}
then the original lines: W_order, W_rank, P = sorted(...), overlap = {...}, logger.info, quant = {...} (copied from main, unchanged).

STAGE_TOKTEXT (replaces load_wikitext_articles; uses stand-in):
rng = random.Random(0)
word_lines = []
for p in data["predictor_types"]:
    word_lines += [p["input"]] * min(p["wikitext_count"], 20)
rng.shuffle(word_lines)
articles = [" ".join(word_lines[i:i + 12]) for i in range(0, len(word_lines), 12)]   # one line per article; written as-is
Then: tok_text = SCRATCH / "tokenizer_text_standin.txt"; tt_info = write_tokenizer_text(articles, list(range(len(articles))), len(articles), T_set, tok_text, TOK_BYTES) (all articles used; note the original used only half A: n_half = len//2; here n_half = len(articles)), then del articles; gc.collect(); leak = leakage_scan(tok_text, T_set); assert leak["rare_type_occurrences_in_tokenizer_text"] == 0, "LEAKAGE: rare types in tokenizer text"; tt_info.update(leak); logger.info(...).
Keep the original `all_words = P + T` etc. for the next stage (in STAGE_TOKENIZERS).
IMPORTANT: write_tokenizer_text splits articles on "\n"; each article is one line so that works.

STAGE_TOKENIZERS: copy original main() stage 5/6 loop verbatim (tok_stats, all_words, nP, seg loop over vocabs), replacing `scratch` with SCRATCH, `tok_text` as defined, `vocabs` with VOCABS. Then long_share line. Copy verbatim.

STAGE_KN: copy original stage 7 verbatim (folds, KN OOF loop, full_model, kn_all, sanity block).
STAGE_RIDGE: copy original stage 8 + 9 verbatim (the for vocab loop with arms, the contrasts, the boot), replacing `vocabs`->VOCABS, `B`->B_RESAMPLES, `args.seeds`->SEEDS (also `S = args.seeds` -> `S = SEEDS`, and `range(args.seeds)` -> `range(SEEDS)`).
STAGE_DECISION: copy original stage 10 (decision) and 11 (method_out dict, scores CSV written to OUT_DIR/"scores_frozen_predictor.csv"), then call write_schema_outputs(OUT_DIR, method_out, scores_cols, all_words, nP, G_rank, G, wc) and logger.info done. Replace `out` with OUT_DIR, `args.mode` with the string "notebook-demo", `args.seeds` with SEEDS, `n_books` in config with "demo sample", `tok_bytes` -> TOK_BYTES, `vocabs` -> VOCABS, `B` -> B_RESAMPLES. Note: `reserve` entry in method_out used json.loads((out/"reserve_ids.json").read_text()) in the original; here replace with {"description": "demo sample from mini_demo_data.json", "n_predictor_types": len(P), "n_rare_band_types": len(T)}. Also the original `write_schema_outputs` expects gut_count/gut_rank for T words only; fine.
Keep `cell["alphas"]` etc. unchanged.

RESULTS (new code; not in original):
- For each vocab v in VOCABS print a table with one row per rule: columns rule, demo value (with CI), full-run value (from data["full_run_reference"]["per_vocab"][str(v)] and ["decision"]), threshold, met (yes/no). Rules per vocab: (a) C3 unigram-minus-BPE point >= +0.02; (b) its 95% CI lower bound > 0; (c) gain over random cuts positive for BPE; (d) for unigram; then overall: same sign across vocab cells; gain-over-random positive both tokenizers both cells; confirmed. Use plain f-strings and fixed-width formatting, no new packages. Print every rule, met or not.
- Figure 1: grouped bars of Spearman for C0_kn, C1, C2, C3, C4 mean-over-seeds for BPE (COLOURS["baseline"]) and unigram (COLOURS["method"]) at vocab VOCABS[0], using results[f"vocab_{v}"]["arms"] values ["spearman"]; C4 mean from arms f"C4_{key}_mean_over_seeds". Use constrained layout; no own colours/fonts.
- Figure 2: for each vocab, the demo unigram-minus-BPE point with its 95% CI as an errorbar (COLOURS["method"]) next to the full-run value (COLOURS["baseline"]). Both in one axis, x labels = "demo v=..." "full run v=...".
- plt.show() at end.
Remember: no hardcoded numbers in the code other than the config.

Also in the test, scale: keep it minimal.

TEST:
1. Build the notebook with make_notebook.py (regenerate on any fix; edit the generator or cell sources, not the .ipynb by hand).
2. Test run, from the workspace:
UV_VENV_CLEAR=1 UV_CACHE_DIR=/work/work/run_KZgj4kxUrQzT/.shared_cache/uv uv venv -q --seed --python 3.12 /work/work/run_KZgj4kxUrQzT/.shared_cache/nb_test_envs/art_F4ORJqwVs9Ey-8478b96c2ca5
UV_CACHE_DIR=/work/work/run_KZgj4kxUrQzT/.shared_cache/uv uv pip install -q --python /work/work/run_KZgj4kxUrQzT/.shared_cache/nb_test_envs/art_F4ORJqwVs9Ey-8478b96c2ca5/bin/python jupyter ipykernel
cd W && /work/work/run_KZgj4kxUrQzT/.shared_cache/nb_test_envs/art_F4ORJqwVs9Ey-8478b96c2ca5/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 code_demo.ipynb --output code_demo.ipynb
Run the venv creation and install in the foreground (they may take minutes). Run nbconvert with the Bash timeout set to 600000 ms. Do not start a second test while one runs. Do not delete the venv.
3. If a cell fails, fix the generator, regenerate, retest. Fix at most 6 cycles. Expected errors: sentencepiece vocab too large (the hard_vocab_limit fallback is in the original; if training still fails, lower VOCABS to [500] and note it), numpy/scipy issues.
4. Record the total runtime (time the nbconvert command) and the printed outputs of the RESULTS cell.

REPORT (compact, under 300 words): paths of files created; test pass/fail; runtime in seconds; the list of changes you made to the copied code beyond this brief (exact, short); the RESULTS cell text output (the full table, verbatim); any warnings. Do not paste the whole notebook. Also list the number of cells in each cell type.
```

### [6] SYSTEM-USER prompt · 2026-12-23 15:22:28 UTC

```
Workspace W=/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_F4ORJqwVs9Ey. Existing generator: W/build/make_notebook.py, cell sources in W/build/cells/*.py (CONFIG.py holds the config). Do not edit any other file, do not create a folder named scratch, do not touch .aii.

Task (one scale-up round):
1. In W/build/cells/CONFIG.py change B_RESAMPLES = 200 to B_RESAMPLES = 2000 and update its comment to say the full study value is also 2000 (remove the "full study: 2000" wording if it says otherwise). Keep VOCABS = [1000] and everything else unchanged.
2. Regenerate: cd W && python3 build/make_notebook.py (if the script needs to be run with a particular interpreter, use /usr/bin/env python3). Do not hand-edit code_demo.ipynb.
3. Test run exactly as before:
UV_VENV_CLEAR=1 UV_CACHE_DIR=/work/work/run_KZgj4kxUrQzT/.shared_cache/uv uv venv -q --seed --python 3.12 /work/work/run_KZgj4kxUrQzT/.shared_cache/nb_test_envs/art_F4ORJqwVs9Ey-8478b96c2ca5
UV_CACHE_DIR=/work/work/run_KZgj4kxUrQzT/.shared_cache/uv uv pip install -q --python /work/work/run_KZgj4kxUrQzT/.shared_cache/nb_test_envs/art_F4ORJqwVs9Ey-8478b96c2ca5/bin/python jupyter ipykernel
cd W && /work/work/run_KZgj4kxUrQzT/.shared_cache/nb_test_envs/art_F4ORJqwVs9Ey-8478b96c2ca5/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 code_demo.ipynb --output code_demo.ipynb
Use Bash timeout 600000 for the nbconvert step. Time the whole nbconvert run in seconds.
4. If it fails, fix in the cell source file, regenerate, retest (max 3 cycles). Do not change VOCABS.
5. Do NOT delete demo_out/ or the venv.

Report in under 200 words: pass/fail, nbconvert runtime in seconds, the full text of the RESULTS cell stdout (copy verbatim from the executed notebook's outputs, e.g. via python3 reading code_demo.ipynb and printing the stream output of the cell whose source starts with the RESULTS header, or grep the output), and any errors or warnings.
```

### [7] SYSTEM-USER prompt · 2026-12-23 15:28:19 UTC

```
Revise the markdown cells of a demo notebook. The current texts are in the file /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_F4ORJqwVs9Ey/build/md_cells.json (a JSON array of {"id","text"}). Read it first. Apply ONLY the changes listed below, keep everything else verbatim, then write the full revised array (same ids in the same order, plus the new closing cell appended at the end) to the same file, and return the same JSON array in your final message. Use they/them for any unspecified person. Plain, precise, no hype.

FACTS (final):
- Demo run: 1,000 predictor types and 300 rare-band types sampled at random (seed 0) from the study's saved outputs; tokenizer vocabulary 1,000 (full study: 8,000 and 16,000); bootstrap resamples 2,000 (same as full study); random-cut seeds 5; tokenizer text is a stand-in list of predictor words (not WikiText). Whole notebook runs in about one minute on a CPU (measured 47 seconds including the install cell).
- Demo results (vocabulary 1,000, single cell): C3 unigram-minus-BPE = +0.0834, 95% CI [-0.0414, +0.2000]. Gain over random cuts: BPE -0.0145, CI [-0.0550, +0.0230]; unigram +0.0018, CI [-0.0447, +0.0490]. Rules: point >= +0.02 MET; CI lower bound > 0 NOT MET; gain over random cuts positive for BPE NOT MET; for unigram point MET. Overall: not confirmed (only one cell, so the cell-level rule cannot pass in both cells).
- Full study (vocabularies 8000 and 16000), the artifact's own result: 8000: unigram-minus-BPE = -0.0214, CI [-0.0298, -0.0126]; 16000: -0.0211, CI [-0.0305, -0.0118]. Both cells fail the point bar (needs +0.02) and the CI rule. Not confirmed. Both intervals are entirely below zero, opposite to the hypothesised direction.
- The demo's point estimate has the OPPOSITE sign to the full study's (positive vs negative). Its interval is far wider (300 rare types, a 1,000-piece tokenizer on a stand-in text) and includes zero, so the demo cannot support or contradict either direction.

CHANGES TO MAKE:
1. id "title": change "2,000"-related wording so it says the demo uses 1,000 predictor types, 300 rare-band types, vocabulary 1,000 and 2,000 bootstrap resamples; change the runtime claim to "about one minute on a CPU". Keep the rest.
2. id "setup_install": replace the sentence "All installs are pinned to the versions used in the full study." with "Versions match the Colab runtime, so the notebook behaves the same there and locally."
3. id "config": replace the sentence about bootstrap resamples with: "Bootstrap resamples are 2,000, the same as the full study." Keep the vocabulary sentence but state it as: "Tokenizer vocabulary is 1,000 (the full study uses 8,000 and 16,000)." Remove any claim that resamples are 200.
4. id "setup_run": no change except: the deviation about vocabulary should read "vocabulary 1,000 (full study 8,000 and 16,000)" if it mentions vocabulary; remove any mention of 200 resamples.
5. id "stage_char_kn": replace the phrase "in-fold scores are computed for each rare-band type" with "scores for rare-band types come from a model fitted on all predictor types".
6. id "stage_ridge": replace "(200 resamples in the demo, 2,000 in the full study)" with "(2,000 resamples, the same as the full study)".
7. id "stage_decision": replace the sentence about what is written with: "The cell writes the decision record (every rule's outcome), the per-condition Spearman values and the bootstrap intervals to the demo output folder, along with the per-type scores." Keep the rest.
8. id "results_intro": keep; add one sentence at the end: "The full-run column shows the saved result of the full study for vocabularies 8,000 and 16,000, which the demo does not rerun."
9. NEW id "results_closing" appended at the end, title "## What the demo shows", 3 to 6 short sentences, covering: the demo's point estimate is positive (+0.083), opposite in sign to the full study (-0.021 at 8,000 and -0.021 at 16,000); the demo meets the point bar but fails the interval rule and the random-cut rule, so it is not confirmed; the full study fails both cells; the demo's interval is wide and includes zero, so a sample of this size is a pipeline check and is not evidence for or against the study; the full study result stands as the artifact's own result.

Return the complete revised JSON array in your final message.
```

### [8] SYSTEM-USER prompt · 2026-12-23 15:30:25 UTC

```
Workspace W=/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_F4ORJqwVs9Ey. Do not create a folder named scratch; do not touch .aii; do not delete the venv or demo_out.

1. Edit W/build/cells/SETUP_RUN.py: the deviation string that says "bootstrap resamples 200 (full study 2000)" must become "Notebook demo: vocabulary 1000 (full study 8000, 16000); bootstrap resamples 2000 (same as full study)." Change nothing else in that file.
2. Check W/build/make_notebook.py reads markdown from W/build/md_cells.json (the ids title, setup_install, setup_imports, data_load, config, setup_run, stage_rare_band, stage_predictor, stage_tokenizer_text, stage_tokenizers, stage_char_kn, stage_ridge, stage_decision, results_intro, and NEW results_closing). Make sure results_closing is placed after the RESULTS code cell (last cell). If the generator uses a fixed id list, add results_closing to it, placed after RESULTS. Do not edit wording of any markdown.
3. Regenerate: cd W && python3 build/make_notebook.py
4. Verify the notebook: cell count should be 30 (15 markdown+code pairs plus closing markdown = 16 markdown, 14 code). Print the cell types and the first line of each cell.
5. Test run:
UV_VENV_CLEAR=1 UV_CACHE_DIR=/work/work/run_KZgj4kxUrQzT/.shared_cache/uv uv venv -q --seed --python 3.12 /work/work/run_KZgj4kxUrQzT/.shared_cache/nb_test_envs/art_F4ORJqwVs9Ey-8478b96c2ca5
UV_CACHE_DIR=/work/work/run_KZgj4kxUrQzT/.shared_cache/uv uv pip install -q --python /work/work/run_KZgj4kxUrQzT/.shared_cache/nb_test_envs/art_F4ORJqwVs9Ey-8478b96c2ca5/bin/python jupyter ipykernel
cd W && /work/work/run_KZgj4kxUrQzT/.shared_cache/nb_test_envs/art_F4ORJqwVs9Ey-8478b96c2ca5/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 code_demo.ipynb --output code_demo.ipynb
Bash timeout 600000 for the nbconvert step. Time it. Fix errors in the cell source files, regenerate, retest (max 3 cycles).
6. Report in under 150 words: pass/fail, runtime in seconds, cell counts, whether the ids list in the generator now includes results_closing, and whether the last cell's rendered markdown is present. Also grep the executed notebook for the string "GITHUB_DATA_URL = \"https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/main/round-2/experiment-5/demo/mini_demo_data.json\"" and report True or False.
```

### [9] SYSTEM-USER prompt · 2026-12-23 15:37:00 UTC

```
Write the file /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_F4ORJqwVs9Ey/README.md (overwrite the existing draft; read it first for reference only). The README is read as the front page of a small GitHub repository. Use GitHub-flavoured markdown. Keep it under about 60 lines. Use they/them for any unspecified person. Do not write any absolute file paths (no /work/..., no /tmp/...); use relative paths only.

FACTS:
- Study: does the choice of subword tokenizer (BPE vs unigram from sentencepiece, vocabularies 8000 and 16000) change how well a frozen character-level predictor (interpolated Kneser-Ney character 5-gram plus ridge regression on boundary indicators, piece count and word length) ranks English word frequencies? Predictor trained on WikiText-103 word types (count >= 3) outside a rare band; rare band = Gutenberg types ranked beyond 1000 from 50 newly sampled public-domain English Project Gutenberg texts (26,970 types); predictor set 193,287 types.
- Pre-registered rule: unigram-minus-BPE Spearman difference on the boundary condition C3 must be at least +0.02 with a 95% paired-bootstrap interval above zero in both vocabulary cells. Full-run result: NOT confirmed. 8000: -0.0214, CI [-0.0298, -0.0126]; 16000: -0.0211, CI [-0.0305, -0.0118]. Both intervals below zero.
- This repository contains a DEMO notebook, not the full run. Demo: 1,000 predictor types and 300 rare-band types sampled at random (seed 0) from the full run's saved outputs; vocabulary 1,000; 2,000 bootstrap resamples; tokenizer training text is a stand-in list of predictor words (not WikiText). Demo result: not confirmed; point estimate +0.083 (opposite sign), interval wide and includes zero. The demo is a pipeline check, not evidence for or against the study. The full-run result is the artifact's own result.
- Runtime about one minute on a CPU. Python 3.12. Colab-compatible install cell: Colab's core packages are not reinstalled on Colab; sentencepiece 0.2.0 and loguru 0.7.3 installed everywhere.
- The data loader tries a GitHub raw URL first and falls back to the local mini_demo_data.json.

LAYOUT (include each as a line in a layout list):
- code_demo.ipynb: the demo notebook, 14 code cells with stored outputs from the last run.
- mini_demo_data.json: the curated subset the notebook reads (about 92 KB): predictor types with WikiText counts, rare-band types with Gutenberg counts and ranks, and the full run's reference numbers.
- build/make_demo_data.py: builds mini_demo_data.json from the artifact's saved outputs (usage: python3 build/make_demo_data.py <artifact output dir> <output json path>). The artifact output dir holds scores_frozen_predictor.csv and full_method_out.json.
- build/make_notebook.py, build/cells/*.py, build/md_cells.json: the sources the notebook is generated from (regenerate with python3 build/make_notebook.py).
- demo_out/: written by the notebook when it runs (method_out.json, full_/mini_/preview_method_out.json, scores_frozen_predictor.csv, gutenberg_counts.json, logs/run.log). Its current contents are from the last run.
- .aii/manifest.yaml: storage decisions; no heavy files, so no entries.

HOW TO RUN: open code_demo.ipynb in Jupyter or Colab and run all cells, or run: jupyter nbconvert --to notebook --execute code_demo.ipynb --output code_demo.ipynb

SECTION "Restoring removed files": nothing has been deleted from this directory. Say so in one sentence, and say that mini_demo_data.json can be rebuilt with build/make_demo_data.py from the artifact's saved outputs.

Also a short "What the full study found" section with the full-run numbers above, one paragraph.

Return the full README text in your final message as well.
```
