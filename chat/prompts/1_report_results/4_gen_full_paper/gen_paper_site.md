# gen_paper_site — report_results

> Phase: `gen_paper_repo` · `gen_full_paper`
> Run: `gen_paper_repo_335c74a8229e` — Unigram tokenization does not substantially improve word-frequency prediction over BPE
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_paper_site` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-12-23 17:53:49 UTC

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
Your workspace: `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/`:
GOOD: `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/file.py`, `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace

Put downloads, unpacked archives, caches and intermediate files in `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/scratch/`. A folder named `scratch` is never kept, anywhere: whatever a later step or a reader needs goes elsewhere in the workspace.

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

- figures/fig1_v0.jpg — "Method overview and main finding" (caption: "The pipeline tokenizes a word (a), extracts features (b), and predicts log frequency (c). Across 8 cells, the unigram boundary gain exceeds BPE by only +0.002 to +0.006, below the +0.02 threshold (orange dashed line). Grey and blue mark BPE and unigram splits. Bars in (b) are schematic, and bars in (c) are medians over 8 cells.")
- figures/fig2_v0.png [render from fig2_v0.pdf first] — "Eight-cell cross-fitted design results" (caption: "Unigram-minus-BPE boundary gain on rare word types across all eight design cells. Every interval excludes zero, but every point estimate (range 0.002 to 0.006) falls well below the pre-registered +0.02 threshold. Error bars are 95\% paired bootstrap confidence intervals from 2{,}000 resamples over 217{,}224 rare types.")
- figures/fig3_v0.png [render from fig3_v0.pdf first] — "Cross-experiment comparison of tokenizer effect" (caption: "Unigram-minus-BPE Spearman difference for rare words at vocabulary size 8,000 across five experiments. The sign is unstable, and no drawn interval reaches the pre-registered $+0.02$ margin. Blue dots are point estimates, and black bars are 95\% bootstrap confidence intervals (2,000 resamples, held-out words ranked beyond 1,000). The dashed line marks zero.")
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
6. LIMITATIONS — what the paper says it does not show. Every limitation it states, none left out;
   verbatim in substance; do not soften it.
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

- The paper PDF, labelled "Read the paper (PDF)": https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency@main/paper.pdf
- The code repository, labelled "Code repository": https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency
- The full research report — every experiment, every table and every dead end: https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency@main/report.pdf
  Label this one "Read the full research report" and place it BESIDE the paper link, never in place of it.
- The executive summary, the short read of the run, labelled "Read the executive summary": https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency@main/exec_summary.pdf
  Place it right beside "Read the full research report".
- The report of each research round, as ONE compact line introduced by "Round reports:" under the document links, each round labelled as given:
  - "Round 1": https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency@main/round-1/report.pdf
  - "Round 2": https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency@main/round-2/report.pdf

Each carries the branch this run publishes to. A link without it opens a DIFFERENT run's work —
it resolves and looks correct, which is why it must be copied rather than derived. They begin
resolving only after this run finishes publishing, so do NOT try to open or verify them.

`paper.tex` carries a third kind of link, per result rather than per paper: its appendix
"Code for each result" maps each result to the code folder behind it, \href{...}{...}. Carry
each one onto the page as a link beside the result it names, using the URL verbatim, the same way
you use the ones above. Do not collapse them into the repository link.

Every artifact this run produced is published with its code. Link EACH of these, verbatim, from the part of the page that discusses that artifact, labelled as given or as the page's own name for it; one the page does not otherwise discuss goes in a short code list above the footer:
- "Code: Tokenizer choice and word-frequency prediction": https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/create-idea/literature-review-1
- "Code: BPE and unigram predict word frequency alike": https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-1
- "Code: Tokenizer choice and word-frequency prediction": https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-2
- "Code: Does word splitting change word-frequency guesses?": https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-3
- "Code: Tokenizer choice and word frequency prediction on WikiText-103": https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-4
- "Code: Tokenizer choice and word-frequency prediction on public English books": https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-5
- "Code: Tokenizer choice and character-level word frequency prediction": https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-6
</links>

Do every item below, in order where order matters. Track them in your todo tool if you have one.

<todos>
TODO 1. Read these skills and follow them: aii-web-tools.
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
visible focus ring, every button does what its label says when clicked (each enlarge button, wherever
its figure stands), the lightbox traps focus and closes on Escape, headings descend without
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

### [2] SKILL-INPUT — aii-web-tools · 2026-12-23 17:53:53 UTC

The agent loaded the **aii-web-tools** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-web-tools
description: "Runs web search, page fetch as markdown, and regex grep over full HTML or PDF text via this skill's own scripts (aii_fast_web_search.py, aii_fast_web_fetch.py) — a free-first keyless search stack with Serper fallback that works even where built-in WebSearch and WebFetch are absent. Use when a query, page, or paper must be searched, read, or mined for an exact quote, number, table value, or methodology sentence, and whenever a lossy summary would lose the detail. Triggers: web search, scholarly search, OpenAlex, Crossref, Serper, fetch a URL as markdown, read a PDF, arXiv, regex grep a page, exact quote, table value, citation check. NOT for: planning a broad multi-source literature review or mass verification campaign — use aii-web-research-tools; NOT for a PDF file already on disk — extraction, form filling, merging and PDF creation are amg-meta-computer-use (PDF); NOT for driving a browser or testing a UI."
metadata:
  is_adrian_approved: true
  category: research-and-web
---

## Web tools

You have three web capabilities: **search**, **fetch**, and **grep** (exact
regex extraction over a full page or PDF).

**Pick where they come from, in this order:**

1. **If you have built-in `WebSearch` / `WebFetch` tools, PREFER those over the
   scripts below.** They may be **deferred tools** (listed by name but with
   schemas not yet loaded) — if so, call `ToolSearch("select:WebSearch,WebFetch")`
   ONCE to load them, then use them normally. Do not skip them just because they
   need that one extra load step; they are the preferred path. Pair them with the
   `aii_web_tools__fetch_grep` script below when you need exact text / numbers /
   methodology that a summary would miss, or when reading a PDF.
2. **Only if you have NO built-in `WebSearch` / `WebFetch`** (e.g. the OpenHands
   backend), use the scripts in this skill (below). They are our own
   implementations — free-first web search (keyless general/scholarly engines,
   Serper fallback), html2text + PyMuPDF for fetch, and regex grep over the full
   document text. They work without any built-in web tools.

Workflow either way: **search** (discover) → **fetch** (read for the gist) →
**grep** (pull exact details / read PDFs).

---

## Running the scripts

Run every script with the skill's pre-provisioned interpreter (it already has
`requests`, `html2text`, `pymupdf`, `python-dotenv`). Set `PY` once:

```bash
export SKILL_DIR="$(realpath "$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools")"
export PY="$SKILL_DIR/../.ability_client_venv/bin/python"
```

`realpath` is required: in amg-os the skill folder is a symlink, and Python resolves the
`..` in its own path textually, so an unresolved `$SKILL_DIR/..` misses the venv and
silently runs a bare interpreter (`No module named 'requests'` or `'fitz'`).

If `$PY` is missing or an import still fails (a fresh worktree's venv holds only the
fig-gen deps), run any script below without a venv, same arguments:

```bash
uv run --no-project --python 3.12 --with-requirements "$SKILL_DIR/scripts/server_requirements.txt" python "$SKILL_DIR/scripts/aii_fast_web_fetch.py" fetch --url "https://arxiv.org/abs/2303.11366"
```

### 1. Search the web (free-first: general or scholarly)

```bash
# general web (default): keyless engines (ddgs, marginalia); Serper only if they miss
$PY "$SKILL_DIR/scripts/aii_fast_web_search.py" --query "neuro-symbolic FOL translation LLM" --max-results 10
# scholarly mode: OpenAlex + Crossref (DOIs, citation counts)
$PY "$SKILL_DIR/scripts/aii_fast_web_search.py" --query "neuro-symbolic FOL translation" --mode scholarly
```

Returns ranked title / URL / snippet lines. `--mode general` (default) uses
keyless general engines; `--mode scholarly` uses academic APIs. Both fall back
to Serper (paid) only when the free engines miss. Use search first to scan the
landscape; snippets are for discovery only — fetch a page before judging it.

### 2. Fetch a page as markdown (HTML or PDF)

```bash
$PY "$SKILL_DIR/scripts/aii_fast_web_fetch.py" fetch --url "https://arxiv.org/abs/2303.11366" --max-chars 10000
```

Built-in `WebFetch` cannot read PDFs, so for a paper's full text use `aii_fast_web_fetch.py fetch` on the arXiv `/pdf` URL (`https://arxiv.org/pdf/<id>`).

`--max-chars` caps output (default 10000). A cut page ends with a line such as
`Shown: characters 0 to 10000 of 97105. Next part: --char-offset 10000.`; pass that
offset to read on. The offsets index the text after menus are stripped, so follow the
printed offsets rather than counting. Handles PDFs transparently via PyMuPDF.

Sources, in order: the live page; when it fails or is a JavaScript shell, Keenable's
copy of the page; then the Wayback Machine's latest copy. A `Source:` line is printed
whenever the text is not from the live page. Keenable and Wayback only get the URL when
it is public: no credentials, no private address, no secret-looking query parameter or
path segment. The `#fragment` is never sent. Keenable keeps the URLs it receives, so
only public ones go to it; `AII_KEENABLE=0` turns it off.

`fetch` drops scripts, styles, forms, navigation and page-level headers, footers and
asides, unless that would leave too little text. `grep` searches the full text, so
nothing is hidden from it. A meta refresh is followed once, and only on a short page.

### 3. Grep a page or PDF (exact regex extraction)

```bash
$PY "$SKILL_DIR/scripts/aii_fast_web_fetch.py" grep --url "https://arxiv.org/pdf/2303.11366" --pattern "verbal reinforcement" --max-matches 20 --context-chars 200
```

Returns only the matching sections with surrounding context — the right tool
for exact numbers, table values, methodology, or long PDFs where a summary
would lose the detail. `-i` for case-insensitive.

**Parallelize** independent searches/fetches in one turn; only sequence a
fetch after the search that produced its URL.

---

## Notes

- The scripts call our ability server. If a script prints
  `Ability service not available`, the server is down — say so rather than
  silently improvising a different search method.
- Do **not** hand-roll your own `requests`/scraping for search when these
  tools are available: Serper returns clean Google results and the fetch/grep
  scripts already handle HTML, PDFs, and encoding.
````

### [3] SYSTEM-USER prompt · 2026-12-23 17:54:54 UTC

```
You are writing reader-facing text for a one-page web summary of a research paper, plus a README for its folder. Read the paper source first: /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/paper.tex (the ONLY source; use only numbers and claims that appear there, at the same precision). Do not read or use anything else.

Paper facts (verbatim from paper.tex; the title is "Unigram tokenization does not improve word-frequency prediction over BPE"; the paper has NO author line, so do not invent one):
- Question: does the choice of subword tokenizer algorithm (BPE vs unigram, both via SentencePiece) change how well a character 5-gram Kneser-Ney model with ridge or histogram gradient boosting (HGB) predicts log word frequency for 217,224 rare English word types in WikiText-103. Study is CPU-only, public text.
- Pre-specified decision rule: unigram-minus-BPE boundary gain must exceed +0.02 Spearman with CI above zero at both vocabulary sizes. Test FAILS.
- Representative cell (10 MB, vocab 8,000, ridge): difference +0.0036 Spearman.
- Eight cross-fitted cells: differences from +0.0022 to +0.0055, all positive, all CIs exclude zero, all below +0.02.
- Five further designs: sign unstable across learners, vocabulary sizes, corpora; bounds effect at zero. Specific values in Table 3 of the paper: ridge-only cross-fitted -0.0130 [-0.0157, -0.0104]; cross-domain evaluation (Gutenberg books) -0.0214 [-0.0298, -0.0126]; out-of-domain tokenizer +0.0046 [+0.0025, +0.0063]; extended vocabulary grid 10 MB ridge -0.0119 [-0.0150, -0.0087]; extended grid 50 MB HGB -0.0042 [-0.0059, -0.0025].
- Extended 16-cell grid (vocab 4,000 to 32,000): 1 of 16 cells passes, 50 MB vocab 32,000 ridge, +0.0297 [+0.0260, +0.0332]. All eight HGB cells negative, reaching -0.0305.
- Random-cut control: gain of unigram over matched random cuts -0.001 to +0.005; BPE -0.005 to +0.001. Paper's reading: gains come from piece count, not boundary placement.
- Shuffled-label control: boundary model exceeds shuffled-label control by 0.285 to 0.352 Spearman across the eight cells.
- Baseline character model: rare-word Spearman 0.311 (ridge), 0.347 (HGB).
- Non-cross-fitted preliminary design (appendix): difference -0.004 to +0.015 across four vocab sizes; sign reversed at three of four sizes in a smaller replication; does not reliably separate the algorithms.
- Limitations as the paper states them (keep substance, do not soften): one language (English); one corpus family (WikiText-103 and Project Gutenberg); one target (corpus frequency, not a human perceived-frequency norm), so no bearing on other languages or word-level properties; vocabulary sizes 4,000 to 32,000 are below current large-model vocabularies of 50,000 to 250,000, effect there not tested; confidence intervals are item-level bootstrap and do not account for tokenizer training seeds, learner hyperparameters, or character model training; cross-fitting removes held-out types from tokenizer training text, realistic for rare words but unlike deployed tokenizers on frequent words.
- Four contributions (paper's list): (1) a controlled test isolating the tokenizer boundary signal from learned representations, on word-frequency prediction from character features; (2) a cross-fitted result with its threshold fixed in advance: +0.0036 at the representative cell, all eight cells +0.0022 to +0.0055, failing +0.02; (3) direction instability across five further designs varying learners, corpora and vocabulary sizes; (4) random-cut evidence that gains from real boundaries come from piece count rather than boundary placement.
- Method in brief: each word type gets features from a character 5-gram KN model (mean char log-probability), word length, piece count, and a binary boundary vector (one per inter-character position where the tokenizer cuts), plus a random-cut control averaged over three seeds. Two-fold cross-fitting with disjoint folds; held-out types are removed from tokenizer training text. Decision rule compares boundary gain (model with boundary features minus piece-count-only model).
- Figure 1 example word: "nanotechnology": BPE at vocab 8,000 gives 3 pieces, unigram gives 2.

Figures (paths relative to the paper folder, use exactly these): figures/fig1_v0.jpg (method overview, schematic, shows nanotechnology example), figures/fig2_v0.png (eight-cell results with 95% CIs), figures/fig3_v0.png (cross-experiment comparison at vocab 8,000). Their captions are in paper.tex; do not rewrite captions.

WRITE THESE THREE FILES (absolute paths, folder /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/):

1. site_copy.md — the page copy, with each block headed by an ID line exactly like `## [id]`. Blocks:
  - [tldr]: one paragraph, 60 to 90 words, plain language: what was asked, what was found, and the single number that carries the finding (the eight-cell range +0.0022 to +0.0055 against the +0.02 threshold set in advance). Not an abstract rewrite.
  - [contrib_1] to [contrib_4]: each a short heading (max 6 words) on line 1 as `HEADING: ...`, then one or two sentences on line 2 as `BODY: ...`, based on the four contributions above.
  - [method_1] to [method_4]: four short paragraphs for a technically literate non-specialist: what goes in (a word type), what happens (two tokenizers, features, the controls), what comes out (predicted log frequency and the boundary gain), why the design is the way it is (fixed predictor so only segmentation varies; cross-fitting against leakage; random-cut control; threshold fixed in advance). Each paragraph 40 to 80 words.
  - [results_1] to [results_6]: one line each, a headline number with what it was measured on and what it is compared against, drawn only from the paper's own comparisons. Cover: representative cell; eight-cell range vs +0.02; five further designs (give the ridge-only and cross-domain values with CIs); extended grid 1 of 16 passing; random-cut comparison; shuffled-label comparison. Keep the paper's precision.
  - [alt_fig1]: alt text for fig1 (what the image shows, not its numbers repeated), max 35 words.
  - [alt_fig2]: alt text for fig2: 8 horizontal points with CIs, one per cell, labelled by text size, vocab, learner, all right of zero and left of the threshold. Max 35 words.
  - [alt_fig3]: alt text for fig3: five experiments as dots with CIs, some right of zero, some left. Max 35 words.
  - [limitations_1] to [limitations_6]: one limitation per line, in the paper's substance, not softened.
  - [nav_*]: short section labels are not needed; skip.
  - [skip_link]: "Skip to main content".
  - [code_note]: one sentence saying the repository holds the code and the scripts that recompute each number, and that each result links to its code folder.
  No author line, no citation block (the paper carries none).

2. README.md — written as if the folder were a GitHub repository: what the study did (two to three short paragraphs), a layout listing with one line per important file: paper.tex, paper.pdf, references.bib, references.json, figures/ (fig1_v0.jpg, fig2_v0.pdf and fig2_v0.png rendered from it, fig3_v0.pdf and fig3_v0.png rendered from it, the *_spec.json files), index.html (the page), workspace/ (LaTeX scratch, ignore), .aii/manifest.yaml. How to run: the study is CPU-only; state that the page is a single self-contained index.html and opens offline. Include a section titled exactly "Restoring removed files" that says no files in this folder were marked for deletion, so there is nothing to restore. Do not mention any absolute server path. Do not mention any user name or email.

3. Return in your final reply (not in a file): the `summary` text for a structured output, 300 to 1200 characters, describing the page's sections, which figures it shows, and which numbers it quotes and where each comes from in the paper.

STYLE RULES for all text: write like a field's best papers, plain and specific. Never use: delve, underscore (as a verb), showcase, intricate, pivotal, realm, commendable, meticulous, tapestry, garner, multifaceted, "it is worth noting", "plays a crucial role", "not only ... but also". At most 3 em dashes per 1,000 words (prefer commas, colons, full stops; ideally zero). Mix short and long sentences. Hedge only where the evidence is thin (at most about 15 hedges per 1,000 words). No emoji. Never change a number's value or precision, never add a comparison the paper did not make, never invent a headline figure.

Reply briefly when done: the three paths written, and the summary text.
```

### [4] SYSTEM-USER prompt · 2026-12-23 17:59:20 UTC

```
Revise a file you already wrote. Path: /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/site_copy.md. Read it first, then apply ONLY these changes (keep every other line exactly as it is, including the `## [id]` headers):

1. [contrib_3] BODY: replace the final sentence "Values range from -0.0214 to +0.0052 at vocabulary 8,000 alone." with: "The ridge-only cross-fitted design and the cross-domain evaluation both favor BPE, while the out-of-domain tokenizer design favors unigram."

2. [method_4]: replace "The +0.02 Spearman threshold was fixed before the experiment, so the result is not a post-hoc comparison." with "The +0.02 Spearman threshold was specified in advance."

3. [alt_fig1]: replace the whole line with: "Pipeline diagram for the word nanotechnology: BPE and unigram splits, the feature extraction step, and a two-bar comparison of BPE and unigram boundary gain against a dashed threshold line."

4. [alt_fig2]: replace the whole line with: "Eight horizontal point estimates with 95 percent confidence intervals, one per experimental cell, all to the right of a dashed zero line."

5. Also in [results_3] and elsewhere, nothing else changes.

Then rewrite the summary you return. Table numbering in the paper: Table 1 is the eight-cell main table, Table 2 is the cross-design table (Figure 3 is drawn from it), and Table 3 is the full 16-cell appendix grid. The summary must not cite a table number for the cross-design or appendix results that differs from these, and must say "Table 2" for the five further designs and "Table 3" (appendix) for the extended 16-cell grid. Keep the summary 300 to 1200 characters, same content otherwise.

Use the same style rules as before (no banned words, few em dashes, no invented numbers). Reply with the revised summary text only, plus one line confirming site_copy.md was updated.
```

### [5] SYSTEM-USER prompt · 2026-12-23 18:00:44 UTC

````
Build ONE file: /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/index.html . Write nothing else into the paper folder. Do not modify paper.tex, paper.pdf, figures/ or any other existing file.

TEXT SOURCE. All reader-facing prose comes from /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/site_copy.md. Each block is headed `## [id]`. Use the text of each block VERBATIM (do not reword, shorten or add). For the contribution blocks, the line `HEADING: x` is the card heading and `BODY: y` is the card text. Skip the [skip_link] text except as the skip link label.
Figure captions: take them from /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/paper.tex, the figure environments at lines 40-45 (fig1), 47-52 (fig2), 188-193 (fig3). Convert LaTeX: `2{,}000` -> `2,000`, `95\%` -> `95%`, `$+0.02$` -> `+0.02`, `--` stays `--` only if present (use an en dash in plain text otherwise). Caption prefix: "Figure 1.", "Figure 2.", "Figure 3.".
Results table: copy Table 1 from paper.tex lines 140-153 (the 8 rows: Training size, Vocab, Learner, Difference, 95% CI) as a real HTML table with a caption "Difference in boundary gain (unigram minus BPE, Spearman) on rare word types in the cross-fitted eight-cell design." Numbers exactly as in paper.tex.

PAGE STRUCTURE, top to bottom:
1. Skip link first in body: `<a class="skip" href="#main">Skip to main content</a>`.
2. `<header id="top">`: `<h1>` = "Unigram tokenization does not improve word-frequency prediction over BPE" (no author line: the paper has none, do not add one). Then a paragraph `<p class="lead">` with block [tldr]. Then the link group, in this order: a link "Read the paper (PDF)" to the PDF URL below; beside it (same row, a flex row) "Read the full research report" to the report URL; beside that "Read the executive summary" to the exec URL; then "Code repository" to the repo URL. Then a paragraph "Round reports:" followed by two links on one line, labelled "Round 1" and "Round 2".
3. `<nav aria-label="Sections" data-scrollspy>` containing links (href="#contributions" "Contributions", "#method" "Method", "#results" "Results", "#figures" "Figures", "#limitations" "Limitations"). Place the nav as a sticky left column at desktop width (>= 900px, grid with main), as a horizontal wrapping bar at the top of the content on phones. Only `<a>` elements inside it.
4. `<main id="main" tabindex="-1">` containing:
  a. `<section id="contributions" aria-labelledby="h-contrib">` with `<h2 id="h-contrib">Contributions</h2>`, then four cards (`<ul class="cards">` with `<li>` cards, each `<h3>` heading from HEADING and `<p>` from BODY). Cards are defined by a single 1px hairline border, no shadows, no gradients.
  b. `<section id="method" aria-labelledby="h-method">` with `<h2 id="h-method">Method</h2>`. First, the method figure: `<figure>` containing a `<button type="button" class="fig-btn" data-lightbox="fig1" aria-label="Enlarge Figure 1: method overview">` wrapping `<img src="figures/fig1_v0.jpg" alt="ALT">` (ALT = block [alt_fig1]), then `<figcaption>` with caption 1. Then the four paragraphs [method_1] to [method_4] as `<p>`.
  c. `<section id="results" aria-labelledby="h-results">` with `<h2 id="h-results">Results</h2>`. Then the Table 1 `<figure>`/table inside a `<div class="scroll">` (horizontal scroll container). Then `<ul>` with items [results_1] to [results_6] as `<li>`. Beside the code: after the list, add a line for each code link, as a short list with heading "Code for these results" inside the section, labelled exactly as follows: "Code: BPE and unigram predict word frequency alike" -> exp1 URL (round-1/experiment-1) ; "Code: Tokenizer choice and word-frequency prediction on WikiText-103" -> exp4 URL (round-2/experiment-4) ; "Code: Tokenizer choice and word-frequency prediction on public English books" -> exp5 URL (round-2/experiment-5) ; "Code: Tokenizer choice and character-level word frequency prediction" -> exp6 URL (round-2/experiment-6). Also place the exp6 link inside the results list next to [results_1] (the code for the eight-cell design), and the exp4 link next to [results_4], the exp1 and exp5 links next to [results_3]. Inline links are fine. Labels as given above.
  d. `<section id="figures" aria-labelledby="h-figs">` with `<h2 id="h-figs">Figures</h2>`, then a gallery of ALL THREE figures, each in a `<figure>`: a `<button type="button" class="fig-btn" data-lightbox="figN" aria-label="Enlarge Figure N: SHORT">` wrapping `<img src="..." alt="ALT">`, then `<figcaption>` with the caption. Sources: fig1 -> figures/fig1_v0.jpg (alt = [alt_fig1]); fig2 -> figures/fig2_v0.png (alt = [alt_fig2]); fig3 -> figures/fig3_v0.png (alt = [alt_fig3]). SHORT labels: "method overview", "eight-cell results", "cross-experiment comparison". Images: width 100%, height auto, max-width 100%.
  e. `<section id="limitations" aria-labelledby="h-lim">` with `<h2 id="h-lim">Limitations</h2>` and a `<ul>` of [limitations_1]..[limitations_6].
5. Above the footer, a `<section aria-labelledby="h-code">` with `<h2 id="h-code">Code</h2>` and a short `<ul>` of the three remaining artifact code links, labelled exactly: "Code: literature review" -> lit URL (create-idea/literature-review-1); "Code: BPE and unigram predict word frequency alike" is already on the results list, so instead put "Code: Tokenizer choice and word-frequency prediction" -> exp2 URL (round-1/experiment-2) and "Code: Does word splitting change word-frequency guesses?" -> exp3 URL (round-1/experiment-3). So this list has three items: lit, exp2, exp3. Also keep [code_note] text in the footer.
6. `<footer>` containing: the paper link, report link, exec link, repo link and the Round 1 / Round 2 links again (same labels), then the [code_note] text. No citation block (the paper has none).

LINK URLS (copy character for character, do not shorten, do not make relative):
PDF = https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency@main/paper.pdf
REPORT = https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency@main/report.pdf
EXEC = https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency@main/exec_summary.pdf
ROUND1 = https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency@main/round-1/report.pdf
ROUND2 = https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency@main/round-2/report.pdf
REPO = https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency
LIT = https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/create-idea/literature-review-1
EXP1 = https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-1
EXP2 = https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-2
EXP3 = https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-3
EXP4 = https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-4
EXP5 = https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-5
EXP6 = https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-6
Use no other external URL. The file must not reference paper.pdf by a local name.
Round link labels: "Round 1" -> ROUND1, "Round 2" -> ROUND2.

STYLE AND ACCESSIBILITY (hard requirements):
- Single file, all CSS in one `<style>` in head, all JS in one `<script>` at end of body. No external script, stylesheet, font, or analytics. Nothing fetched at load. No emoji. No gradients. No icon fonts.
- The file must begin exactly with: `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">` then `<title>` (use the paper title), then the style element, then `</head><body>`.
- System font stack only: font-family: system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif. Body 18px, line-height 1.65, measure max-width about 70ch for text. Headings: h1 about 2.4rem, h2 about 1.6rem, h3 about 1.1rem, clear size jumps.
- Light theme: background #fcfcfa, text #1a1a1a, one accent #1d4f91 used for links and the active nav marker, hairline borders #d9d9d4. No shadows.
- Desktop (>= 900px): grid with sticky nav column (about 200px) on the left, main on right, max total width about 1100px. Phone (360px and up): single column, nav as a wrapping horizontal list. No horizontal page scroll: img max-width 100%; tables inside a div.scroll with overflow-x: auto.
- Section spacing: margin-top about 4.5rem between sections.
- a:focus-visible, button:focus-visible: outline 3px solid #1d4f91 with outline-offset 2px. .skip is visually hidden until focused.
- Scroll-spy styling: `[data-scrollspy] a.active` (and aria-current) bold, accent colour, with a left border.
- prefers-reduced-motion: `@media (prefers-reduced-motion: reduce) { *, *::before, *::after { transition: none !important; animation: none !important; scroll-behavior: auto !important; } }`. Lightbox has a short opacity transition (150ms) only outside reduced motion.
- Lightbox: `<div id="lightbox" role="dialog" aria-modal="true" aria-labelledby="lb-title" hidden>` containing a `<button type="button" id="lb-close" aria-label="Close enlarged figure">Close</button>`, `<img id="lb-img" alt="">`, and `<p id="lb-title">` (caption text, filled by JS from the figure's figcaption). Styled as fixed full-screen dark backdrop (rgba(0,0,0,0.85)) with the image max-width 95vw, max-height 85vh, object-fit contain. Clicking the backdrop (event target is the lightbox element itself) closes it. Escape closes it. Tab cycles only among focusable elements inside the lightbox (the close button; the image is not focusable), so focus is trapped. Opening: remember document.activeElement (the thumbnail button), set lb-img src and alt from the thumbnail img, unhide, focus lb-close, set body overflow hidden. Closing: hide, restore body overflow, return focus to the remembered thumbnail button. Wire every `.fig-btn[data-lightbox]` with a click handler.
- The main element has tabindex="-1" so the skip link moves focus there.
- Tables: `<caption>` present, `<th scope="col">` headers.

SCROLL-SPY SCRIPT: paste this VERBATIM as the first thing inside the page's script element at the end of body (after your own JS, or before, but unchanged):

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

Then your lightbox JS in the same script element.

CHECK BEFORE REPORTING (run these with Bash and fix anything they show):
- `grep -c "<script src\|<link rel=\"stylesheet\|@import\|http" index.html` shows only the URLs listed above in the links; list every http URL with grep -o "https\?://[^\"' )]*" index.html | sort -u and confirm each is one of the URLs above.
- grep -o 'src="[^"]*"' index.html : each must be figures/fig1_v0.jpg, figures/fig2_v0.png or figures/fig3_v0.png, and those files must exist in figures/ (ls).
- grep -c "paper.pdf" index.html must show only the full CDN PDF URL, never a bare "paper.pdf" path.
- Confirm there is exactly one h1, and no emoji (grep for non-ASCII characters other than the en dash, the middle dot if any, and quotes; report what you find).
- Confirm the scroll-spy block is byte-identical to the block above (diff it against a copy you saved to a file under $TMPDIR).
- Confirm every number in the page appears in paper.tex (grep each distinct number).

Reply with: the file path, the outcome of each check above in one line each, and anything you could not do. Keep the reply under 25 lines.
````
