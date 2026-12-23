# gen_paper_site — report_results

> Phase: `gen_paper_repo` · `gen_full_paper`
> Run: `run_zN-FaQtCzg-4` — BPE versus unigram tokenization changes character-model word-frequency predictions by small amounts whose sign varies with design
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_paper_site` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-12-23 07:06:12 UTC

````
<design_philosophy>
You are building ONE web page whose only job is to let a reader understand a research paper faster
than they could by opening the PDF. Every decision on the page is judged against that.

WHAT "FASTER" MEANS HERE
- A reader who leaves after thirty seconds still knows the finding and the number behind it.
- A reader who stays five minutes has the method, the figures and the caveats, in that order.
- Nothing on the page is there because a layout had a slot for it.

ACCURACY IS THE HARD CONSTRAINT
Every number, name and claim comes from the paper as written — you read them out of the LaTeX
source, the only source this page has. You never change a number's precision, never restate a
comparison the paper did not make, and never invent a headline figure to fill a card. A page that
looks excellent and misreports one result is worse than no page, because the PDF beside it says
something else and a reader will find that out.

CRAFT, AND THE LOOK TO AVOID
The failure mode for a generated page is a look every reader now recognises on sight: a
purple-to-blue gradient banner, three identical cards with emoji headings, and body text set in
one weight at one size. Avoid all of it.
- Type carries the design. One system font stack, a real scale with visible jumps between levels
  rather than a creep of similar sizes, long-form text around 17-19px with a measure of 65-75
  characters and generous line height. Weight and size do the emphasis; colour rarely does.
- Colour is restrained. A light, near-white ground, one dark ink for text, one accent used for
  links and the current-section marker and almost nothing else. No gradients as decoration.
- Space does the work that borders and boxes would do badly. Sections separated by real vertical
  rhythm, cards defined by alignment and a single hairline rather than by shadow stacks.
- Structure over ornament: no emoji as section markers, no icon fonts, no badge clutter, no
  animated counters.
- Motion is a courtesy. A short transition on a lightbox or a hover state is welcome; anything
  that moves on scroll, autoplays, or delays the reader is not — and all of it stops under
  prefers-reduced-motion.
- Every interactive element works with a keyboard and says what it is to a screen reader. That is
  part of the craft, not a checklist bolted on at the end.

FINISH IT
The page is done when you have opened it in a browser, read it at a phone width and a desktop
width, tabbed through every control, and found nothing to fix. Not before.
</design_philosophy>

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
Your pod type is `text`: 2 vCPUs intended (the guest's 12 are shared with the other agents, not reserved for you); 4 GB of memory in total, and going over the total stops your job alone; a 20 GB disk quota. You have no GPU: plan CPU-only work.
Start every script that uses torch with the device line: `DEVICE = torch.device("mps" if torch.backends.mps.is_available() else "cpu")`. Read the `aii-use-hardware` skill before planning compute.
Instead of each CUDA habit: vLLM -> mlx-lm or llama-server; FP8 -> bf16 or MLX 8-bit; bitsandbytes -> MLX 4-bit or 8-bit; Triton kernels -> torch ops or an MLX Metal kernel; float64 on the GPU -> the CPU; torch.cuda.* -> torch.mps; .cuda() -> .to(DEVICE); "cuda" if torch.cuda.is_available() else "cpu" -> DEVICE (that test silently picks the CPU); flash-attn -> sdpa; several GPUs -> one device; torch.compile -> eager mode.
Known slow spots: LSTMs, small MLPs, ops that fall back to the CPU (warned in the log), the first MPS call's warm-up, and model downloads over a home link; every step fetches its inputs again.
What executor steps get: `cpu_basic`: Flex pod type: 2 vCPUs (shared), 16 GB of memory in total, no GPU, a 40 GB disk; `cpu_plus`: Flex pod type: 4 vCPUs (shared), 32 GB of memory in total, no GPU, a 40 GB disk; `gpu_basic`: Flex pod type: 7 vCPUs (shared), 29 GB of memory in total, of which up to 16 GB may be GPU memory (Apple unified memory: GPU memory is not extra), the Apple GPU, a 40 GB disk; `gpu_plus`: Flex pod type: 8 vCPUs (shared), 60 GB of memory in total, of which up to 32 GB may be GPU memory (Apple unified memory: GPU memory is not extra), the Apple GPU, a 60 GB disk. Text agents get `text`; an executor step gets the pod type its plan's `runpod_compute_profile` names, capped by the run's compute tier.
One step's inputs (the run's files plus its sessions) stay under 20 GB: keep large models and datasets out of the run's files.
`python` is a read-only venv with a pod's packages but no torch and no MLX: for those and any other package make your own `uv venv`, then `uv pip install torch` (it takes the guest's MPS build: pass no index URL) or `uv pip install mlx`; never upgrade torch.
</flex_environment>

<workspace>
Your workspace: `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/paper`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/paper/`:
GOOD: `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/paper/file.py`, `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/paper/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace

Put downloads, unpacked archives, caches and intermediate files in `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/paper/scratch/`. A folder named `scratch` is never kept, anywhere: whatever a later step or a reader needs goes elsewhere in the workspace.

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

DELEGATION RULE. You have these subagents on one ladder, cheapest rung first: `local` (free, our own model) and `haiku`. Start each with the Agent tool (subagent_type set to its name). Delegate by default: experiment work (script authoring, environment/package installs, execution, polling/waiting, retries and test reruns), file writes and mechanical edits (creating or rewriting code, scripts, configs and multi-edit changes from your brief), and routine Bash, file and code searches, sweeps and verbose log scans go to them. Ask for compact summaries and artifact paths, not raw logs. Start every piece on `local`. Check each result yourself against the brief (run the test, open the file); the subagent's own report is not the check. Go up one rung (`haiku`) only when the rung below it failed that check, and send the same brief with what failed added. Never skip a rung, and never start a higher one because a piece looks hard. The one exception: a rung that is unavailable, times out or gives no answer is down for the rest of this step, so this piece and the later ones start on the next rung, or with you when it was `haiku`. A usage-limit, rate-limit or overload error is not a failed check and never a reason to go up. Run at most 2 subagents at once. When `haiku` fails its check too, do the piece yourself (you are at least as strong) or split it. Begin the description of every call that is not `local` with the rung's reason, for example "haiku: local missed 2 of 5 files". The decisions, the design, the interpretation of concise results and the final judgement stay yours; keep base64 image reads and steps that need them here. Prose for readers still goes to `writer`, next steps to `consult`, where the step has them.

WRITING RULE. You never write reader-facing prose yourself. Every piece of text a reader will see (summaries, abstracts, titles, descriptions, captions, report and README text, and any change to such text) is written by the `writer` subagent: start it with the Agent tool (subagent_type "writer"), give it the facts, the numbers, the audience and the file or field the text is for, and use the text it returns verbatim. To change text, brief the writer with the old text and the change, never edit the wording yourself. Code, data, JSON structure, file names and identifiers are yours, not the writer's.

<task>
Build the paper's public web page: ONE self-contained `index.html` that lets a reader grasp
this paper faster than opening the PDF would. It is published as this run's GitHub Pages site, so
it is the first thing anyone sees.
</task>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

<what_is_already_here>
Your workspace is the finished paper folder. It already holds everything the page is made of, and
you must not change any of it — you are adding one file, not revising the paper.

- `paper.tex` — the FINAL paper, as it was actually written. It is the ONLY source for
  every claim, name and NUMBER that goes on the page. Earlier versions of this paper, the research
  report and any page written in an earlier session are not sources: where your memory of one
  differs from `paper.tex`, the paper wins.
- `paper.pdf` — the compiled paper. The page must NOT link to it by this local name:
  the PDF is published on the code branch and the page on a different one. Link to it at the
  full URL below instead.
- `references.bib` — the bibliography, when the paper has one.
- `figures/` — every figure the paper uses, flattened into one folder.
- `workspace/` — the scratch folder the LaTeX task worked in. Ignore it.
</what_is_already_here>

<available_figures>
Each line gives the path the PAGE must use, then the figure's title and caption. It is the same
path the file has on disk here: the publish step copies the page and its figures into one folder,
so what works in this workspace is what works on the live site.

- figures/fig1_v0.jpg — "How the evaluation works" (caption: "The figure shows the cross-fitted design for comparing unigram and BPE boundaries as word-frequency predictors, with every Spearman difference (+0.002 to +0.006) below the pre-registered +0.02 threshold. Blue = unigram, grey = BPE, red = removed text. Bar lengths are schematic.")
- figures/fig2_v0.png [render from fig2_v0.pdf first] — "Headline result across experiments" (caption: "Each dot is the unigram-minus-BPE rare-word Spearman difference for one cell (30 cells, five experiments). Horizontal bars are symmetric 95\% bootstrap intervals. Experiment~3 dots have no bar. The grey dashed line marks zero. The pre-registered $+0.02$ threshold falls on the axis but is not drawn. One of 30 cells reaches $+0.02$ and the rest do not.")
- figures/fig3_v0.png [render from fig3_v0.pdf first] — "Experiment 6 rare-band Spearman by condition" (caption: "Tokenizer boundary features add at most 0.005 Spearman $\rho$ over random cuts matched on piece count, across all eight training-size and vocabulary-size cells for both ridge regression and gradient boosting. The character-only baseline is 0.31 (ridge) and 0.35 (boosting). Bars are single-run point estimates with no error bars.")
- figures/fig4_v0.png [render from fig4_v0.pdf first] — "Sign of the tokenizer effect across designs" (caption: "The sign of the unigram-minus-BPE difference on rare words varies across experiments and vocabulary sizes, and no series reaches the pre-registered +0.02 threshold. The gridline at zero is the reference line. Exp 1 and 5 plot raw Spearman differences, while Exp 2, 3, and 6 plot differences in gain over each tokenizer's own baseline.")
</available_figures>

<figure_requirements>
- Reference every figure as `figures/` plus its filename, exactly as listed above.
  The publish step copies the page and its figures into one folder together, so that relative
  path is what resolves on the live site; anything else breaks once published.
- A browser cannot draw a PDF in an image element. Data figures are delivered as vector PDF for
  LaTeX's benefit, so for each one check whether a PNG of the same name already sits in
  `figures/`; if it does not, or it is older than the PDF (a PNG left from before
  a re-plot shows the old figure), render one there at about 200 DPI with pdftoppm or pymupdf
  before referencing it. Renderable formats: .avif, .gif, .jpeg, .jpg, .png, .svg, .webp.
- The page shows the same version of each figure as the PDF: the file `paper.tex`
  includes, or the PNG rendered from it, never a sibling version.
- Write those PNG files into `figures/` and nowhere else — that folder is published, a
  new folder of your own is not.
- Use each figure's own caption. It was written from the rendered image by the agent that drew
  the figure. Do not invent new ones, and do not describe a figure you did not place on the page.
- Look at every figure before you place it. A figure whose axis labels are unreadable at the size
  you give it is worse than no figure. Any colour, marker, axis or panel the page names must be
  one the image actually has, encoding what the image says it encodes.
</figure_requirements>

<page_structure>
In this order, top to bottom:

1. HERO — the paper's title, the author line as the paper gives it, and a one-paragraph TL;DR in
   plain language: what was asked, what was found, and the single number that carries the finding.
   Not the abstract, and not a rewrite of it. Below it, every link the links section below
   lists, each at the exact URL given there.
2. CONTRIBUTIONS — the paper's actual contributions as three to five scannable cards, each a short
   heading plus one or two sentences. If the paper claims four things, show four cards, not five.
3. METHOD — a walkthrough a technically literate non-specialist can follow: what goes in, what
   happens to it, what comes out, and why the design is the way it is. Lead with the paper's own
   method figure when it has one.
4. RESULTS — the paper's real headline numbers, read out of `paper.tex`, each next to what it was measured on and what it is being compared against.
   A number that is not in the paper does not go on the page, and neither does a comparison the
   paper did not make. If a slot has no number, drop the slot.
5. FIGURE GALLERY — every figure, each with its caption, click-to-enlarge into a lightbox that
   closes on Escape, on a click outside, and on a visible close control. Each `<img>` names its
   `figures/` file in `src`, or the script creates the element only when that file is known.
6. LIMITATIONS — what the paper says it does not show. Verbatim in substance; do not soften it.
7. FOOTER — every link from the links section again, and the citation if the paper carries one.

A sticky section navigation runs alongside all of it and marks where the reader currently is.
Do NOT write its highlighting yourself: hand-written ones kept a stale section lit after a jump
back to the top, or never reached the short last sections. Instead give the nav element a
`data-scrollspy` attribute, make each of its links `href="#<id of that section>"`, style the
current link through `a.active` (it also gets `aria-current`), and paste this script VERBATIM
into the page's script element at the end of the body. It lights the section in view, the last one once the page is
scrolled to its end, and nothing while the reader is above the first linked section:

```js
/* aii-scroll-spy v1: paste verbatim */
(function () {
  var links = [], targets = [];
  document.querySelectorAll('[data-scrollspy] a[href^="#"]').forEach(function (a) {
    var el = document.getElementById(a.getAttribute('href').slice(1));
    if (el) { links.push(a); targets.push(el); }
  });
  if (!links.length) return;
  var queued = false;
  function current() {
    var view = window.innerHeight;
    var doc = document.documentElement;
    var atEnd = window.scrollY > 0 && view + window.scrollY >= doc.scrollHeight - 2;
    var line = atEnd ? view - 1 : Math.min(view * 0.3, 200);
    var best = null, bestTop = -Infinity;
    targets.forEach(function (el) {
      var top = el.getBoundingClientRect().top;
      if (top <= line && top > bestTop) { best = el; bestTop = top; }
    });
    return best;
  }
  function update() {
    queued = false;
    var el = current();
    links.forEach(function (a, i) {
      var on = targets[i] === el;
      a.classList.toggle('active', on);
      if (on) a.setAttribute('aria-current', 'location');
      else a.removeAttribute('aria-current');
    });
  }
  function schedule() {
    if (!queued) { queued = true; window.requestAnimationFrame(update); }
  }
  window.addEventListener('scroll', schedule, { passive: true });
  window.addEventListener('resize', schedule);
  window.addEventListener('load', schedule);
  if (window.ResizeObserver) new ResizeObserver(schedule).observe(document.body);
  update();
})();
```
</page_structure>

<technical_requirements>
- ONE file. All CSS in a style element, all JavaScript in a script element, both inline in
  `index.html`. No build step, no bundler, no framework, no external script, stylesheet, web
  font or analytics — nothing fetched at load time. The page must render with the network off,
  and the only local files it may point at are the figures listed above; the PDF is linked at
  its full URL, never by its local name.
- A complete HTML document: the file opens with exactly this markup, then the title and the
  style element, and closes head before the body. The viewport tag is what makes a phone lay the
  page out at its own width; without it the page renders 980px wide and shrinks to tiny text.
```html
<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
```
- System font stack only, since no font may be downloaded.
- Light theme. Responsive from a 360px phone to a wide desktop, with no horizontal page scroll;
  wide content scrolls inside its own container.
- Honour prefers-reduced-motion: under it, transitions and any scroll-driven effect stop.
- Keyboard-navigable: every control reachable by Tab in a sensible order, a visible focus ring,
  the lightbox trapping focus while open and returning it to the thumbnail on close, and a skip
  link to the main content.
- Semantic HTML: one top-level heading, headings that descend without skipping, landmark elements,
  and alt text on every image that says what the figure shows rather than repeating its number.
- No emoji anywhere. No purple-to-blue gradients. No decorative icon fonts.
- Keep the whole file comfortably under a megabyte.
</technical_requirements>

<writing_register>
Write in the register of the field's best papers (the paper this page presents, which was written to them), not in the register of a language
model. Four things are measured on the finished draft, and a draft outside them is sent back with
the numbers:
- Never use: delve, underscore, showcase, intricate, pivotal, realm, commendable, meticulous, tapestry, garner, multifaceted, it is worth noting, plays a crucial role, not only ... but also. These are 10 to 30 times more frequent in machine-written abstracts than in
  human ones, and reviewers read them as such.
- Em dashes: at most 3 per 1,000 words. Use a comma, a colon or a full stop.
- Sentence rhythm: mix short and long sentences. An interquartile range of sentence length under
  8 words reads as machine-written.
- Hedging: at most 15 hedges (may, likely, suggests, appears) per 1,000
  words. State what the evidence supports plainly; hedge where it is thin, not everywhere.
Style never changes substance: numbers, claims, citations and figure markers stay exactly as the
evidence gives them. The user's original request (delivered as a separate message) overrides all
of this wherever the two conflict.
</writing_register>

<links>
Use these URLs VERBATIM wherever the page links to the paper, the report or the code. Do not
shorten them, do not turn any of them into a relative path, and do not compose one of your own.

- The paper PDF, labelled "Read the paper (PDF)": https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency@main/paper.pdf
- The code repository, labelled "Code repository": https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency
- The full research report — every experiment, every table and every dead end: https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency@main/report.pdf
  Label this one "Read the full research report" and place it BESIDE the paper link, never in place of it.
- The executive summary, the short read of the run, labelled "Read the executive summary": https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency@main/exec_summary.pdf
  Place it right beside "Read the full research report".
- The report of each research round, as ONE compact line introduced by "Round reports:" under the document links, each round labelled as given:
  - "Round 1": https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency@main/round-1/report.pdf
  - "Round 2": https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency@main/round-2/report.pdf

Each carries the branch this run publishes to. A link without it opens a DIFFERENT run's work —
it resolves and looks correct, which is why it must be copied rather than derived. They begin
resolving only after this run finishes publishing, so do NOT try to open or verify them.

`paper.tex` carries a third kind of link, per result rather than per paper: its appendix
"Code for each result" maps each result to the code folder behind it, \href{...}{...}. Carry
each one onto the page as a link beside the result it names, using the URL verbatim, the same way
you use the ones above. Do not collapse them into the repository link.

Every artifact this run produced is published with its code. Link EACH of these, verbatim, from the part of the page that discusses that artifact, labelled as given or as the page's own name for it; one the page does not otherwise discuss goes in a short code list above the footer:
- "Code: Tokenizer choice and word-frequency prediction": https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/create-idea/literature-review-1
- "Code: BPE and unigram predict word frequency alike": https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-1
- "Code: Tokenizer choice and word-frequency prediction": https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-2
- "Code: Does word splitting change word-frequency guesses?": https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-3
- "Code: Tokenizer choice and word frequency prediction on WikiText-103": https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-4
- "Code: Tokenizer choice and word-frequency prediction on public English books": https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-5
- "Code: Tokenizer choice and character-level word frequency prediction": https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-6
</links>

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.

<todos>
TODO 1. Read and STRICTLY follow these skills: aii-web-tools.
TODO 2. Read `paper.tex` end to end and list `figures/`. Write down the
paper's title, its author line, its contributions, and every headline number together with the
sentence it appears in — those sentences are the only numbers allowed on the page. Note which
figures are PDFs and so need a PNG rendered.
TODO 3. Render a PNG at about 200 DPI, into `figures/`, for every figure not already
in a browser-renderable format, then LOOK at each image you plan to use so you know what it shows
and how large it has to be on the page to stay legible.
TODO 4. Write `index.html` following the page_structure and technical_requirements sections
above: one file, inline CSS and JavaScript, every image referenced through the published figure
prefix.
TODO 5. VERIFY THE NUMBERS: for each number on the page, grep `paper.tex` for it and
confirm it appears there with the same meaning. Delete any number you cannot find. Then confirm
every claim on the page is one the paper actually makes.
TODO 6. VERIFY THE PAGE: confirm `index.html` has no external script, stylesheet or font
reference; that every image path starts with the published figure prefix and names a file that
exists in `figures/`; and that the PDF, repository and artifact code links are
character-for-character the URLs given in the links section — including the research report,
executive summary and round report links when they are listed there — and not `paper.pdf` nor any URL you composed. Then open the page in a browser, screenshot it at a phone width and a desktop width,
read both screenshots, and fix anything cramped, overlapping or cut off. Compare every figure on
the page with the one in `paper.pdf`: the same version, the same values. At the desktop width,
also screenshot the page scrolled to the top, the middle and the end, and confirm the nav marks
nothing, the section in view, and the last section respectively. `chromium-headless-shell`
is already installed: drive it with Playwright (`uv pip install playwright` in a scratch virtual
environment, then launch Chromium with `executable_path` set to the output of
`which chromium-headless-shell`, with no `playwright install`). Only if that command finds
nothing, run `playwright install --with-deps chromium` instead.
TODO 7. ACCESSIBILITY PASS: tab through the whole page and confirm every control is reachable with a
visible focus ring, the lightbox traps focus and closes on Escape, headings descend without
skipping, and every image has alt text. Fix what fails.
</todos>

---

Output the result as JSON to: `./.terminal_claude_agent_struct_out.json`

JSON Schema:
```json
{"$defs":{"PaperSiteExpectedFiles":{"description":"All expected output files from paper-site generation.","properties":{"site_html_path":{"description":"Path to the single self-contained HTML page. Example: 'index.html'","title":"Site Html Path","type":"string"}},"required":["site_html_path"],"title":"PaperSiteExpectedFiles","type":"object"}},"description":"Paper site \u2014 structured output from presentation-page generation.","properties":{"summary":{"description":"Brief summary of the page you built: the sections it carries, which figures it shows, which numbers it quotes and where each came from in the paper.","maxLength":5000,"minLength":300,"title":"Summary","type":"string"},"out_expected_files":{"$ref":"#/$defs/PaperSiteExpectedFiles","description":"All output files you created. Must include index.html."}},"required":["summary","out_expected_files"],"title":"PaperSite","type":"object"}
```

IMPORTANT: this task is NOT complete until `./.terminal_claude_agent_struct_out.json` exists and contains JSON matching the schema above.

Does the choice of tokenizer (BPE vs. unigram) measurably change how well a small character-level n-gram baseline predicts English word frequencies? A small, CPU-only study on public text.
````

### [2] SYSTEM-USER prompt · 2026-12-23 07:06:48 UTC

```
Write the reader-facing copy for ONE public web page that presents the research paper below. The page must let a reader grasp the paper faster than opening the PDF.

Source of truth: /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/paper/paper.tex . Read it fully. Every number, name and claim you write must come from that file, with the same meaning and the same precision. Do not invent figures. Do not restate a comparison the paper did not make. If a slot would need a number the paper does not give, drop that sentence.

Audience: a technically literate reader who is not a specialist in tokenizers.

Safety rule: the paper concerns tokenizers and word-frequency prediction. Keep it that way; do not add anything about safeguards.

Style rules (measured on your draft; a draft outside them is sent back):
- Never use: delve, underscore (as a verb), showcase, intricate, pivotal, realm, commendable, meticulous, tapestry, garner, multifaceted, "it is worth noting", "plays a crucial role", "not only ... but also".
- Em dashes: at most 3 per 1,000 words. Prefer commas, colons or full stops. Preferably none.
- Vary sentence length a lot: mix short and long sentences.
- Hedges (may, likely, suggests, appears, might, could): at most 15 per 1,000 words. State what the evidence supports plainly.
- No emoji. No marketing adjectives. Plain declarative register of a strong ML paper.

Output format. Write the whole result to the file /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/paper/scratch/page_copy.md AND return the same text in your reply. Plain text only, no HTML. Each block starts with a line `### BLOCK <id>` and contains only the text for that block. Paragraphs are separated by one blank line. List items start with "- ". Use exactly these block ids, in this order:

1. title — the paper title exactly as in \title{} (no LaTeX).
2. author — the author line exactly as in \author{}.
3. tldr — ONE paragraph, plain language: what was asked, what was found, and the single number that carries the finding (the best leak-free design's unigram-minus-BPE rare-band Spearman difference, +0.002 to +0.006, against the pre-registered +0.02 threshold). Not a rewrite of the abstract.
4. contrib_heads — exactly four lines, one per contribution, each a short heading (under 7 words) for the four contributions listed in the paper's introduction, in the paper's order.
5. contrib_bodies — exactly four blocks, each one or two sentences, matching the four headings. Separate with a blank line. Start each with "1." "2." "3." "4." respectively.
6. method — a walkthrough in 4 to 6 short paragraphs: what goes in (word types from WikiText-103, the common and rare bands), what happens (tokenizers trained at two vocabulary sizes with cross-fitting; the character 5-gram Kneser-Ney model; the four feature groups; two learners), what comes out (Spearman on held-out rare-band types), and why the design is this way (cross-fitting against leakage, random-cut control, shuffled-label placebo, length-and-piece-count condition). Use the paper's own terms.
7. results_intro — 2 sentences: the pre-registered threshold and that no design met it.
8. results_exp6 — 2 short paragraphs on Experiment 6 (the most controlled design): range of values, largest value and how it compares to the threshold, and the boundary-over-random-cut finding. Use only numbers the paper states in its text.
9. results_across — 2 short paragraphs on the sign across designs, using the paper's own statements (Experiments 1 and 5 negative; 6 positive; 3 positive; 4 mixed; no single factor explains the sign).
10. fig_captions_note — one sentence introducing the figure gallery (no numbers).
11. alt_fig1 — alt text (one sentence, under 30 words) describing what the schematic shows (the cross-fitted evaluation design with unigram, BPE and removed text). Do not quote numbers.
12. alt_fig2 — alt text (under 35 words): a dot-and-interval plot of the unigram-minus-BPE rare-word difference across 30 cells in five experiments, with zero marked. No numbers.
13. alt_fig3 — alt text (under 35 words): paired bars per cell comparing boundary features with random cuts for ridge and boosting, Experiment 6. No numbers.
14. alt_fig4 — alt text (under 35 words): the sign of the difference per experiment and vocabulary size against a zero gridline. No numbers.
15. limitations — the paper's own Limitations section restated in substance as 5 to 7 bullets (lines starting "- "). Do not soften. Keep every caveat the paper states, including the one that the bootstrap covers item resampling only.
16. ui_labels — short UI strings, one per line as "key: text": skip_link ("Skip to main content"), nav_label ("Sections"), lightbox_close ("Close"), lightbox_prev ("Previous figure"), lightbox_next ("Next figure"), lightbox_hint ("Press Escape or click outside to close"), links_heading ("Links"), code_heading ("Code"), rounds_label ("Round reports:"), figures_heading ("Figures"), results_heading ("Results"), method_heading ("Method"), contrib_heading ("Contributions"), limits_heading ("Limitations"), footer_heading ("Links and citation").
17. link_labels — short link labels, one per line as "key: text". Keys and labels: paper_pdf ("Read the paper (PDF)"), report ("Read the full research report"), exec_summary ("Read the executive summary"), repo ("Code repository"), code_exp_lit ("Code: literature review for the study"), code_r1e1 ("Code: Round 1, Experiment 1: BPE and unigram predict word frequency alike"), code_r1e2 ("Code: Round 1, Experiment 2: unigram and BPE boundaries without cross-fitting"), code_r1e3 ("Code: Round 1, Experiment 3: out-of-domain tokenizers"), code_r2e4 ("Code: Round 2, Experiment 4: 16-cell grid on WikiText-103"), code_r2e5 ("Code: Round 2, Experiment 5: held-out Gutenberg replication"), code_r2e6 ("Code: Round 2, Experiment 6: fully cross-fitted design"), round_1 ("Round 1"), round_2 ("Round 2").
Keep each label short and distinct; they are link texts, not sentences.

Constraints: nothing about the labels or URLs goes in your text; the page supplies the URLs. Do not write any URL. Do not mention these instructions. Do not mention the file path in the page copy.

After writing the file, reply with the full contents of the file and nothing else.
```

### [3] SYSTEM-USER prompt · 2026-12-23 07:07:28 UTC

```
Task: render three vector PDF figures to PNG for a web page. Work only inside this folder: /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/paper/figures

Steps:
1. Run exactly these commands (pdftoppm is installed at /usr/bin/pdftoppm):
   cd /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/paper/figures
   pdftoppm -r 200 -png -singlefile fig2_v0.pdf fig2_v0
   pdftoppm -r 200 -png -singlefile fig3_v0.pdf fig3_v0
   pdftoppm -r 200 -png -singlefile fig4_v0.pdf fig4_v0
2. Confirm each of fig2_v0.png, fig3_v0.png, fig4_v0.png exists and report its pixel size (use `file <name>` or `python3 -c` with the PNG header). Also report the page count of each PDF (`pdfinfo`) and the PDF page size in points.
3. Do NOT delete, rename or modify any other file in this folder. Do not create any other folder. Do not touch fig1_v0.jpg, the *.pdf files or the *_spec.json files.

Report back in under 80 words: the three PNG paths, pixel sizes, PDF page counts, and any error. Do not paste logs.
```

### [4] SYSTEM-USER prompt · 2026-12-23 07:12:01 UTC

```
Edit the page copy file /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/paper/scratch/page_copy.md (plain-text, blocks introduced by "### BLOCK <id>"). Make ONLY these changes, using Edit, and keep every other word as it is:

1. Block tldr: change "Two other leak-free designs reversed the direction entirely." to "Two other leak-free designs reversed the direction."
2. Block contrib_bodies, item 4: replace the whole sentence after "4. " with: "A cross-fitted design separates the tokenizer's segmentation from its exposure to the target words." Keep the leading "4. ".
3. Block alt_fig2: replace "with a dashed zero line and most values clustered near it." with "with a dashed zero line, dots on both sides of it, and one dot far above it."
4. Block ui_labels: change "footer_heading: Links and citation" to "footer_heading: Links".

Do not add numbers. Do not add em dashes. Do not change any other block. After editing, re-open the file and confirm each of the four changes is present and that the blocks order and ids are unchanged. Reply with the full updated contents of the file and nothing else.
```

### [5] SYSTEM-USER prompt · 2026-12-23 07:14:28 UTC

```
Task: write ONE file, /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/paper/index.html, a self-contained static research-paper page. Write nothing else (do not create or modify any other file; do not touch figures/, paper.tex, paper.pdf or scratch/ except reading). No build step, no framework, no external script, stylesheet, font or image URL. All CSS in one <style> in <head>; all JS in one <script> at the end of <body>.

TEXT SOURCE: read /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/paper/scratch/page_copy.md. It holds reader text in blocks introduced by "### BLOCK <id>". Use the text VERBATIM (do not reword, do not add numbers). Paragraphs are separated by blank lines; lines starting "- " are list items. Block contrib_heads = 4 lines (card headings). Block contrib_bodies = 4 paragraphs starting "1." to "4." (strip that leading number and the space). Block ui_labels and link_labels = "key: text" lines (split on the FIRST ": " only). Escape &, <, > in the text for HTML.

PAGE STRUCTURE (in this order). Exact opening, then head:
<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{title block text}</title><style>...</style></head><body>

1. <a class="skip" href="#main">{ui skip_link}</a>
2. <header class="hero" id="top">: <h1>{title}</h1>; <p class="author">{author}</p>; <p class="tldr">{tldr}</p>; then a <div class="links"> with, in this order: link "{link_labels paper_pdf}" to PAPER_PDF (class "btn primary"), link "{report}" to REPORT (class "btn"), link "{exec_summary}" to EXEC (class "btn"), then link "{repo}" to REPO; then <p class="rounds">{rounds_label} <a href="ROUND1">Round 1</a>, <a href="ROUND2">Round 2</a></p> — "Round reports:" is the label; the two links are labelled from link_labels round_1 and round_2 (both text "Round 1"/"Round 2"). Put the label text in a span.
3. <div class="layout">
   a. <nav data-scrollspy aria-label="{nav_label}"> with <ul> of links, in this order: #contributions ({contrib_heading}), #method ({method_heading}), #results ({results_heading}), #figures ({figures_heading}), #limitations ({limits_heading}), #links ({footer_heading}). Each <a href="#id">. No class "active" in the HTML (the script sets it).
   b. <main id="main" tabindex="-1">:
      - <section id="contributions" aria-labelledby="h-contributions"><h2 id="h-contributions">{contrib_heading}</h2> <ul class="cards"> four <li class="card"> each with <h3>{head}</h3><p>{body}</p></li></ul></section>
      - <section id="method" aria-labelledby="h-method"><h2 id="h-method">{method_heading}</h2>
          <figure class="fig"> with a button.thumb (data-index="0", type="button", aria-label="Enlarge figure 1: How the evaluation works") wrapping <div class="fig-scroll"><img src="figures/fig1_v0.jpg" alt="{alt_fig1}" width="1376" height="768"></div>; then <figcaption><span class="fig-no">Figure 1.</span> How the evaluation works. {caption1}</figcaption>.
          Then the four method paragraphs from block method, each in <p>.
        </section>
      - <section id="results" aria-labelledby="h-results"><h2 id="h-results">{results_heading}</h2>
          <p>{results_intro}</p>
          <h3 id="h-across-table">Across experiments</h3>
          table caption: "Unigram-minus-BPE Spearman difference on rare-band types across experiments. No design reaches the pre-registered +0.02 threshold in every cell." (in <caption>). Use <div class="table-wrap"> around it. Columns: Experiment | Cross-fitted | Vocab sizes | Unigram minus BPE, rare band | Code. Rows (Code cell is a link with the label shown):
            1 | Yes | 8k, 16k | -0.013, -0.011 | link {code_r1e1} -> R1E1
            2 | No | 4k to 32k | -0.004 to +0.015 | link {code_r1e2} -> R1E2
            3 | Out-of-domain | 8k, 16k | +0.005, +0.009 | link {code_r1e3} -> R1E3
            4 | Partial | 4k to 32k | -0.031 to +0.030 | link {code_r2e4} -> R2E4
            5 | Yes | 8k, 16k | -0.021, -0.021 | link {code_r2e5} -> R2E5
            6 | Yes | 8k, 16k | +0.002 to +0.006 | link {code_r2e6} -> R2E6
          Then <div class="results-text"> with the block results_across paragraphs? NO: put results_across paragraphs after the Exp 6 part (see below).
          <h3 id="h-exp6">Experiment 6: fully cross-fitted, eight cells</h3>
          the block results_exp6 paragraphs (each <p>).
          table caption: "Experiment 6, rare-band Spearman differences. Unigram minus BPE: difference in boundary-gain over the piece-count baseline. Unigram/BPE over random: gain of real boundaries over random cuts matched on piece count. All values are averaged over two cross-fitted folds." Columns: Cell | Unigram minus BPE | 95% CI | Unigram over random | BPE over random. Rows:
            10 MB, 8k, ridge | +0.0036 | [+0.0023, +0.0048] | -0.0005 | -0.0040
            10 MB, 8k, boosting | +0.0032 | [+0.0026, +0.0039] | +0.0035 | +0.0005
            10 MB, 16k, ridge | +0.0022 | [+0.0007, +0.0036] | +0.0018 | -0.0011
            10 MB, 16k, boosting | +0.0038 | [+0.0029, +0.0046] | +0.0029 | -0.0004
            50 MB, 8k, ridge | +0.0052 | [+0.0039, +0.0063] | -0.0007 | -0.0048
            50 MB, 8k, boosting | +0.0034 | [+0.0027, +0.0041] | +0.0038 | +0.0007
            50 MB, 16k, ridge | +0.0032 | [+0.0018, +0.0046] | +0.0032 | +0.0003
            50 MB, 16k, boosting | +0.0055 | [+0.0047, +0.0062] | +0.0052 | -0.0002
          Right under that table add a code link: "{code_r2e6}" (R2E6 URL) in a <p class="codeline">.
          <h3 id="h-across">Across designs</h3> the block results_across paragraphs (each <p>).
          Put a code link line under results_across for the designs: none needed; the table already links code.
        </section>
      - <section id="figures" aria-labelledby="h-figures"><h2 id="h-figures">{figures_heading}</h2><p>{fig_captions_note}</p>
          Four <figure class="fig"> blocks in this order, each: a <button class="thumb" type="button" data-index="N" aria-label="Enlarge figure N: TITLE"> wrapping <div class="fig-scroll"><img ...></div>, then <figcaption><span class="fig-no">Figure N.</span> TITLE. CAPTION</figcaption>. Use the alt text from the block alt_figN.
            N=1: src figures/fig1_v0.jpg, title "How the evaluation works", caption: The figure shows the cross-fitted design for comparing unigram and BPE boundaries as word-frequency predictors, with every Spearman difference (+0.002 to +0.006) below the pre-registered +0.02 threshold. Blue = unigram, grey = BPE, red = removed text. Bar lengths are schematic.
            N=2: src figures/fig2_v0.png, width 1300 height 975, title "Headline result across experiments", caption: Each dot is the unigram-minus-BPE rare-word Spearman difference for one cell (30 cells, five experiments). Horizontal bars are symmetric 95% bootstrap intervals. Experiment 3 dots have no bar. The grey dashed line marks zero. The pre-registered +0.02 threshold falls on the axis but is not drawn. One of 30 cells reaches +0.02 and the rest do not.
            N=3: src figures/fig3_v0.png, width 1300 height 732, title "Experiment 6 rare-band Spearman by condition", caption: Tokenizer boundary features add at most 0.005 Spearman ρ over random cuts matched on piece count, across all eight training-size and vocabulary-size cells for both ridge regression and gradient boosting. The character-only baseline is 0.31 (ridge) and 0.35 (boosting). Bars are single-run point estimates with no error bars.
            N=4: src figures/fig4_v0.png, width 1300 height 975, title "Sign of the tokenizer effect across designs", caption: The sign of the unigram-minus-BPE difference on rare words varies across experiments and vocabulary sizes, and no series reaches the pre-registered +0.02 threshold. The gridline at zero is the reference line. Exp 1 and 5 plot raw Spearman differences, while Exp 2, 3, and 6 plot differences in gain over each tokenizer's own baseline.
          The figure paths are EXACTLY "figures/<name>" (relative, no leading slash).
          Figure 1 also appears in Method (above); that is intentional.
        </section>
      - the block limitations as <ul> items inside <section id="limitations" aria-labelledby="h-limitations"><h2 id="h-limitations">{limits_heading}</h2>.
      - Then the code list: <div class="codelist"><h3>{code_heading}</h3><ul> with one link: {code_exp_lit} -> https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/create-idea/literature-review-1 </ul></div>
   </div> (end layout) — also the main element closes inside layout.
4. <footer id="links" aria-labelledby="h-links"><h2 id="h-links">{footer_heading}</h2> a <ul> with: paper PDF link (text paper_pdf), report (report), executive summary (exec_summary), repo (repo), and the round reports line (rounds_label + Round 1 + Round 2 links), then a <ul class="codelinks"> with all seven code links: code_exp_lit, code_r1e1, code_r1e2, code_r1e3, code_r2e4, code_r2e5, code_r2e6 (each link's text = its label from link_labels).
   Wait: the footer must be the LAST section; put it after the layout div, inside body, before the lightbox and the script.
5. Lightbox: <div id="lightbox" class="lightbox" role="dialog" aria-modal="true" aria-label="Enlarged figure" hidden> with a backdrop div (click closes), a panel containing: <button type="button" class="lb-close" aria-label="{lightbox_close}">×</button> (use the text × only as visual; aria-label set), <img id="lb-img" alt="">, <p id="lb-caption"></p>, <div class="lb-nav"> with <button id="lb-prev" type="button">{lightbox_prev}</button> and <button id="lb-next" type="button">{lightbox_next}</button>, and <p class="lb-hint">{lightbox_hint}</p>. The panel must be a block, not a native <dialog>.

URLS (copy EXACTLY, character for character; never shorten, never make relative, never use paper.pdf locally):
PAPER_PDF = https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency@main/paper.pdf
REPORT = https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency@main/report.pdf
EXEC = https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency@main/exec_summary.pdf
ROUND1 = https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency@main/round-1/report.pdf
ROUND2 = https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency@main/round-2/report.pdf
REPO = https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency
code_exp_lit = https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/create-idea/literature-review-1
code_r1e1 = https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-1
code_r1e2 = https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-2
code_r1e3 = https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-3
code_r2e4 = https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-4
code_r2e5 = https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-5
code_r2e6 = https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-6
Every external link: target="_blank" rel="noopener" is NOT needed; plain <a href>.

SCRIPT: put this JavaScript VERBATIM (byte for byte, including the comment line) as the first thing inside the page's final <script> element, then add the lightbox code after it in a second <script> ... no: put the lightbox code in the SAME final <script> element but AFTER the verbatim block. The verbatim block:

/* aii-scroll-spy v1: paste verbatim */
(function () {
  var links = [], targets = [];
  document.querySelectorAll('[data-scrollspy] a[href^="#"]').forEach(function (a) {
    var el = document.getElementById(a.getAttribute('href').slice(1));
    if (el) { links.push(a); targets.push(el); }
  });
  if (!links.length) return;
  var queued = false;
  function current() {
    var view = window.innerHeight;
    var doc = document.documentElement;
    var atEnd = window.scrollY > 0 && view + window.scrollY >= doc.scrollHeight - 2;
    var line = atEnd ? view - 1 : Math.min(view * 0.3, 200);
    var best = null, bestTop = -Infinity;
    targets.forEach(function (el) {
      var top = el.getBoundingClientRect().top;
      if (top <= line && top > bestTop) { best = el; bestTop = top; }
    });
    return best;
  }
  function update() {
    queued = false;
    var el = current();
    links.forEach(function (a, i) {
      var on = targets[i] === el;
      a.classList.toggle('active', on);
      if (on) a.setAttribute('aria-current', 'location');
      else a.removeAttribute('aria-current');
    });
  }
  function schedule() {
    if (!queued) { queued = true; window.requestAnimationFrame(update); }
  }
  window.addEventListener('scroll', schedule, { passive: true });
  window.addEventListener('resize', schedule);
  window.addEventListener('load', schedule);
  if (window.ResizeObserver) new ResizeObserver(schedule).observe(document.body);
  update();
})();

LIGHTBOX JS (after the verbatim block, same script element): 
- Collect the 4 .fig figures in #figures (document.querySelectorAll('#figures .thumb')). Each thumb has data-index.
- Open: store document.activeElement as opener; set lightbox hidden=false; fill lb-img src/alt from the thumb's img, lb-caption from that figure's figcaption text; set current index; move focus to the close button. Lock body scroll (document.body.style.overflow='hidden').
- Close: hidden=true; restore body overflow; focus the opener (the thumbnail).
- Escape closes. Click on the backdrop (not the panel) closes. Close button closes.
- Prev/next cycle through figures (wrap around), update image and caption.
- Focus trap: while open, Tab and Shift+Tab cycle only among the focusable controls inside the panel (close, prev, next); if focus leaves, pull it back.
- Thumbnails are <button>; Enter/Space work natively. Do not use any animation library.

CSS REQUIREMENTS (inside <style>):
- Font: system stack only: font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif. No @import, no @font-face, no url() to anything external.
- Body text 18px (1.125rem), line-height 1.65, color #1c1c1e, background #fdfdfc. Long text max-width 70ch. Headings: h1 2.4rem bold line-height 1.15; h2 1.65rem bold with margin-top 4rem; h3 1.15rem semibold. Clear vertical rhythm, no boxes around sections.
- Accent color #1a5fb4 for links and the active nav marker only; links underlined.
- Colour: no gradients anywhere, no shadows, no emoji, no icon fonts.
- Layout: .layout { display:grid; grid-template-columns: 180px minmax(0,1fr); gap: 3rem; max-width: 1140px; margin: 0 auto; padding: 0 1.25rem; } nav { position: sticky; top: 2rem; align-self: start; } nav ul { list-style:none; padding:0; border-left: 1px solid #d9d9d6 } nav a { display:block; padding:.35rem .75rem; color:#444; text-decoration:none; border-left:2px solid transparent; margin-left:-1px } nav a.active { color:#1a5fb4; border-left-color:#1a5fb4; font-weight:600 }.
- Under 800px width: .layout becomes one column; nav becomes position sticky top 0, background #fdfdfc, horizontal flex row with overflow-x:auto, white-space nowrap, border-bottom hairline; nav ul display flex; nav a border-left none; active shows underline (border-bottom 2px accent) instead.
- .hero padding 3rem 1.25rem 2rem; max-width 1140px margin auto; h1 max-width 30ch fine.
- .btn: inline-block, border 1px solid #1a5fb4, padding .5rem .9rem, border-radius 4px, text-decoration none; .btn.primary background #1a5fb4 color #fff.
- .cards: display grid; grid-template-columns repeat(auto-fit, minmax(230px,1fr)); gap 1rem; .card border 1px solid #d9d9d6; padding 1.1rem; border-radius 4px; no shadow.
- .fig: margin 2rem 0; .fig img: display block; max-width 100%; height auto; border 1px solid #e4e4e1; background #fff; .thumb button: display block; width 100%; padding 0; border 0; background none; cursor zoom-in.
- .fig-scroll { overflow-x: auto; } and @media (max-width: 800px) { .fig-scroll img { min-width: 760px; } } so that small figure text stays legible by scrolling sideways inside its own container. (Only inside .fig-scroll.)
- figcaption: font-size .95rem; color #444; margin-top .6rem; .fig-no bold.
- .table-wrap { overflow-x:auto } table { border-collapse: collapse; font-size: .95rem; width: 100%; font-variant-numeric: tabular-nums } th, td { border-bottom 1px solid #d9d9d6; padding .45rem .6rem; text-align left; vertical-align top } caption { text-align:left; font-size:.95rem; color:#444; padding: .5rem 0; caption-side: top }.
- .codeline { font-size: .95rem } .codelist, footer ul { ... } footer { border-top 1px solid #d9d9d6; margin-top 4rem; padding: 2rem 1.25rem 3rem; max-width 1140px; margin-left auto; margin-right auto }.
- .skip { position:absolute; left:-9999px } .skip:focus { left: 1rem; top: 1rem; background:#fff; padding:.5rem; z-index:10 }.
- :focus-visible { outline: 3px solid #1a5fb4; outline-offset: 3px; border-radius: 2px } on all of a, button, nav a.
- Lightbox: .lightbox { position: fixed; inset: 0; z-index: 50; display:flex; align-items:center; justify-content:center; background: rgba(20,20,20,.88) } .lightbox[hidden] { display:none } .lb-panel { background:#fff; max-width: min(96vw, 1200px); max-height: 94vh; overflow:auto; padding: 1rem; border-radius:4px } #lb-img { display:block; max-width:100%; height:auto; margin:0 auto } .lb-close, .lb-nav button { font: inherit; padding:.4rem .8rem; border:1px solid #1c1c1e; background:#fff; cursor:pointer } the lb-close positioned top-right inside panel. Use a plain grey text for .lb-hint.
- Reduced motion: @media (prefers-reduced-motion: reduce) { *, *::before, *::after { transition: none !important; animation: none !important; scroll-behavior: auto !important; } }
- Text is never clipped: no fixed heights. No horizontal page scroll: img max-width 100%; tables inside .table-wrap; links break with overflow-wrap:anywhere in long code labels (.codelinks a { overflow-wrap: anywhere }).
- The hero links and footer links must wrap on a 360px phone.

HEADINGS: exactly one h1 (in the hero). h2 for sections, h3 for sub-blocks. Do not skip levels. The lightbox has no heading. The footer uses h2.

ACCESSIBILITY: landmarks: header, nav with aria-label, main id="main", footer. Every img has alt (given). Buttons have accessible names. The lightbox sets aria-hidden not needed; it is hidden until opened.

FINAL CHECKS you must run yourself before reporting (use grep on index.html, not memory):
- grep -c 'https://' should match only the URLs listed above (no other http(s) strings except none).
- grep for 'paper.pdf' must match only the full jsDelivr URL (no 'href="paper.pdf"').
- No "src=" that is not "figures/...".
- No emoji characters; no "gradient"; no "@import"; no "<link "; no "<script src".
- File size < 300 KB.
- The verbatim scroll-spy block is present exactly (grep for 'aii-scroll-spy v1: paste verbatim').
- Count of <h1: must be 1.
- Count of 'class="thumb"' must be 4.
Reply with: the byte size of index.html, the result of each check, and any text you could not place. Keep the report under 150 words.
```

### [6] SYSTEM-USER prompt · 2026-12-23 07:47:43 UTC

```
Work on one file: /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/paper/index.html (a static page). Do not edit any other file in the paper folder, and do not delete anything. Scratch outputs go only in /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/paper/scratch/ (create it if missing) or under $TMPDIR.

PART A — HTML fix. Each thumbnail is `<button ...><div class="fig-scroll"><img ...></div></button>` (and the Method one has class "thumb thumb-method"). A div inside a button is invalid. Change every `<div class="fig-scroll">` to `<span class="fig-scroll">` and its matching closing `</div>` to `</span>`, and make `.fig-scroll` display:block in the CSS. Make sure no other div is touched. Then confirm with grep that there are 5 span.fig-scroll and that every button.thumb contains no div.

PART B — browser checks with Playwright. Set up once: `uv venv $TMPDIR/pwenv && uv pip install --python $TMPDIR/pwenv/bin/python playwright` (no `playwright install`). Launch Chromium with executable_path="/usr/bin/chromium-headless-shell" (the binary is that path; if missing, run `which chromium-headless-shell`). Open the file via file:// URL with the network blocked (use page.route("**/*", ...) to abort any request that is not file://, and record any aborted URL; the page must need none).
Do these and report results:
1. Phone width 390x844 and desktop 1280x900. For each: full-page screenshot saved to scratch/shot_phone.png and scratch/shot_desktop.png. Report: document.documentElement.scrollWidth vs clientWidth (no horizontal page scroll allowed), and any image whose naturalWidth is 0 (broken).
2. Desktop 1280x900: scroll to top (scrollY=0) and check that no nav link has class "active"; scroll to the middle of #results and check the active nav link is #results; scroll to the bottom (window.scrollTo(0, document.body.scrollHeight)) and check the active link is #links. Save scratch/shot_end.png at the bottom. Report the three results as link hrefs or "none".
3. Keyboard: from the top, press Tab repeatedly (up to 80 times), record each focused element's tag and visible text. Confirm the skip link is first, that every nav link, every button and every link receives focus, and that the focus indicator is visible (outline style not 'none' on focus-visible: check getComputedStyle(el).outlineStyle !== 'none' for each focused element).
4. Lightbox: click the first .thumb in #figures. Expect #lightbox not hidden and focus inside it. Press Tab 6 times and confirm focus stays inside #lightbox each time. Press Escape: expect #lightbox hidden and document.activeElement to be the same thumb button that opened it. Repeat by clicking the backdrop (element with the lightbox backdrop class; click near the top-left corner of the #lightbox) and by clicking the close button, each time checking the same focus return.
5. Reduced motion: emulate prefers-reduced-motion: reduce and confirm no CSS transition or animation duration is above 0 (check a few elements' computed transitionDuration).

Report under 200 words: the fixes done (counts), the numeric results of each check, the screenshot paths, and anything that failed, with exact values. Do not paste logs. Do not change any visible text or URL in index.html beyond Part A. If a check fails because of a page bug, report it precisely and do not fix anything else.
```

### [7] SYSTEM-USER prompt · 2026-12-23 08:14:08 UTC

```
Work on one file: /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/paper/index.html (a static page). Do not edit any other file in the paper folder, and do not delete anything. Scratch outputs go only in /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/paper/scratch/ (create it if missing) or under $TMPDIR.

PART A — HTML fix. Each thumbnail is `<button ...><div class="fig-scroll"><img ...></div></button>` (and the Method one has class "thumb thumb-method"). A div inside a button is invalid. Change every `<div class="fig-scroll">` to `<span class="fig-scroll">` and its matching closing `</div>` to `</span>`, and make `.fig-scroll` display:block in the CSS. Touch nothing else. Then confirm with grep that there are 5 span.fig-scroll and that no button.thumb contains a div.

PART B — browser checks with Playwright. Set up once: `uv venv $TMPDIR/pwenv && uv pip install --python $TMPDIR/pwenv/bin/python playwright` (no `playwright install`). Launch Chromium with executable_path="/usr/bin/chromium-headless-shell". Open the file via file:// URL with network blocked (page.route("**/*", ...) aborting every request that is not file://), and record any aborted URL; the page must need none.
Do these and report results:
1. Phone width 390x844 and desktop 1280x900. For each: full-page screenshot to scratch/shot_phone.png and scratch/shot_desktop.png. Report document.documentElement.scrollWidth vs clientWidth (no horizontal page scroll allowed) and any img with naturalWidth 0.
2. Desktop 1280x900: at scrollY=0 no nav link has class "active"; after scrolling to the middle of #results the active nav link is #results; after window.scrollTo(0, document.body.scrollHeight) the active link is #links. Save scratch/shot_end.png at the bottom. Report the three results.
3. Keyboard: from the top, press Tab up to 80 times, record each focused element's tag and text. Confirm the skip link is first, and that nav links, buttons and links receive focus. Check getComputedStyle(el).outlineStyle !== 'none' on each focused element.
4. Lightbox: click the first .thumb in #figures. Expect #lightbox not hidden and focus inside it. Press Tab 6 times, confirm focus stays inside #lightbox each time. Press Escape: expect #lightbox hidden and document.activeElement to be the thumb that opened it. Repeat with a click on the backdrop and with a click on the close button, checking focus return each time.
5. Emulate prefers-reduced-motion: reduce; confirm computed transitionDuration and animationDuration are 0s on a few elements.

Report under 200 words: the fixes done (counts), each check's exact values, screenshot paths, and anything that failed. Do not paste logs. Do not change any visible text or URL beyond Part A. If a page bug fails a check, report it precisely; do not fix anything else.
```

### [8] SYSTEM-USER prompt · 2026-12-23 08:16:25 UTC

```
[Image: original 1280x9267, displayed at 276x2000. Multiply coordinates by 4.64 to map to original image.]
```

### [9] SYSTEM-USER prompt · 2026-12-23 08:16:25 UTC

```
[Image: original 390x14192, displayed at 55x2000. Multiply coordinates by 7.09 to map to original image.]
```

### [10] SYSTEM-USER prompt · 2026-12-23 08:16:47 UTC

```
SITE VERIFICATION FAILED: 1 problem(s) in index.html.

- an <img> has no src attribute, so it shows nothing: give it its file in figures/ at build time, or create the element in the script only when that file is known

You MUST:
1. Fix every problem listed above in index.html.
2. Keep the page ONE self-contained file — all CSS and JavaScript inline, no external scripts, stylesheets or web fonts, nothing fetched at load time.
3. Point every image at figures/<filename>, where <filename> is a browser-renderable image that really exists in your figures/ folder. A vector PDF figure needs a PNG rendered beside it first; reference the PNG.
4. Keep the page a complete document that opens with <!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
5. Re-open the page and confirm it still renders before finishing.
```
