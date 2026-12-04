# The implicit prompt behind the Gädeke hand graph — draft

*Draft, 2026-12-04. Step 1 ("Mine") of `docs/design/2026-12-04-mira-implicit-prompt.md`. Written as
changes to the MIRA community system message (`extract/prompts/external/mira-extraction/system_message.txt`,
cited below as "community rule N"). Prior art is `system_message.variant-1.txt` ("variant-1"),
`alternatives_pass.txt` and the stage specification `docs/design/2026-11-01-mira-denovo-stages.md`
("stage spec"). Nothing here was run.*

**How sources are cited.**
- `Z <timestamp>` is a message of Zach's in the hand-build session (Claude Code session `547f59f2`,
  7 October to 3 November 2026). `Z meeting` is one of Zach's own lines in the eLife call transcript he
  pasted into that session at 2026-10-16T15:35.
- `C <timestamp>` is a reply of Claude's in the same session. "(jsonl)" marks a reply found by searching
  the full session file rather than the extracted windows.
- `hand.py:N` is a line of `gadeke_hand.py`. `CL` is the hand graph's `CHANGELOG.md`, `README` its
  `README.md`.

Node ids are the delivered typed ids, with the builder's key in brackets.

**Where the instructions come from.** Most of what the record holds came from Claude, not from Zach.
Zach's own instructions are few and decisive. In the meeting he stated his method: top-down and
bottom-up readings that must match, every statistic and panel accounted for, explicit alternatives
only, typed hypotheses, checks as "means of support", and minimal additions. In review he made five
corrections: lift the questions, merge Q3 into Q2, move the misplaced alternative, keep the original
wording, and write summaries without stats or editorial remarks. Claude's 16 October and 26 October
turns turned these into rules, and the builder's section comments recorded them. Each **source**
line below says which of these it is. An instruction with only a Claude or builder source is a
proposal Zach accepted by not objecting, not one he gave.

---

## Part 1. Changes to the community system message

### 0. Frame

**0.1 — Add types by subclass, not by new relations.**
- **Kind:** addition.
- **Instruction:** "Use only MIRA's seven node types and eight relations. Where a node's role in the
  argument must be visible to a reader, mark it with a `subtype` field rather than a new relation:
  `Hypothesis` or `Alternative` on a Claim, `Check` or `Cited` on an Evidence. A subtype never changes
  which edges are legal."
- **Replaces:** nothing. The OUTPUT object gains `subtype`. See also 6.2, 9.3 and 10.2 for the other
  added fields.
- **Source:**
  - Z meeting: "my approach would be to be minimalistic and try to add as few things as possible"
    and "claims are somehow not typed, so they're kind of floating".
  - Z 2026-10-16T15:40: "yes, give them a subclass". Claude had recommended no Check subclass, and
    Zach overrode that.
  - Z 2026-10-27T10:44: "Is there a sub-type to use?", asked about cited work.
  - C 2026-10-16T15:36, item 4: "base MIRA relations only, no custom edges yet".
- **Shows in the hand graph as:** H1 (h1), K7 (e_vs_risky).

**0.2 — Widen the Claim definition.**
- **Kind:** replacement.
- **Instruction:** "A Claim is a proposition the paper puts in play: what it asserts as a result, what
  it bets on and sets out to test, and what it raises in order to argue against or leaves open.
  Whether the authors hold a claim is carried by its subtype and by the edges that support or oppose
  it."
- **Replaces:** "an atomic, generalized assertion the authors make: a finding, conclusion, or
  hypothesis".
- **Source:**
  - Z meeting: "a claim can be a claim that the authors are supporting, but it can be a claim that
    the authors are actually opposing".
  - C 2026-10-26T11:16 (jsonl): "MIRA's Claim definition only collects what the authors assert".
  - Variant-1 made the same change.
- **Shows in the hand graph as:** A1 (a_own).

### 1. Questions

**1.1 — Pose questions one level above the hypotheses.**
- **Kind:** replacement.
- **Instruction:** "Pose each Question one level above any hypothesis that answers it, as an open
  question ('how does…', 'which…') that the authors' hypothesis and its rivals can each answer. A
  Question must not restate a hypothesis as yes-or-no."
- **Replaces:** community rule 5, "If the paper does not state a question explicitly, infer at most
  one or two that the claims clearly answer — no more."
- **Source:**
  - Z 2026-10-16T16:09: the question and the hypothesis "seem to[o] redundant. should the question be
    stated at a higher level? like 'how does being responsible for a risky choice affect a person's
    feelings'?"
  - C 2026-10-16T16:10: "the behavioural question becomes … with guilt as the paper's answer and the
    alternatives as the others".
  - CL 1.0.0: "questions lifted a level".
- **Shows in the hand graph as:** Q1 (q1) against H1 (h1).

**1.2 — One question per line of inquiry, not per hypothesis.**
- **Kind:** change of grain.
- **Instruction:** "Emit one Question per line of inquiry the hypotheses divide into. Hypotheses that
  are parts of one inquiry share its Question. Do not emit one Question per hypothesis."
- **Replaces:** variant-1 rule 5, "emit one 'Question' for each hypothesis the paper commits to".
  This is not a community passage; see Part 3, item 1.
- **Source:**
  - Z 2026-10-16T16:09: "question 3 seems tome to belong to question 2".
  - C 2026-10-16T16:12: "the four imaging hypotheses … all sit under Q2".
  - CL 1.0.0: "Q3 merged into Q2".
  - Stage spec, stage 7: "one per line of inquiry the hypotheses divide into".
- **Shows in the hand graph as:** Q2 (q2), which H2, H3 and H4 address.

**1.3 — Alternatives, checks and controls get no Question.**
- **Kind:** addition.
- **Instruction:** "Never create a Question for an alternative, a check or a control. Attach it under
  the Question of the claim it bears on."
- **Replaces:** nothing. The community prompt is silent.
- **Source:**
  - Z 2026-10-07T19:35: "What would be a way to format the control experiments - alternatives ruled
    out? … Adding more questions seems wrong."
  - C 2026-10-07T19:36: "The question stays single."
  - Variant-1 rule 5: "A check … gets no Question of its own."
- **Shows in the hand graph as:** A1–A6 all address Q1.

**1.4 — Anchor a question to a gap or an aim.**
- **Kind:** addition.
- **Instruction:** "Anchor a Question to the sentence where the paper states the gap it addresses or
  its aim ('we sought to…', 'remain unknown')."
- **Replaces:** nothing. Community rule 12 asks only for "the sentence that … poses the question".
- **Source:**
  - hand.py:43, the anchor of Q2.
  - C 2026-10-16T15:50: "The weakest anchor is Q3's; the paper never states that question as a
    question."
- **Shows in the hand graph as:** Q2 (q2). Q1's anchor is weak; see Part 3, item 13.

### 2. Hypotheses

**2.1 — Mark each tested bet as a Hypothesis.**
- **Kind:** addition.
- **Instruction:** "For each proposition the authors commit to and set out to test, emit a Claim with
  `subtype: Hypothesis` that `addresses` its Question. State the bet in the authors' terms. Anchor it
  to a sentence of intent placed before the result ('we hypothesized', 'we predicted', 'we expected',
  'we asked whether'), never to a result sentence. The test: would the
  authors have called it a prediction before seeing the data?"
- **Replaces:** nothing. The community prompt folds hypotheses into Claim, so a hypothesis there is a
  claim like any other.
- **Source:**
  - Z meeting: "one layer is to call something explicitly a hypothesis. It's a type of claim".
  - C 2026-10-26T11:09: "A hypothesis states the bet the authors made before looking at the data, in
    their own terms, and its anchor is the sentence in the Introduction or Results where they place
    that bet."
  - hand.py:128, the section heading.
- **Shows in the hand graph as:** H3 (h3, anchored to "We hypothesized that connectivity…") and H2.

**2.2 — Findings link the evidence to the hypothesis.**
- **Kind:** addition.
- **Instruction:** "A hypothesis is supported or opposed by findings, never directly by this paper's
  Evidence. Evidence supports the finding, and the finding supports the hypothesis. A hypothesis must
  not restate the finding that supports it."
- **Replaces:** nothing. Community rule 7 allows Claim→Claim only "when the AUTHORS argue one claim
  from another"; this makes finding→hypothesis the standard link. Variant-1 rule 7 began this.
- **Source:**
  - C 2026-10-26T11:09: "Evidence never touches a hypothesis directly. Evidence supports or opposes
    findings, and findings support hypotheses."
  - Z 2026-10-16T16:09, on the redundancy.
- **Shows in the hand graph as:** E23 → F1 → H1. Part 3, item 5 lists the exception.

### 3. Findings

**3.1 — One finding per figure-panel group.**
- **Kind:** change of grain.
- **Instruction:** "A finding is a Claim stating a result as a proposition. Emit one per figure-panel
  group: results the paper reports together, across panels or across studies, are one finding with
  one Evidence node per study and statistic beneath it. Do not emit one finding per Evidence node, nor
  one per section. A paper usually yields roughly ten to twenty findings."
- **Replaces:** nothing explicitly. In practice the community prompt yields about six headline claims;
  the prototype has six.
- **Source:**
  - hand.py:145: "FINDINGS (Claim) — the results as propositions, one per figure-panel group".
  - Z 2026-10-16T15:35: "claims that approximately or exactly map to figure panels".
  - Z meeting: "10, 20 is what I would think makes sense in a paper".
  - Stage spec, stage 3: "Figure 3D and 3H are one finding with two evidence nodes".
- **Shows in the hand graph as:** F1 (f_guilt), supported by E23 and E24.

**3.2 — Every finding reaches a question.**
- **Kind:** addition.
- **Instruction:** "Every finding must reach a Question. It either supports or opposes a hypothesis,
  or, if it tests none, `addresses` the Question directly. A result that tests no hypothesis is a
  finding, not a Question of its own."
- **Replaces:** nothing. This sharpens community rule 10's "it answers one of the paper's questions".
- **Source:**
  - CL 1.0.0, 2026-10-26: "findings reach a question".
  - hand.py:203–204: "findings that bear on a question without testing a hypothesis address it
    directly".
  - README: the prototype's risk-preferences Question "is a finding here".
- **Shows in the hand graph as:** F7 (f_risk) and F13 (f_network) address Q1 and Q2.

**3.3 — Word findings at the paper's own specificity.**
- **Kind:** replacement.
- **Instruction:** "Write a finding's `text` at the specificity of the paper's own statement of it:
  name the region, the signal or measure, and the comparison, and keep the point the authors make.
  Where the abstract or a Results topic sentence states the finding, stay close to that sentence. Do
  not shorten a finding to a bare result, and put no statistics in it."
- **Replaces:** community rule 2's "'text' is a concise, self-contained statement", as applied to
  findings.
- **Source:**
  - Z 2026-10-26T11:02: "the reworded are sometimes shorter and somewhat less useful (inferior) cm[p]to
    the originals".
  - Z 2026-10-16T16:09, on the model finding: "this isn't clear".
  - C 2026-10-26T11:02: "Keep each finding's text at eLife's level of specificity, restoring region
    names, signal type and the comparison."
- **Shows in the hand graph as:** F8 (f_insula), "…increased BOLD signal in the left anterior insula".
- **Caveat:** the "originals" were the prototype's wording, not the paper's. See Part 3, item 11.

**3.4 — An after-the-fact reading is its own Claim.**
- **Kind:** addition.
- **Instruction:** "When the authors offer an interpretation of a finding after the fact and state it
  in a sentence of its own ('suggesting that…'), emit it as a separate Claim with no subtype. The
  finding supports it, and it supports the hypothesis it bears on. An interpretation the authors set
  out to test is the Hypothesis, not a separate Claim. Interpretations not stated as claims go in
  `notes`."
- **Replaces:** nothing.
- **Source:**
  - C 2026-10-26T11:02: "Keep the interpretive clause as its own node rather than deleting it."
  - C 2026-10-26T11:09: the interpretation "became a plain Claim rather than a hypothesis, because the
    authors offer it after the fact".
  - README: "interpretations stay in summaries unless the authors state them as claims".
  - CL 1.0.0: "the IFG reading becomes its own claim".
- **Shows in the hand graph as:** F10 (c_ifg), supported by F9. The `notes` of F1 hold its reading.

**3.5 — Keep a specificity null as a finding.**
- **Kind:** addition.
- **Instruction:** "A null result that shows the effect is absent where the hypothesis predicts none is
  a finding that supports the hypothesis. Keep it."
- **Replaces:** nothing. This extends community rule 10, and variant-1 rule 11 has the same idea.
- **Source:**
  - C 2026-10-07T19:53, under "Specificity": "`supports` the hypothesis. Guilt predicts an effect only
    after bad outcomes".
  - Variant-1 rule 11.
- **Shows in the hand graph as:** F6 (f_null_good) → H1.

### 4. Alternatives

**4.1 — Emit the rivals the paper itself argues about.**
- **Kind:** addition.
- **Instruction:** "Emit as a Claim with `subtype: Alternative` every rival explanation that the paper
  itself raises and argues against, builds an analysis to exclude, or concedes it cannot exclude. You
  must be able to point to the text where the paper does this. You may also propose a rival the paper
  does not state, if it is implicit in the design or results and you can say why it is live: mark it
  `origin: reasoned` (paper-stated rivals are `origin: paper`), anchor the design feature or result
  that leaves room for it, and for each `opposes` or `supports` edge state why that evidence bears on
  it, since no sentence of the authors' does."
- **Decision:** D1 (provisional): reasoned alternatives admitted, marked by origin.
- **Replaces:** nothing. The community prompt has no alternatives.
- **Source:** Z meeting:
  - "there's almost three levels … the alternatives that should have been considered, but never were.
    … considered and dropped … actually in the paper and argued about";
  - "we can point to text in the paper where the authors say this experiment rules out or argues
    against this alternative";
  - "the goal would be to pick up ones that are not … latent alternatives".
- **Shows in the hand graph as:** A1 (a_own).

**4.2 — State each rival as its proponent would.**
- **Kind:** addition.
- **Instruction:** "State an Alternative as its proponent would: a positive assertion of the rival
  account, not the authors' refutation of it, and not a bare negation of the finding ('the effect is
  not X')."
- **Replaces:** nothing.
- **Source:**
  - hand.py:209: "ALTERNATIVES … — stated as their proponent would".
  - C 2026-10-26T11:16: "written as a positive assertion in its own right, not as a negation".
  - `alternatives_pass.txt`.
- **Shows in the hand graph as:** A4 (a_inequality).

**4.3 — Place a rival under the question it competes for.**
- **Kind:** addition.
- **Instruction:** "An Alternative `addresses` the same Question as the hypothesis it rivals. Place it
  under the Question whose answer it competes for, not under the Question where the evidence against it
  happens to come from."
- **Replaces:** nothing.
- **Source:**
  - C 2026-10-07T19:36: "an alternative is a rival answer to the same question".
  - Z 2026-10-16T16:09: the empathy alternative "doesn't belong under study 2".
  - C 2026-10-16T16:10: it is detached from Q2 and kept under Q1, "with the signature evidence still
    opposing it".
- **Shows in the hand graph as:** A5 (a_emotion) under Q1, opposed by E38, a brain result.

**4.4 — Read four places for rivals.**
- **Kind:** addition, adopted from prior art.
- **Instruction:** Variant-1 rule 8's list of where to look:
  - eliminating sentences ("whether or not", "regardless of", "did not depend on");
  - the competing models the paper compares, where each losing model is an alternative;
  - the stated rationale for a control analysis or condition;
  - the Discussion's limitations and "we cannot exclude", including limitations the authors raise and
    then answer.
- **Replaces:** nothing.
- **Source:**
  - Variant-1 rule 8 and `alternatives_pass.txt`.
  - Each kind is in the hand graph: A1 (eliminating), A4 (model comparison), A3 (control rationale),
    A5 and A6 (Discussion).
  - C 2026-10-26T11:16: "usually in the Results where a control analysis is introduced or in the
    Discussion where a limitation is answered".
- **Shows in the hand graph as:** A4, A6.

**4.5 — Draw evidence for and against; never grade a rival as eliminated.**
- **Kind:** addition.
- **Instruction:**
  - "Draw `opposes` from each Evidence (or Claim) that the paper uses against an Alternative."
  - "Where the paper reports a result that favours an Alternative, draw `supports` from it as well,
    even if the authors discount it."
  - "Keep an Alternative that nothing opposes; it is open."
  - "Do not grade alternatives as 'ruled out'. The edges say what argues against them."
- **Replaces:** nothing.
- **Source:**
  - C 2026-10-26T11:16: "Evidence can also support an alternative, and the builder keeps that honest
    … An alternative that nothing opposes is shown as 'left open'."
  - Z 2026-10-27T10:24: "'ruled out' is unduly categorical".
  - C 2026-10-27T10:25 (jsonl): the label became "argued against by".
- **Shows in the hand graph as:** A3 (a_risk). E5 and E10 support it; E6–E9 and E11 oppose it.

**4.6 — A threat to validity is not an alternative.**
- **Kind:** addition.
- **Instruction:** "A threat to validity, that a measurement or analysis did not work, is not an
  Alternative. Do not invent a claim such as 'the analysis is invalid' for a check to oppose. The
  check is Evidence that supports the finding it defends (see 5.2)."
- **Replaces:** nothing.
- **Source:**
  - C 2026-10-07T19:41: three earlier "alternatives" were "threats to validity put into claim form"
    that "the authors never proposed".
  - Z 2026-10-07T19:51: "Would it be valid and read correctly if checks are evidence that support the
    claims?"
  - Variant-1: "DISTINGUISH AN ALTERNATIVE FROM A CHECK".
- **Shows in the hand graph as:** K8 (e_vs_model) supports F12. There is no "GLM invalid" claim.

**4.7 — An asserted effect is a finding, not a rival.**
- **Kind:** addition.
- **Instruction:** "An effect the paper asserts as a result in its own right is a finding, even if it
  could compete with the hypothesis. Do not also make it an Alternative."
- **Replaces:** nothing.
- **Source:**
  - C 2026-10-16T15:50: "Agency aversion is **not** an alternative here: the paper asserts it as a
    separate finding".
  - Zach did not object. Contrast C 2026-10-07T19:41, which counted it among the "real competing
    explanations".
- **Shows in the hand graph as:** F5 (f_agency).

### 5. Checks

**5.1 — Mark checks.**
- **Kind:** addition.
- **Instruction:** "Mark as `subtype: Check` any Evidence whose job is to show that the test could tell
  you something: a manipulation check, a positive control, an assumption test, a model-selection or
  parameter-recovery step, or the convergence of two measures. The test: if it had failed, the right
  conclusion would be 'this test is void', not 'the hypothesis is false'."
- **Replaces:** nothing.
- **Source:**
  - Z meeting: "it's like a check … it shows that your tool measures correctly … it isn't really
    directly bearing on the hypothesis, but it is in the means of support. So I think maybe that
    deserves its own type".
  - Z 2026-10-16T15:40: "yes, give them a subclass".
  - C 2026-10-07T19:53: "A check bears on whether the test could tell you anything."
  - hand.py:233: "Check marks a result that defends rather than argues".
- **Shows in the hand graph as:** K7 (e_vs_risky), K3 (e_rho_gainloss).

**5.2 — Attach a check to the finding it protects.**
- **Kind:** addition.
- **Instruction:** "A Check `supports` the finding whose credibility it underwrites. It never supports
  a hypothesis directly, never addresses a Question, and never opposes an invented rival."
- **Replaces:** nothing.
- **Source:**
  - Z 2026-10-07T19:51, quoted under 4.6.
  - C 2026-10-26T11:12: "`supports` the finding whose credibility it underwrites … Checks are not
    claims; they never address a Question".
- **Shows in the hand graph as:** K5 (e_recovery) → F2, and K8 → F12.

**5.3 — An eliminating result is not a check.**
- **Kind:** addition.
- **Instruction:** "A result that argues against an Alternative is ordinary Evidence with an `opposes`
  edge, not a Check."
- **Replaces:** nothing.
- **Source:**
  - C 2026-10-26T11:12: "A Check is not an opposing result … The eliminative work is done by edges".
  - C 2026-10-07T19:53: "control" had covered four different jobs.
- **Shows in the hand graph as:** E8 (e_premium_s1) opposes A3.

### 6. Evidence and grain

**6.1 — One node per study's observation; no duplicates.**
- **Kind:** change of grain.
- **Instruction:** "An Evidence node is one study's observation: one reported result (a statistic or a
  stated outcome) from one study, grounded in that Study. Never put two studies' results in one node;
  when one sentence reports both, emit one node per study, each anchored to its own part of the
  sentence. Never emit the same result twice: a result shown in several panels or tables is one node
  that lists them all. One Evidence node may support or oppose several claims; reuse it through edges,
  never by copying it. Findings are general claims, not one per study; a finding names a study only
  when the studies' results differ."
- **Decision:** D2.
- **Replaces:** community rule 4, "one specific observation per node". This sets what one observation
  is.
- **Source:**
  - hand.py:233: "one node per study and panel/statistic".
  - Z meeting: "account for every statistical statement and every figure panel".
  - Z meeting: the same analysis on both studies "ends up saying study one and two support".
  - Variant-1 rule 4.
- **Shows in the hand graph as:** E23 and E24 (e_guilt_s1/_s2). The graph is not consistent; see
  Part 3, item 2.

**6.2 — Every Evidence names its study and its panel.**
- **Kind:** addition.
- **Instruction:** "Every Evidence node names its `study` and its `panel`: the figure panel, table, or,
  when it cites neither, the section it is reported in."
- **Replaces:** nothing. The OUTPUT object gains `study` and `panel` on Evidence.
- **Source:**
  - hand.py:8: "every Evidence names its study and its figure panel or table".
  - Z 2026-10-16T15:35: "claims that approximately or exactly map to figure panels".
  - Z 2026-10-16T16:09: "I don't see the figure panels links to actual panels."
- **Shows in the hand graph as:** E23 (Figure 3D) and K5 (panel "Supplementary Materials").

**6.3 — Every Evidence lands under a claim.**
- **Kind:** addition.
- **Instruction:** "Every Evidence node supports or opposes at least one Claim. A result that bears on
  nothing is either attached to the finding it belongs to or left out."
- **Replaces:** nothing. This tightens community rule 7.
- **Source:**
  - Z meeting: "look top down … and then look bottom up … and try to get them to match".
  - C 2026-10-07T19:41: the "loose ends" that "link to no claim".
- **Shows in the hand graph as:** E34 (e_sts_sessions) → F12.

### 7. Cited works

**7.1 — Cited findings as Cited evidence, without a Study.**
- **Kind:** replacement.
- **Instruction:**
  - "For each finding from another publication that this paper's argument leans on, emit:
    - a SourceDocument for that work, with its reference-list entry and its DOI;
    - one Evidence with `subtype: Cited`, whose `sourceDocument` is that work and whose text states the
      finding as this paper states it;
    - a `supports` or `opposes` edge from that Evidence to the claim it bears on."
  - "Do not mint a Study for a cited work."
  - "Leaning on a work means the argument uses its finding: a method adopted from it, a result this
    paper's result is read against, the paradigm that motivates a hypothesis, or an external yardstick.
    Background citations are not cited work."
- **Replaces:** community rule 6, "A study the paper merely cites is described by the CITED work — emit
  that cited work as its own 'SourceDocument' … and draw describesActivity from it".
- **Source:**
  - Z meeting raises cited claims. Z 2026-10-16T15:40: "yes, cited works".
  - Z 2026-10-26T10:12: "each citation (rutledge, edelson, yu) generated a source document, study and
    evidence". Z 2026-10-26T10:41: "collapse the citations".
  - Z 2026-10-27T10:44: cited work "should be differentiated more from this study or removed. Is there
    a sub-type to use?"
  - Z 2026-10-27T10:54: "The citation needs to have a properly formated bibliography entry and DOI,
    link."
  - hand.py:119–121. C 2026-10-16T15:36, item 8: "the four cited works the argument actually leans
    on".
- **Shows in the hand graph as:** C1 with E1 (rutledge) → F4, and C3 with E3 (yu2014) → H2.

### 8. Requests

**8.1 — A request may target an alternative.**
- **Kind:** addition (small).
- **Instruction:** "A Request's `request_target` may be an Alternative when the requested work would
  settle it."
- **Replaces:** nothing. Community rule 8 is otherwise kept.
- **Source:** no instruction is recorded; this is my inference from the builder.
  - hand.py:347–363: R1 targets A5, and R4 targets A6.
  - C 2026-10-16T15:36, item 7, says only that the prototype's requests "were liked".
- **Shows in the hand graph as:** R1 (r_emotions) → A5.

### 9. Studies and protocols

**9.1 — A Study is an experiment, not an analysis.**
- **Kind:** change of grain.
- **Instruction:** "A Study is an experiment: a sample of participants run through a design. The
  analyses applied to its data are Protocols the Study `follows`. Do not make a Study of each analysis.
  Anchor a Study to the sentence that names its sample."
- **Replaces:** community rule 6's "one study per distinct investigation/experiment/analysis". It also
  reverses variant-1's "An analysis of an experiment's data is a Study in its own right".
- **Source:**
  - Z meeting: "is a study an experiment or is a study an analysis of an experiment? … so far it feels
    like the two seems fine".
  - C 2026-10-16T15:50: "Two studies, not eight analyses, as you and Lina agreed; the analyses are
    Protocols the Study `follows`."
- **Shows in the hand graph as:** S1 and S2. P6 (p_models) is followed by both.

**9.2 — Design facts go on the Study.**
- **Kind:** addition.
- **Instruction:** "Design facts (sample, sessions, setting) go in the Study's description. They are
  never Claims."
- **Replaces:** nothing. Community rule 6 already keeps methods out of claims; this does the same for
  design.
- **Source:**
  - Z 2026-10-07T19:51: "We seem to be using claims for every object."
  - C 2026-10-07T19:53: scope items "are design facts … and belong on a Study".
- **Shows in the hand graph as:** S2's description.

**9.3 — A Protocol's text is the procedure; its description summarises it.**
- **Kind:** kept from the community prompt, with a summary added.
- **Instruction:** "A Protocol's `text` is the procedure as the paper specifies it: the operations,
  inputs, parameters and comparisons, never the method's name alone. Its `description` is a plain
  summary of what the procedure is for, in one or two sentences."
- **Replaces:** nothing. Community rule 3 is kept, and the hand graph's practice of naming protocols
  is not followed.
- **Source:** D3, which rules on Part 3, item 10.
- **Shows in the hand graph as:** P6, whose current description holds the procedure that would
  become its text.
- **Decision:** D3.

### 10. Summaries and wording

**10.1 — `description` is a plain summary.**
- **Kind:** replacement.
- **Instruction:** "`description` is a plain-language summary for a reader outside the field: one or
  two sentences that can be read alone, with no statistics and no editorial remarks. Labels such as
  'rival to…', 'check', 'argued against', 'weak result' or 'a limitation' do not belong in it."
- **Replaces:** community rule 2, "'description' carries fuller context/reasoning; include it when the
  paper gives it", and rule 9's "omit description when you have nothing real to put there".
- **Source:**
  - Z 2026-10-26T09:46, relaying Paul's email: "whether you'd be able to add summaries to the claims and
    questions too".
  - Z 2026-10-26T09:50, item 5: "Can be 1 or 2 sentences. No editorial remarks". This answers C
    2026-10-26T09:46's question 5 (jsonl), "one sentence, no jargon".
  - hand.py:366–367: "one or two plain sentences, no editorial remarks (those go to `notes`)".
  - `mira_verify.py:26` encodes the editorial pattern.
- **Shows in the hand graph as:** A1's description against its `notes`.

**10.2 — Evidence: statistic in the text, plain summary in the description.**
- **Kind:** addition.
- **Instruction:** "For Evidence, `text` states the result with its statistic, and `description`
  states the same result in plain words without the statistic."
- **Replaces:** nothing. Community rule 4 governs `text` and is kept.
- **Source:**
  - Z 2026-10-27T10:01: "the plain evidence statements should be summaries without stats. Plus the info
    is duplicated."
  - Z 2026-10-27T09:31: "We should be able to drill down to the statistic and the figure panel".
- **Shows in the hand graph as:** E14 (e_lr_s1).

**10.3 — A `notes` field.**
- **Kind:** addition, to OUTPUT.
- **Instruction:** "Put editorial remarks, and the authors' interpretations they do not state as
  claims, in an optional `notes` field."
- **Replaces:** nothing.
- **Source:**
  - C 2026-10-26T09:46 (jsonl), question 5 default: "a separate `notes` field for the editorial
    remarks".
  - hand.py:366–367.
- **Shows in the hand graph as:** F1 (`notes`: the authors' name for the effect) and A3.

**10.4 — A summary carries its node's status.**
- **Kind:** addition.
- **Instruction:** "Write a Hypothesis's summary as a prediction ('should', 'would', 'was expected
  to') and an Alternative's as a possibility ('might', 'perhaps', 'could'), so that it cannot be
  mistaken for a result when read without its type. Vary the wording; the job is the status, not a
  fixed word."
- **Replaces:** nothing.
- **Source:** D5. The hand graph's practice, H1 and A1–A6.
- **Shows in the hand graph as:** H1, A1.
- **Decision:** D5.

**10.5 — Every node reads alone.**
- **Kind:** addition.
- **Instruction:** "Every node's text and summary must be readable on its own: name the study, the
  measure and the comparison it concerns. Never refer to another node implicitly: no 'the same', 'this
  effect', 'the cluster', or 'also' that leans on a neighbour."
- **Replaces:** strengthens community rule 2's "self-contained".
- **Source:** D5.
- **Shows in the hand graph as:** E24, whose summary "The same interaction held in the scanner study"
  breaks it.
- **Decision:** D5.

### 11. Anchors and coverage

**11.1 — A second anchor where the abstract states the finding.**
- **Kind:** addition.
- **Instruction:** "When the abstract states a finding, give the finding a second verbatim anchor there
  (`anchors`), as well as its anchor in the Results."
- **Replaces:** nothing. Community rule 12 gives one anchor per node.
- **Source:**
  - CL 1.0.0, 2026-10-27: "second anchors in the abstract for the six main findings".
  - Z 2026-10-27T11:38: "why is F10 the only claim in the abstract? is it not present in the text?"
- **Shows in the hand graph as:** F1 and F8 (EXTRA_ANCHORS, hand.py:195).

**11.2 — Account for every panel and every statistic.**
- **Kind:** addition. It partly replaces rule 10.
- **Instruction:** "Account for every figure panel, every table, and every sentence in the Results or
  Methods that reports a statistic or a stated outcome. Each must sit under at least one Evidence node.
  A design figure is accounted for by the Protocol it shows."
- **Replaces:** community rule 10, "Prefer a smaller, accurate graph over a large, speculative one", as
  far as Evidence is concerned. The discipline on Claims stays.
- **Source:**
  - Z meeting: "I wanted to account for every statistical statement and every figure panel. There's
    nothing like that in the current extraction that forces all of that to happen."
  - hand.py:8 and :497–516, the panel coverage table.
- **Shows in the hand graph as:** Figure 1 → P1. The hand graph meets the panel half but not the
  sentence half; see Part 3, item 3.

**11.3 — Anchor to the text readers will see.**
- **Kind:** addition, to the pipeline rather than the prompt.
- **Instruction:** "Anchors are taken from the text as the publisher serves it to readers."
- **Replaces:** nothing. Community rule 12 already requires verbatim anchors.
- **Source:**
  - C 2026-10-16T15:36, item 6: anchors "have to match the text eLife will dock them to".
  - Z 2026-10-16T15:40: "yes, the version elife pathways serves".
- **Shows in the hand graph as:** every anchor (`gadeke-v2.txt`).

---

## Part 2. Two readers

The design note splits the work between a top-down reader and a bottom-up reader that do not see each
other's output. The record supports this split directly. Zach's own account of his method was "top
down what the authors seem to be claiming and then … bottom up at what the data … seem to be and try to
get them to match" (Z meeting). The hand graph also bears the marks of both directions.
- **Top-down in origin:** the findings that carry abstract anchors (F1, F2, F4, F8, F9, F12), the
  hypotheses, and the alternatives. They are worded from the argument.
- **Bottom-up in origin:** the findings with no abstract statement (F3, F6, F11, F13, F14). They exist
  because a panel or a statistic needed a home, and F14 says so in its notes: "These regions define the
  regions of interest". *(This attribution is my inference from the anchors.)*

**Top-down reader.** Reads the abstract, the stated aims, the Results headings and the Discussion's
conclusions and concessions. Its instructions:
- 0.2;
- 1.1–1.4 (questions);
- 2.1–2.2 (hypotheses);
- 3.3 and 3.4 (finding wording and interpretations);
- 4.1–4.4, 4.6 and 4.7 (which alternatives exist, how to state them, where they sit);
- 7.1, the choice of which cited works the argument leans on;
- 8.1 (requests come from the Discussion);
- 11.1 (abstract anchors).

It writes the findings as claims at the grain the argument states them, and names, for each
alternative, the sentence where the paper argues against or concedes it. Its coverage target is every
sentence that carries the argument.

**Bottom-up reader.** Reads the Results, the Methods, the captions, the tables and the supplementary
text. Its instructions:
- 6.1–6.3 (one node per statistic per study, study and panel fields, nothing unattached);
- 5.1 and 5.3 (deciding that a result is a Check or an eliminating result: it judges the job of the
  measurement, not the claim it lands on);
- 9.1 and 9.2 (studies and protocols from Methods);
- 10.2 (statistic in the text, plain summary beside it);
- 11.2 (coverage);
- 11.3 (anchors).

It also proposes findings bottom-up, one per panel group (3.1), with the specificity null of 3.5 kept.
Its coverage target is every result-bearing sentence, whether or not it cites a panel. It should
produce an explicit list of such sentences, each mapped to an Evidence id, as its completeness record.

**Instructions for neither reader alone.**
- **3.2:** every finding reaches a question.
- **4.5:** the `opposes` and `supports` edges onto alternatives.
- **5.2:** a check's target finding.
- **The Cited evidence edges in 7.1.**

Each needs one side's claim and the other side's evidence. These are the reconciler's to draw, from
the top-down reader's eliminating sentence and the bottom-up reader's Evidence that shares its anchor
or its statistic.

**The reconciler checks:**
1. **Findings match.** Every top-down finding is matched by a bottom-up panel-group finding, or is
   supported by bottom-up Evidence. Every bottom-up finding either matches a top-down one or is kept as
   a finding that `addresses` a Question directly (3.2). The unmatched findings on either side are the
   report.
2. **Every Evidence lands.** Every Evidence reaches a Question through a finding (6.3, 3.2). Evidence
   that lands nowhere is reported, not dropped.
3. **No Evidence goes straight to a hypothesis.** No Evidence of this paper's touches a Hypothesis
   directly (2.2). The exception, if accepted, is Cited evidence; see Part 3, item 5.
4. **Every alternative is accounted for.** Each Alternative either has at least one `opposes` edge
   drawn from bottom-up Evidence the top-down reader cited, or is marked open. Each `opposes` edge
   carries the anchor of the sentence where the paper draws the inference: the stage spec's precision
   guard. This is the one point where the reconciler must quote the paper rather than pair records.
5. **Checks are attached.** Every Check supports exactly the finding the bottom-up reader says it
   protects, and no Alternative exists only to be opposed by a Check (4.6).
6. **Studies are split.** Evidence is split by study wherever the text gives per-study statistics, and
   each Evidence is grounded in the Study that produced it (6.1).
7. **Coverage is complete.** Every panel, table and result sentence on the bottom-up list is covered
   (11.2).
8. **Questions sit above hypotheses.** No Question restates a hypothesis, and no Alternative or Check
   has a Question of its own (1.1, 1.3).

---

## Part 3. Gaps and conflicts

**1. The builder's own comment contradicts the graph.**
- hand.py:34 heads the questions "one per hypothesis the paper commits to", which is variant-1 rule 5.
- The graph has two Questions for four Hypotheses, after Zach's 16:09 correction.
- The comment was never updated. A reader of the builder would recover the superseded rule. Change 1.2
  follows the correction, not the comment.

**2. Evidence is split by study for some results and pooled for others.** *Resolved by D2: one
node per study's observation, never pooled; the pooled nodes are errors.*
- **Split:** E21/E22, E23/E24, E12/E13, E14/E15.
- **Pooled:** E7 (ev × condition), E20 (own vs partner RPE weights), E25/E26 (the own-outcome split),
  E27 (the null after good outcomes), K3 (gain/loss ρ) and K4 (risk-measure convergence). Each reports
  both studies in one node, and each is grounded only in S1, although half of each result is Study 2's.
- This contradicts hand.py:233, change 6.1, variant-1 rule 4, and Zach's remark in the meeting.
- No instruction explains the split. *My inference:* a node was split exactly where the paper prints
  the two studies' statistics in separately quotable strings, so the rule actually followed was "one
  node per anchorable string". The S1-only grounding is an error under any rule.

**3. Coverage was panel-based, not sentence-based.**
- Zach asked for "every statistical statement and every figure panel". The builder checks only panels
  (hand.py:497–516).
- At least one result sentence is uncovered: the icebreaker questionnaire ("average ratings … were all
  above 8 … in both studies (Supplementary Table 7)").
- That sentence is a check Claude listed twice (C 2026-10-07T19:41; C 2026-10-16T15:36, item 9: "the
  icebreaker"). The graph has eight Checks and it is not among them, and Supplementary Table 7 is not in
  the panel list.
- This is the same failure the design note attributes to the runner: a result that cites no main
  figure panel goes missing. The sentence-level coverage target in 11.2 would have caught it.

**4. There are no edge anchors.**
- The hand graph has 162 edges and none carries an anchor.
- Community rule 12 asks for an edge anchor "when a single passage states the relationship". The stage
  spec makes an anchored inference sentence a hard requirement for `opposes`.
- So the hand graph does not meet the precision guard that the de novo pipeline is to be held to. The
  anchors of A1–A6 sometimes are the inference sentence (A1), and sometimes are only the result (A2).

**5. Cited evidence supports a hypothesis directly.**
- E3 (yu2014) supports H2. This contradicts "Evidence never touches a hypothesis directly"
  (C 2026-10-26T11:09).
- The stage spec ratifies it ("the paradigm behind the insula hypothesis (C3→E3→H2)"), but no
  instruction from Zach does.
- C 2026-10-27T10:45 (jsonl) says the cited nodes "are what grounds two alternatives and the
  signature-match finding". In the graph no Cited evidence touches an alternative, so the record and
  the graph disagree.

**6. A qualifying null is drawn as support.** *Open: see D4, a relation for results that limit
a claim.*
- E39 (e_grbs_indiv), the null "signature match did not track individual effects", is drawn as
  `supports` F15, with its qualifying role stated only in notes (hand.py:342).
- C 2026-10-07T19:53 classed exactly this result as "A null that weakens … `opposes` (or qualifies)".
- No instruction settles it. MIRA has no "qualifies"; the choice between `supports` and `opposes` is
  open.

**7. Three alternatives sit uneasily with Zach's "explicit only" criterion.** *Resolved
provisionally by D1: such alternatives are admitted as `origin: reasoned`.*
- **A2 (a_general):** "responsibility amplifies all partner outcomes". Its anchor is the null result
  sentence itself, which names no rival. C 2026-10-07T19:53 classified the same result as "specificity
  → supports the hypothesis", not as eliminating a rival. Under Zach's test ("point to text where the
  authors say this … argues against this alternative") A2 is constructed, not stated.
- **A6 (a_algorithm):** a limitation recast as a rival. C 2026-10-16T15:50 flagged it: "it could
  equally be called a limitation and dropped". `alternatives_pass.txt` excludes limitations "unless
  the authors say it could change the interpretation". The paper does answer it, which is presumably
  why it stayed; Zach never ruled on it.
- **A5 (a_emotion):** both conceded ("we cannot exclude") and opposed (by the signature match, which
  the authors call indirect). The graph cannot show that the opposition is weak
  (C 2026-10-26T11:16, "the graph does not grade that").

All three remain under adjudication ("Open: the texts of the alternatives", README).

**8. Agency aversion was reclassified on Claude's judgement alone.** On 7 October Claude listed agency
aversion as one of three "real competing explanations". On 16 October it became F5, a finding, because
"the paper asserts it". Change 4.7 rests on that one Claude turn.

**9. No alternative under the brain question.**
- The README leaves it open whether Q2 should carry alternatives, and C 2026-10-26T11:16 notes that "a
  rival reading of the insula result would be natural".
- The stage spec says to "ask for them and accept none". An instruction that asks for alternatives
  everywhere will, if it works, produce some under Q2 that the hand graph lacks.
- So for now the hand graph is not a fair reference on this point.

**10. Protocol text contradicts community rule 3.** *Resolved by D3: the procedure in `text`,
a summary in `description`.*
- Community rule 3 requires a Protocol's `text` to be "the PROCEDURE AS THE PAPER SPECIFIES IT … never
  the method's name alone".
- The hand graph's Protocol texts are names ("Five computational models of momentary happiness"), with
  the procedure in `description`.
- The prototype, produced under rule 3, has procedural texts (g20–g27). No recorded instruction asks
  for the hand graph's form.
- Under this phase's rule (the hand graph is the reference), the implicit prompt would have to replace
  rule 3. I have not written that change: no source supports it, and it reverses a deliberate
  community rule. This is Zach's call.

**11. Six findings carry wording from the July prototype, not from an instruction.**
- **Verbatim from the prototype:**
  - F1 = g3;
  - F2 = g6;
  - F7 = g8;
  - F8 = g4;
  - F12 = g7.
- **Partly from the prototype:**
  - F9 = g5's first clause plus the specifics from g5's description;
  - F10 = g5's interpretive clause, re-anchored to the Discussion sentence;
  - F1's notes.
- **R1–R5:** close paraphrases of prototype requests g29–g33.

None of the six findings' sentences occurs in the paper text. I checked the distinctive phrases
"consistent with interpersonal guilt", "associated with increased BOLD", "differentiated by
decision-maker", "specifically when they result", "tendency toward higher risk aversion" and "varies
with choice and condition" against `gadeke-v2.txt`: 0 hits each. Three consequences follow.
- **"Use the paper's sentence" does not reproduce them.** The stage spec's rule ("where the paper
  itself states the finding in one sentence … use that sentence verbatim") cannot produce these
  wordings. Change 3.3 asks only for their specificity, which is reachable. Their exact words are not.
- **The planned comparison cannot be run from the files present.** The design note proposes comparing
  the prototype with "our three Nemotron baseline runs" to separate eLife's edits from model output.
  All three Nemotron runs in `mira-baseline/` produced no graph: nine attempts, each a 300 s OpenRouter
  timeout (`nemotron-free.run1–3.meta.json`). The only model output to compare against is the Sonnet
  runs. One phrase, "tendency toward higher risk aversion", does recur in `sonnet-4.5.run2`, which
  suggests that phrase is model-reachable under the community prompt. Whether the upstream prompt
  changed between the July run and the 2026-08-11 commit is unchecked here.
- **The interpretation rule is applied unevenly.** Keeping the prototype's wording put an
  interpretive clause into F1 ("consistent with interpersonal guilt"), while F9's was split off into
  F10. C 2026-10-26T11:09 explains the asymmetry: the overlap with H1 was "accepted". But a model
  following 3.4 strictly would split F1 too.

**12. Some summary conventions have no recorded instruction.** *Resolved by D5: the register is
kept (10.4); "the same" and every other implicit reference are banned (10.5).*
- **Hypothesis summaries use "should"**: H1 "…should hurt more…".
- **Alternative summaries open with "Perhaps"**: A1–A6.
- **Second-study evidence summaries read "The same held in the scanner study"**: K2, E9, E13, E15,
  E17, E22, E24. This contradicts community rule 2's "self-contained" and Claude's own
  question 5, "read alone".

*My inference:* the first two are conventions worth keeping as instructions, and the third is a
shortcut that a reader landing on the node cannot follow. Zach has not ruled on any of them.

**13. Anchor practice differs from community rule 12, without an instruction.**
- **Length:** rule 12 asks for anchors of "about 8–15 words". The hand graph's anchors run from bare
  statistic strings ("Study 1: all LR ≥ 47.36, p < 0.0001") to 40-word sentences (H3).
- **Mismatched anchors:**
  - E18 and E19's anchors are crossed: each quotes one model's statistics for both studies, not one
    study's.
  - E17's anchor ("All models explained variations in happiness reasonably well") does not state the
    Study 2 result its text reports.
  - Q1's anchor is a sentence about the neural mechanisms being unknown, standing for a behavioural
    question.

*My inference:* anchors were chosen to be verbatim-findable first and apt second. An instruction should
say that an anchor must state what its node states.

**14. The hand graph contradicts the community prompt in these places**, apart from the deliberate
replacements in Part 1:
- the Claim definition (0.2);
- rule 5's question inference (1.1);
- rule 6's cited-work chain (7.1);
- rule 6's study grain (9.1);
- rule 10's preference for a smaller graph (11.2);
- rule 2's use of `description` (10.1);
- rule 3's protocol text (item 10 above);
- rule 12's anchor length and edge anchors (items 4 and 13);
- rule 7's restriction of Claim→Claim to links "the AUTHORS argue". Finding→hypothesis edges are drawn
  as a matter of structure, whether or not the paper argues the link (2.2).

**15. Zach's "10–20 claims" is ambiguous against the graph.** The hand graph has 15 findings (in range)
but 25 Claims counting hypotheses and alternatives. Zach also said "the range in actual claims was
maybe between 6 and 12" for extractor runs. Change 3.1 reads his figure as findings. *That reading is
mine.*

**16. Check attachment is under-determined.**
- K1 and K2, the value-sensitivity manipulation checks on choice, support F1, the happiness guilt
  effect.
- K7, the ventral-striatum positive control, supports F8 and F13.
- "The finding it defends" (5.2) does not settle which finding a general manipulation check protects
  when it underwrites several. The hand graph picked the headline finding of the relevant measure.
  *That description of what it did is my inference.*
