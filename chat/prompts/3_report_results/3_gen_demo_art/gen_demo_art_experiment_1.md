# gen_demo_art_experiment_1 — report_results

> Phase: `gen_paper_repo` · `gen_demo_art`
> Run: `run_zN-FaQtCzg-4` — BPE versus unigram tokenization changes character-model word-frequency predictions by small amounts whose sign varies with design
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_demo_art_experiment_1` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-12-23 02:54:35 UTC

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
Your workspace: `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_MKGQb1BjF9-W`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_MKGQb1BjF9-W/`:
GOOD: `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_MKGQb1BjF9-W/file.py`, `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_MKGQb1BjF9-W/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace

Put downloads, unpacked archives, caches and intermediate files in `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_MKGQb1BjF9-W/scratch/`. A folder named `scratch` is never kept, anywhere: whatever a later step or a reader needs goes elsewhere in the workspace.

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
id: art_MKGQb1BjF9-W
type: experiment
title: BPE and unigram predict word frequency alike
summary: |-
  This experiment tested whether the choice between BPE and unigram (SentencePiece) tokenizers changes how well word-piece boundaries predict English word frequency. Data came from WikiText-103 raw (CC BY-SA): 218,770 distinct lowercase words appearing at least 3 times, split into common (ranks 1 to 1,000) and rare (beyond 1,000) bands. Each band was split in half at random, one for training and one held out for testing (500 common, 108,885 rare test words). Tokenizers were trained on the first 50 MB of training text with all held-out word occurrences removed, producing cross-fitted vocabularies of 8,000 and 16,000 pieces for both BPE and unigram.

  The predictor was ridge regression on log word count, with features: a character 5-gram Kneser-Ney language-model score per letter (the baseline), word length, the number of pieces, and binary piece-boundary indicators. Controls were the baseline alone, random cut positions matched to each tokenizer's piece count averaged over 5 seeds, and a model with length and piece count only.

  Metric: Spearman rank correlation on held-out rare words, with paired bootstrap (2,000 resamples, stratified by rank band) for 95% intervals. Rare-word Spearman values: boundary-free letter model 0.308, BPE 0.333 (8k) and 0.333 (16k), unigram 0.320 (8k) and 0.323 (16k), random cuts matched to unigram 0.318 and 0.319, random cuts matched to BPE 0.332 and 0.331, length and piece count alone 0.192 (8k) and 0.223 (16k).

  Primary contrast (unigram minus BPE, rare words): 8k -0.0130 (95% interval -0.0158 to -0.0104), 16k -0.0105 (interval -0.0132 to -0.0076). The preset rule required at least +0.02 with the interval above zero at both sizes. Decision: null. The sign is opposite to the hypothesis at both sizes, with BPE predicting slightly better than unigram. Effects are about 0.01 in rank correlation. Random cuts matched to a tokenizer sat slightly below the real boundaries, so the boundaries carry a small signal beyond piece count alone.

  Deviations: tokenizers were cross-fitted after the original single-corpus design created a train/test difference in how frequent words were segmented. The baseline's training-half scores were computed out-of-fold. A sanity check that the letter model should score above zero on common words failed (-0.059), diagnosed as a property of the letter feature on the top 1,000 words, not a code error. A reserve of 50 Project Gutenberg books was downloaded and counted but not scored. Morphological quality of the segmentations was not tested (no gold standard was used).
workspace_path: >-
  /work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_1/gen_art/gen_art_experiment_1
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
Raw data URL: https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/main/round-1/experiment-1/demo/mini_demo_data.json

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
GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/main/round-1/experiment-1/demo/mini_demo_data.json"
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
To test-run the notebook in a clean environment (simulating Colab), use the disposable venv at `/work/work/run_zN-FaQtCzg-4/.shared_cache/nb_test_envs/art_MKGQb1BjF9-W-5a98895a6f6c`. It is on this machine's local disk, outside your workspace, which is on a slow network volume: never create a venv inside your workspace.
```bash
UV_VENV_CLEAR=1 UV_CACHE_DIR=/work/work/run_zN-FaQtCzg-4/.shared_cache/uv uv venv -q --seed --python 3.12 /work/work/run_zN-FaQtCzg-4/.shared_cache/nb_test_envs/art_MKGQb1BjF9-W-5a98895a6f6c
UV_CACHE_DIR=/work/work/run_zN-FaQtCzg-4/.shared_cache/uv uv pip install -q --python /work/work/run_zN-FaQtCzg-4/.shared_cache/nb_test_envs/art_MKGQb1BjF9-W-5a98895a6f6c/bin/python jupyter ipykernel
/work/work/run_zN-FaQtCzg-4/.shared_cache/nb_test_envs/art_MKGQb1BjF9-W-5a98895a6f6c/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 code_demo.ipynb --output code_demo.ipynb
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
TODO 6. Verify: (1) code_demo.ipynb contains GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/main/round-1/experiment-1/demo/mini_demo_data.json" exactly, (2) mini_demo_data.json exists, (3) uses GitHub URL pattern not just open('mini_demo_data.json').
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

### [2] SKILL-INPUT — aii-colab · 2026-12-23 02:54:39 UTC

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

### [3] SKILL-INPUT — aii-long-running-tasks · 2026-12-23 02:54:39 UTC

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

### [4] SYSTEM-USER prompt · 2026-12-23 02:56:05 UTC

```
Write reader-facing markdown for a Jupyter demo notebook. Return ONLY a JSON object (no code fence, no commentary) mapping these keys to markdown strings. Keep each cell short: 2-6 sentences or a short bullet list. Plain, precise, no hype. Do not claim results you were not given.

Facts about the notebook:
- Artifact: "BPE and unigram predict word frequency alike" (experiment).
- Question: does the choice between BPE and unigram (SentencePiece) tokenizers change how well word-piece boundaries predict English word frequency, beyond a character 5-gram Kneser-Ney baseline?
- Data: WikiText-103 raw word types (lowercase [a-z]+ runs appearing at least 3 times; 218,770 types in the full study). Types are split by rank band (ranks 1-1000 = common band A; the rest = rare band B), then each band is split in half at random (seed 0): one half TRAIN, one half TEST.
- Model: ridge regression (RidgeCV) predicting log count from features: character 5-gram KN log-probability per letter (baseline), word length, number of tokenizer pieces, and binary piece-boundary indicators. Controls: baseline only (C0), random cut positions matched to each tokenizer's piece count averaged over 5 seeds (C3, C4), length + piece count only (C5, C5B), pure-noise features (N0).
- Metric: Spearman correlation on held-out rare (band B) test words; paired band-stratified bootstrap for 95% intervals.
- Pre-registered decision rule: confirmed only if the unigram-minus-BPE rare-word gain is at least +0.02 with the 95% interval above zero at both vocabulary sizes (8k and 16k), same sign.
- Full study result (reference, from the full run, not from this notebook): rare-word Spearman boundary-free letter model 0.308, BPE 0.333 (8k) and 0.333 (16k), unigram 0.320 (8k) and 0.323 (16k). Unigram minus BPE: 8k -0.0130 (interval -0.0158 to -0.0104), 16k -0.0105 (interval -0.0132 to -0.0076). Decision: null. BPE predicted slightly better than unigram at both sizes. Random cuts matched to a tokenizer sat slightly below its real boundaries.
- Demo configuration (this notebook, smaller than the study): 100 curated word types (25 per band x split) instead of 218,770; tokenizer corpus of 2,000 WikiText-103 raw training lines (about 0.6 MB) instead of 50 MB; vocabulary 500 instead of 8k and 16k; 10 bootstrap resamples instead of 2,000. Therefore the demo shows that the pipeline runs end to end; its numbers are a smoke test and must not be read as the study's findings.
- Notebook runtime budget: about 10 minutes on Colab CPU.

Keys and what each should contain:
- "title": cell 1, a level-1 title "BPE vs unigram tokenizers and word-frequency prediction" followed by a short description (what the notebook does, the data, the model, what the reader will see when it runs, and the demo-scale caveat above).
- "setup_install": heading "Install dependencies" with one sentence: Colab already has numpy, scipy, scikit-learn, matplotlib and pandas; locally the install cell pins the same versions; loguru and sentencepiece are installed everywhere.
- "setup_imports": heading "Imports and plot style", one sentence on the shared figure style.
- "data": heading "Load the demo data", one sentence: the data comes from the GitHub URL with a local fallback to mini_demo_data.json.
- "config": heading "Configuration", explain that the config cell holds all tunable values; they start at the minimum that produces output; the full-study values are listed in comments in the cell.
- "stage_words": heading "Word types and rank-band split" — explain that the demo data already carries the split labels from the full run, so the split is read from the data instead of recomputed.
- "stage_corpus": heading "Tokenizer corpus without test words" — explain that every whitespace token containing a TEST word is removed before tokenizer training, so test words are never seen by the tokenizer.
- "stage_tokenizers": heading "BPE and unigram tokenizers" — explain sentencepiece training and that each word is segmented by a tokenizer that never saw its own occurrences (cross-fitting).
- "stage_random": heading "Random boundary controls" — explain matched random cut positions.
- "stage_char": heading "Character 5-gram Kneser-Ney feature" — explain the baseline feature, out-of-fold scoring of train words.
- "stage_ridge": heading "Boundary features and ridge regression" — one or two sentences.
- "stage_eval": heading "Spearman evaluation and paired bootstrap" — explain the metric and the bootstrap resampling of common and rare test words.
- "stage_decision": heading "Decision rule and sensitivity check" — state the pre-registered rule above and that the sensitivity check varies the Kneser-Ney discount.
- "results": heading "Results" — one sentence: the table and plot are drawn from the values the run computed.

Return the JSON object only.
```

### [5] SYSTEM-USER prompt · 2026-12-23 02:57:17 UTC

```
Revise ONE sentence in a markdown cell. Old text (the cell "stage_ridge"):
"## Boundary features and ridge regression\n\nRidgeCV predicts log word count from the character 5-gram score, word length, number of tokenizer pieces and binary piece-boundary indicators at each character position. The penalty is chosen by leave-one-out cross-validation inside the training set."

Change: the penalty is chosen by 5-fold cross-validation (RidgeCV with cv=5 over 13 alphas from 1e-3 to 1e3), not leave-one-out. Keep everything else identical. Also keep the sentence about the features accurate: the boundary indicators are 15 positions from the left plus 6 from the right.

Return ONLY the revised markdown string as a JSON string value (a JSON object {"stage_ridge": "..."}), no commentary.
```

### [6] SYSTEM-USER prompt · 2026-12-23 02:58:09 UTC

````
TASK: build a Jupyter notebook `code_demo.ipynb` in this workspace (cwd):
/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_MKGQb1BjF9-W
Then test-run it and report. Do NOT write README.md, anything in .aii/, or the .terminal_claude_agent_struct_out.json. Do not create any venv inside the workspace.

SOURCE SCRIPT (read-only): /work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_1/gen_art/gen_art_experiment_1/method.py . Copy its function bodies VERBATIM (read the file; do not retype from memory, keep all original comments). The workspace already contains mini_demo_data.json (100 word examples in data["datasets"][0]["examples"], each with keys input, output, metadata_band, metadata_rank, metadata_split as strings; and data["tokenizer_corpus"]["lines"], 2000 text lines). Do not modify mini_demo_data.json.

ALLOWED CHANGES ONLY (anything else must be verbatim):
 (a) WS = Path.cwd() instead of Path(__file__).resolve().parent.
 (b) Replace load_or_build_types and make_split with: build `words` from data["datasets"][0]["examples"] as dicts {"word", "count"(int), "rank"(int), "band", "split"(=metadata_split)}, then sort by rank. Keep the original tr/te assertion and the summary logic if you like, but the split labels come from the data.
 (c) Replace the load_dataset / raw_train writing step: write "".join of data["tokenizer_corpus"]["lines"] (adding "\n" where missing) to scr/"wikitext103_raw_train.txt"; no load_dataset, no datasets import anywhere.
 (d) Remove argparse, the --smoke/main() wrapper and the __main__ block; the statements of main() become top-level cell statements in the order shown below. Remove the `if args.smoke` branches (use res=WS/"results", scr=WS/"scratch", out_dir=res).
 (e) Non-tunable module constants (SEED, MIN_COUNT, BAND_CUT, KN_D, SENS_D? no: see config, KN_ORDER, SYMS, N_CHARS, NB, N_BOOT default, PRIMARY_MARGIN, WORD_RE, SP_MARK, GROUPS, GROUP_LABEL, CONTRASTS, MODELS, TOK_LINE_TOKENS) go in the CONFIG cell after the tunables.
 (f) Imports: keep the original ones except argparse; add `import http.client`, `import urllib.request`, and the figure_style block (verbatim from below) at the end of the imports cell.
 (g) Replace `args.n_boot`/`args.skip_sensitivity` with N_BOOT and a SKIP_SENSITIVITY = False config constant.

CELL ORDER (markdown cells use the exact text given in the MARKDOWN section; code cells as described). Use nbformat (create cells with nbformat.v4; kernel python3; nbformat_minor 5).
 1. md title
 2. md install
 3. code INSTALL: 
    import subprocess, sys
    def _pip(*a): subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-q', *a])
    _pip('loguru==0.8.0', 'sentencepiece==0.2.3')
    if 'google.colab' not in sys.modules:
        _pip('numpy==2.0.2', 'pandas==2.2.2', 'scikit-learn==1.6.1', 'scipy==1.16.3', 'matplotlib==3.10.0')
    (If loguru==0.8.0 or sentencepiece==0.2.3 does not resolve in the test venv, change to the nearest available version and report it.)
 4. md setup_imports
 5. code IMPORTS: `from __future__ import annotations` first, then `import gc, http.client, json, math, re, sys, time, urllib.request`, `from collections import Counter`, `from pathlib import Path`, `import numpy as np`, `from loguru import logger`, `from scipy.stats import rankdata`, `from sklearn.linear_model import RidgeCV`, then the figure_style block below verbatim.
 6. md data
 7. code LOADER: the data-loading pattern below verbatim.
 8. code: `data = load_data()`
 9. md config
10. code CONFIG (tunables first, with comments; then fixed constants). Minimal start values:
    VOCABS = (500,)              # full study: (8000, 16000)
    TOK_CORPUS_BYTES = 100_000   # full study: 50 MB; demo corpus is ~0.6 MB
    N_BOOT = 10                  # full study: 2000
    SKIP_SENSITIVITY = False
    RAND_SEEDS = (0, 1, 2, 3, 4)
    SENS_D = (0.5, 0.9)
    then: SEED=0, MIN_COUNT=3, BAND_CUT=1000, TOK_CORPUS_BYTES_SMOKE not needed, TOK_LINE_TOKENS=200, KN_D=0.75, KN_ORDER=5, SYMS="abcdefghijklmnopqrstuvwxyz>", N_CHARS=len(SYMS), NB=21, PRIMARY_MARGIN=0.02, WORD_RE, SP_MARK, GROUPS, GROUP_LABEL, CONTRASTS, MODELS=("bpe","unigram") (all verbatim from method.py).
11. md stage_words ; code: WS/res/scr setup, words from data (chars (b)), sorted by rank, test_words, n_train logging.
12. md stage_corpus ; code: the raw_train writing (c), the removed_sets/corpora loop from main() verbatim (uses build_tok_corpus and check_no_test_type; keep stats caching but see RUN HYGIENE), define functions build_tok_corpus and check_no_test_type here (verbatim).
13. md stage_tokenizers ; code: define train_tokenizers, segment_word, tag_for_split, segment_all (verbatim); then `tok_info = train_tokenizers(corpora, scr, vocabs)`, `seg = segment_all(scr, res, words, vocabs)`, and the tok_stats loop from main() (verbatim; vocabs = VOCABS).
14. md stage_random ; code: define random_bounds (verbatim).
15. md stage_char ; code: define CharKN, char_unit_checks, char_feature (verbatim), then `items_train = ...`, `char_checks = char_unit_checks(items_train, KN_D)`, `lens`, `y_all`, `char_all = char_feature(words, KN_D)`, `base = {"lens": lens}` (verbatim from main()).
16. md stage_ridge ; code: define bound_matrix, standardise, fit_predict (verbatim).
17. md stage_eval ; code: define rho_rows, group_matrix, bootstrap, ci_and_frac, evaluate_size (verbatim, but evaluate_size uses N_BOOT via the argument passed in); then the loop `all_results = {}; for V in vocabs: ...` verbatim, with `n_boot = N_BOOT`.
18. md stage_decision ; code: sanity dict, sensitivity loop (use SKIP_SENSITIVITY instead of args.skip_sensitivity; SENS_D), per_size, verdict, decision_line, out dict, then `write_example_outputs` (verbatim, out_dir=res) and the write of method_out.json into res (verbatim). Keep the `for v in all_results.values()` cleanup. Do NOT keep the leftover reference to `_P_all` after write_example_outputs unless the original does.
19. md results ; code VISUALIZATION (new, not in original): print a table for each vocab: for conditions C0,C1,C2,C3,C4,C5,C5B,N0: rho_bandB, its ci95 from rho_bandB_boot; and the primary contrast C2-C1 band B observed + ci95; and sanity dict; then a matplotlib bar chart of rho_bandB for C0,C1,C2,C3,C4 per vocab with error bars from rho_bandB_boot ci95, using COLOURS: C0 "baseline", C1 "other_1", C2 "method", C3 "other_2", C4 "other_3"; no other styling (figure style already set). plt.show().
20. md interpret — DO NOT write this cell now; leave it out, I will add it later.

FIGURE_STYLE block (verbatim, at end of imports cell):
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

LOADER block (verbatim):
```
GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/main/round-1/experiment-1/demo/mini_demo_data.json"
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

MARKDOWN cells (use verbatim; the heading text is part of each string):
- title: "# BPE vs unigram tokenizers and word-frequency prediction\n\nThis notebook runs a small demo of the experiment \"BPE and unigram predict word frequency alike.\" It asks whether choosing BPE or unigram (SentencePiece) tokenization changes how well word-piece boundaries predict English word frequency, beyond a character 5-gram Kneser-Ney baseline. The data are WikiText-103 word types filtered to lowercase alphabetic runs appearing at least three times. Ridge regression predicts each word's log count from character-level and tokenizer-derived features, and Spearman correlation on held-out rare words is the metric. The demo uses 100 curated word types, a 2,000-line tokenizer corpus, vocabulary size 500 and 10 bootstrap resamples, so it finishes in about 10 minutes on Colab CPU. These small numbers confirm that the pipeline runs end to end but are a smoke test, not the study's findings."
- install: "## Install dependencies\n\nColab already ships numpy, scipy, scikit-learn, matplotlib and pandas. The install cell pins those versions for local use and installs loguru and sentencepiece everywhere."
- setup_imports: "## Imports and plot style\n\nAll figures share a single Matplotlib style set here so that font sizes, line widths and colours stay consistent across plots."
- data: "## Load the demo data\n\nThe cell fetches the curated 100-word demo dataset from a GitHub URL and falls back to a local copy in `mini_demo_data.json` if the download fails."
- config: "## Configuration\n\nThis cell holds every tunable value in one place. Each parameter starts at the minimum needed to produce output, and the full-study value appears in a comment beside it."
- stage_words: "## Word types and rank-band split\n\nThe demo data already carries the band and split labels assigned during the full run (common band A for ranks 1 to 1,000, rare band B for the rest, each split in half at random with seed 0). The cell reads those labels instead of recomputing them."
- stage_corpus: "## Tokenizer corpus without test words\n\nEvery whitespace token in the training lines that contains a TEST word is removed before tokenizer training. This step ensures that no test word is seen by either tokenizer during learning."
- stage_tokenizers: "## BPE and unigram tokenizers\n\nSentencePiece trains one BPE model and one unigram model on the filtered corpus. Each word in the dataset is then segmented by the tokenizer that never saw that word's own occurrences, following a cross-fitting protocol."
- stage_random: "## Random boundary controls\n\nFor each tokenizer, a matched random-cut control places the same number of boundaries at uniformly random positions inside the word. Five random seeds are averaged to reduce noise, giving a baseline that shares the tokenizer's granularity but none of its learned structure."
- stage_char: "## Character 5-gram Kneser-Ney feature\n\nA modified Kneser-Ney model over character 5-grams scores each word by its log-probability per letter. Train words are scored out of fold so the feature is never fit on the same words it predicts."
- stage_ridge: "## Boundary features and ridge regression\n\nRidgeCV predicts log word count from the character 5-gram score, word length, number of tokenizer pieces and binary piece-boundary indicators at 15 positions from the left and 6 from the right. The penalty is chosen by 5-fold cross-validation (cv=5 over 13 alphas from 1e-3 to 1e3) inside the training set."
- stage_eval: "## Spearman evaluation and paired bootstrap\n\nSpearman rank correlation between predicted and observed log counts is computed on held-out rare-band (B) test words. A paired band-stratified bootstrap resamples both common and rare test words together, producing 95% confidence intervals for each model and for model-pair differences."
- stage_decision: "## Decision rule and sensitivity check\n\nThe pre-registered rule confirms a unigram advantage only if the unigram-minus-BPE rare-word Spearman gain reaches at least +0.02 with the 95% interval above zero at both vocabulary sizes and with the same sign. The sensitivity check varies the Kneser-Ney discount to verify that the conclusion does not depend on a single discount setting."
- results: "## Results\n\nThe table and plot below are drawn from the values this demo run computed."

RUN HYGIENE: before each test run, delete the workspace folders `results`, `scratch` and `logs` by name (rm -rf results scratch logs) so no stale caches are reused. Do not use wildcard deletes.

TEST (run exactly this, from the workspace cwd):
```
rm -rf results scratch logs
UV_VENV_CLEAR=1 UV_CACHE_DIR=/work/work/run_zN-FaQtCzg-4/.shared_cache/uv uv venv -q --seed --python 3.12 /work/work/run_zN-FaQtCzg-4/.shared_cache/nb_test_envs/art_MKGQb1BjF9-W-5a98895a6f6c
UV_CACHE_DIR=/work/work/run_zN-FaQtCzg-4/.shared_cache/uv uv pip install -q --python /work/work/run_zN-FaQtCzg-4/.shared_cache/nb_test_envs/art_MKGQb1BjF9-W-5a98895a6f6c/bin/python jupyter ipykernel
/work/work/run_zN-FaQtCzg-4/.shared_cache/nb_test_envs/art_MKGQb1BjF9-W-5a98895a6f6c/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 code_demo.ipynb --output code_demo.ipynb
```
Run the test with the Bash tool with timeout 900000 (foreground). If a cell fails, fix the notebook (edit the code cell with a minimal change), rebuild or re-edit, and re-run the whole test (rm -rf results scratch logs first). Do not change the methodology. Allowed fallback if the sanity check raises RuntimeError from char_unit_checks ("char KN sanity failed") because the 50-word demo model is too small: keep the check but change its raise into logger.error, and say so in the report.

REPORT BACK (compact, under 25 lines): (1) final status PASS/FAIL; (2) every deviation from the brief you made and why; (3) total runtime of the nbconvert test; (4) the printed results table from the last successful run (copy it); (5) the sanity dict; (6) any warnings about loguru/sentencepiece versions. After the successful test, delete the workspace folders results, scratch, logs (rm -rf by name) so only code_demo.ipynb and mini_demo_data.json remain, and keep the executed code_demo.ipynb (with outputs).
````

### [7] SYSTEM-USER prompt · 2026-12-23 03:26:51 UTC

```
Write two pieces of reader-facing text for a demo notebook and its repository. Return ONLY a JSON object with keys "interpret" and "readme" (both markdown strings). No commentary.

Facts (use exactly these numbers; do not invent others):
Artifact: "BPE and unigram predict word frequency alike". Question: does choosing BPE or unigram (SentencePiece) tokenizers change how well word-piece boundaries predict English word frequency beyond a character 5-gram Kneser-Ney baseline? Full study: 218,770 WikiText-103 raw word types (lowercase [a-z]+ runs, count >= 3), rank bands A (ranks 1-1000) and B (rest), random half TRAIN/TEST per band (seed 0). Full run: rare-word (band B) Spearman for boundary-free letter model 0.308, BPE 0.333 (8k) and 0.333 (16k), unigram 0.320 (8k) and 0.323 (16k); unigram-minus-BPE 8k -0.0130 (95% interval -0.0158 to -0.0104), 16k -0.0105 (-0.0132 to -0.0076). Pre-registered rule: confirmed only if the unigram-minus-BPE gain is at least +0.02 with interval above zero at both sizes; decision NULL. BPE slightly ahead of unigram at both sizes; effects about 0.01 in rank correlation; random cuts matched to a tokenizer sat slightly below its real boundaries, so boundaries carry a small signal beyond piece count.

Demo run in THIS notebook (smoke scale, NOT comparable to the full run): 100 curated word types (25 per band x split), tokenizer corpus 2,000 WikiText-103 raw training lines (about 0.6 MB, not 50 MB), vocabulary sizes 8000 and 16000 (as in the full study), 2000 bootstrap resamples (as in the full study). Demo outputs (rho on 25 band-B test words; 95% intervals are very wide at this n): C0 0.114; BPE C1 0.027 (8k) and 0.034 (16k); unigram C2 0.046 (both sizes); random matched to unigram C3 0.047; random matched to BPE C4 0.022 (8k) and -0.069 (16k); length + tokens-per-word C5 0.164; C5B 0.217. Primary contrast unigram-minus-BPE on band B: +0.0185 at 8k (interval -0.464 to +0.471), +0.0120 at 16k (interval -0.465 to +0.450). The pre-registered rule is NOT met at either size. Sanity check on band A: C0 rho 0.247 (positive). The char-model unit check logs ERROR "char KN sanity failed" because 50 training words are too few; the full study raised the same kind of failure on its own check. The notebook logs it instead of stopping.
Deviations from the full study in the notebook: 100-word demo subset; 2,000-line corpus instead of 50 MB; WikiText counting and the split are read from the demo file instead of rebuilt from the full dataset; the char-model sanity error is logged rather than raised; argparse/CLI removed.

"interpret": a closing markdown cell, heading "## What the results show". 4 to 7 sentences. State plainly: this demo run only proves the pipeline runs end to end; its intervals cover zero by a wide margin; it does not test the hypothesis; the full-study result (null, BPE slightly ahead, opposite sign to the hypothesis) comes from the full run and is reproduced by the full-scale run only with the full corpus. Say what to look at in the printed table.

"readme": a repository README.md, starting with a level-1 title "BPE vs unigram tokenizers and word-frequency prediction (demo)". Sections: "## What this is" (2-3 sentences); "## Files" (one line per file: code_demo.ipynb = executed demo notebook with outputs; mini_demo_data.json = curated demo data, 100 word types + 2,000 corpus lines, about 0.6 MB, also loaded from the GitHub URL in the notebook when available); "## How to run" (open code_demo.ipynb in Jupyter or Colab and run all cells; about 1 minute on CPU; needs only the notebook and mini_demo_data.json in the same folder or the GitHub URL); "## Full-study settings" (list the config cell values for the full study: VOCABS (8000, 16000), TOK_CORPUS_BYTES 50 MB, N_BOOT 2000; the demo uses the same vocabularies and bootstrap but a 0.6 MB corpus and 100 words); "## Restoring removed files" (write exactly: "Nothing was deleted from this folder; no restore is needed."). Keep it under 60 lines.
```

### [8] SYSTEM-USER prompt · 2026-12-23 03:28:00 UTC

```
Revise a markdown title cell. Old text:
"# BPE vs unigram tokenizers and word-frequency prediction\n\nThis notebook runs a small demo of the experiment \"BPE and unigram predict word frequency alike.\" It asks whether choosing BPE or unigram (SentencePiece) tokenization changes how well word-piece boundaries predict English word frequency, beyond a character 5-gram Kneser-Ney baseline. The data are WikiText-103 word types filtered to lowercase alphabetic runs appearing at least three times. Ridge regression predicts each word's log count from character-level and tokenizer-derived features, and Spearman correlation on held-out rare words is the metric. The demo uses 100 curated word types, a 2,000-line tokenizer corpus, vocabulary size 500 and 10 bootstrap resamples, so it finishes in about 10 minutes on Colab CPU. These small numbers confirm that the pipeline runs end to end but are a smoke test, not the study's findings."

Change ONLY these facts: the vocabulary sizes are 8,000 and 16,000 (as in the full study); the bootstrap uses 2,000 resamples (as in the full study); the notebook finishes in under one minute on Colab CPU. The corpus is still 2,000 lines of about 0.6 MB (not 50 MB), and the word count is still 100. The sentence "These small numbers confirm..." must become: the demo uses the full study's vocabularies and bootstrap count on a smaller corpus and 100 words, so it confirms that the pipeline runs end to end but its numbers are not the study's findings. Keep everything else identical.

Return ONLY a JSON object {"title": "<revised markdown string>"}, no commentary.
```
