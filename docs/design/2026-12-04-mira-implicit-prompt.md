# Recovering the implicit prompt behind the Gädeke hand graph

*Design note, 2026-12-04. Follows `2026-11-01-mira-denovo-stages.md` and the two de novo runs on
eLife 105391v2. Agreed in discussion with Zach Mainen; the strategy draws on a read-only review of
both runs by a Fable agent.*

## The aim

The hand-built Gädeke graph (97 nodes, `runs/gadeke-2026-guilt-insula/mira-hand/` in
elife-claim-trees) was not written from a prompt. It was built in conversation between 16 and 28
October, and every choice in it was made by reading the paper with a purpose: deciding what the
paper asks, what it bets on, which rivals it takes seriously, which results decide between them.
That purpose acted as a prompt that was never written down. The aim of this work is to write it
down: to recover the instructions which, given to a model with nothing but the article text, would
produce the hand graph.

Success is not a matching node count. Both de novo runs show why counts mislead. The Opus run's 52
`opposes` edges looked like over-generation by the model, and its nine alternatives looked like a
near match, but most of those edges came from the runner's own code, and two of those alternatives
are rivals the paper does not hold. What has to be reproduced is the hand graph's *meaning*: the
same questions at the same height, the same rival explanations stated as their proponents would
state them, the same results doing the same work in the argument. It also has to come out
reliably. Temperature cannot be set on the subscription backend, so a single run that gets it
right does not show an instruction works. Repeated runs must agree.

For this phase, the hand graph is the reference and is not questioned. Where a de novo graph
differs, we ask what instruction is missing, not whether the hand graph is wrong.

## What we have to work from

**The explicit prompt eLife already uses.** The MIRA community extractor is a single call with a
system message and a user preamble. It is vendored unedited in this repo at
`extract/prompts/external/mira-extraction/` (upstream `src/prompt.ts` at the 2026-08-11 commit),
together with our `variant-1` and the separate alternatives pass. The extractor has already run on
Gädeke: three Nemotron runs and two Sonnet runs are in `mira-baseline/` in the corpus.

**The prototype the hand graph was aligned to.** eLife's July prototype graph is the extractor's
*output*: a run of the community prompt with a free Nemotron model on the v1 PDF, which eLife then
hand-edited. It has 34 nodes, 6 claims and no `opposes` edges. The hand graph kept the wording of
the six findings it shares with the prototype. Some of that wording therefore came from the
community prompt and its model, and some from eLife's edits. Separating the two by rerunning the community prompt on Nemotron has not been possible: all three
Nemotron baseline runs in `mira-baseline/` timed out and returned nothing. None of the six sentences
occurs in the paper text, so their exact words are out of a prompt's reach in any case; their
specificity is not. One thing to
check: whether the upstream prompt changed between the July run and the August commit we vendored.

**The record of the hand build.** The CHANGELOG in `mira-hand/` lists the turns the build took:
questions lifted a level and Q3 merged into Q2; plain summaries on every node; cited works collapsed
to a source document plus evidence; the IFG reading made its own claim; every finding made to reach
a question. The session transcripts hold the exact words, and Zach confirms the build took place
entirely in them. Each correction there is a fragment of the implicit prompt, in the form it was
actually given.

**Two de novo runs and a diagnosis.**
- Run 1 is Sonnet 4.5 with prompts that, it turned out, carried examples from this paper.
- Run 2 is Opus 5.5 with those examples removed and four rules changed.

The Fable review found that the largest remaining gaps are in the runner's code rather than in
prompts or models:
- The panel parser reads "Figure 2B, C" but not this paper's "Figure 3A, 3B, 3E and 3F". The
  Figure 3 call therefore asked only for panels A, C and D, and the Study 2 results were lost.
- Results that cite no panel are shown to no model call. The signature comparison, with its
  evidence, finding and the only evidence against the "another emotion" rivals, never reached the
  model.
- Evidence is duplicated when a figure and its supplementary table are separate groups.
- An alternative that names a finding is expanded into one edge per evidence item under that
  finding.

## The method

### Recover the prompt as changes to the community prompt

The community prompt is the baseline, because it is what eLife runs and what the prototype came
from. The implicit prompt is written as changes to it, in three kinds:
- **additions** the hand build made: questions one level above any hypothesis; rivals in their
  proponents' voice; checks attached to the finding they protect;
- **changes of grain**: how much one evidence node or one finding holds;
- **things the community prompt never asks for at all.**

Every instruction carries its provenance: the transcript turn it came from, or the divergence that
motivated it. Stated this way, the result is something eLife could adopt, and our `variant-1`
already began in this form.

The first source is the transcripts. They are read side by side with the community prompt, and
each correction made during the build is restated as a general instruction. Generality is a hard
rule throughout. "Pose questions at the height the article as a whole asks them" is an instruction;
"there are two questions" is the answer written into the prompt. An instruction that names this
paper's content is rejected, however well it scores.

### Two independent readings that must converge

The present pipeline is a single chain. Evidence is extracted panel by panel, and findings,
hypotheses, alternatives and questions are then built on top of it. The later stages look
top-down, but they cannot disagree with the evidence stage, because they are made from its output.
The hand build worked the other way: it read for the argument first and gathered evidence for it,
then revised globally.

Neither direction alone is reliable, so the process has two readers that do not see each other's
work.

The **top-down reader** reads for the argument: the questions, the hypotheses, the rivals, and the
findings that decide between them. Its coverage target is every sentence that carries the argument.
That means the abstract's claims, the stated aims, the Results headings, and the Discussion's
conclusions and concessions.

The **bottom-up reader** reads for the evidence. Its coverage target is every sentence that
reports a result, whether or not it cites a panel. That means every Results or Methods sentence
with a statistic or a stated outcome must sit under an evidence node. This single criterion
replaces the panel list as the test of completeness, and it would have caught both code defects
above.

A **reconciler** then joins the two. Convergence has a precise meaning: every top-down claim is
reached by bottom-up evidence, and every bottom-up evidence item lands under a top-down claim. What
is left over on either side is the disagreement, and it is the most informative output of a run.

This is the principle of the original claim-graphs method (`docs/method.md`), reduced to the split
that suits MIRA. That method used three readers partitioned by framing, literal numerics and
computational structure, reconciled by a fourth call. On Gädeke, a single reading of the whole
paper recovered slightly more of the curated tree but missed every alternative the paper rules
out, while the partitioned readings found them. The same method warns against *manufactured
agreement*: readers answered in one context agree because they share it. The two readers must run
as separate calls.

### Checks flag; they do not refuse

There are two kinds of check, and they are treated differently.

**Form checks in code** stay. They test that an anchor is in the text, that edges are legal and
that keys resolve. They are cheap, deterministic and accountable. But they flag rather than refuse:
a failed item stays in the output, marked, visible and recoverable. The first run shows why. Of 25
anchor refusals, 21 were straight quotes standing in for curly ones, and three real alternatives
were dropped for citing a finding instead of evidence. A refusal is silent loss.

**Meaning checks by a model** ("is this really a finding?") are not part of the pipeline. A model
filter answers to no one, can reject only what is present, and cannot notice what is missing. In
this design the disagreement between the two readers does that work, and more informatively.

### The judge gives feedback, not scores

The ruler is an agent, not a number. The judge reads:
- the article text;
- the hand graph;
- the instructions recovered so far;
- the de novo graph.

For each hand node it reports whether the de novo graph reproduces its meaning, and where. Shared
anchor sentences between the two graphs make the first pairing mechanical; meaning settles the
rest. Where the meaning is not reproduced, the judge names the stage and reader at fault, says what
in the prompt or code most likely led there, and proposes the **missing instruction**: a general
sentence which, added to that reader's prompt, should have produced the hand graph's choice. It
also reads what the de novo graph added, and says whether each addition follows the instructions
or breaks one.

The judge's criteria are the instructions themselves, so the extractor and the judge are held to
the same written standard. The judge sees both graphs blind to which is the reference, so that its
pairing is not anchored on the hand graph.

### Test each instruction by running it

A candidate instruction is added to its reader's prompt, and the run restarts from the earliest
stage it affects. That stage is run two or three times with Opus. The instruction counts as
recovered when the hand graph's meaning comes out in every repeat. Opus is used throughout; this
paper has credits for it. Model comparisons come only at the end, on frozen prompts.

### Zach reviews instructions, not counts

Each iteration ends with Zach's review of the judge's feedback and the candidate instructions. He
can accept, reword or reject each one. A disagreement with the judge usually means an instruction
is missing or wrongly stated, so the review corrects the implicit prompt as well as the run.

### Headley, soon and blind

Every instruction above is motivated by Gädeke. The stage design itself was written from the hand
build, so removing examples from the prompts does not make it general. The test is Headley.
Freeze the prompts, the code and the instructions, run Headley, and do not tune on its output.

With no hand graph for Headley yet, the judge works from the instructions alone, and Zach's reading
of the run is the evaluation. It should run soon, after the first iteration rather than at the end,
so that over-fitting shows up while it can still be corrected.

## The workbench

The process needs one place where it can be seen and worked with. This is a page, built by a
script from the repo and the run folders and republished to the same link after each iteration.
It replaces the current harness page, which shows one run and cannot be answered. It shows:

- **The loop**, and which iteration it is in.
- **The implicit prompt under reconstruction.** Each instruction appears with its provenance, the
  runs that tested it, whether the meaning came out, and Zach's verdict.
- **The pipeline**, reader by reader and stage by stage. Each stage opens onto:
  - its prompt, with a diff against the previous version and against the community prompt;
  - its code, meaning the actual functions;
  - the instructions that apply to it.
- **The runs.** For a chosen run: what each stage produced and flagged, every call as sent and as
  answered, the judge's feedback, and links to that run's graph viewer and its comparison with the
  hand graph.
- **Feedback on everything.** A verdict and a comment on every instruction, every judge item and
  every stage. Feedback is stored in the page's own database, so it survives republishing and can
  be read back and acted on directly.

## Order of work

1. **Mine.** Read the hand-build transcripts against the community prompt, and draft the implicit
   prompt as changes to it, each change with its source. The first draft is
   `2026-12-04-mira-implicit-prompt-draft.md`: 36 changes with sources, the split between the two
   readers, and the gaps and conflicts the record leaves.
2. **Fix the runner's code.** This needs no model calls:
   - the panel parser;
   - coverage of result sentences that cite no panel;
   - merging duplicate evidence;
   - one claim-to-claim `opposes` edge in place of the expansion;
   - checks marked before findings are drawn;
   - form checks that flag instead of refusing.
3. **Restructure into two readers and a reconciler.** The present stages become parts of the
   bottom-up reader where they fit.
4. **Build the workbench** on what exists: the two runs, the current prompts and code, and the
   drafted instructions.
5. **Write the judge**, run Opus with the drafted prompt, and judge the run. Zach's first review
   follows.
6. **Freeze and run Headley.** Then iterate on Gädeke only.

## Open questions

- **How much of the hand graph's wording is reachable from the text at all.** The six findings
  kept from the prototype are the known case. There may be others where a choice made in
  conversation depended on knowledge outside the article.
- **Whether the two readers should each be staged.** The top-down reader may be one call and the
  bottom-up reader several, as now. This is to be settled by what the convergence step needs.
- **When the hand graph becomes questionable again.** It is fixed for this phase. Once the implicit
  prompt is written down, choices in it that resist every general instruction are candidates for
  revision. That decision is Zach's.
