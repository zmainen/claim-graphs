# The claim-graphs MIRA profile

**Version 1.0.0, 2026-12-04.** Machine-readable form: [`schema/mira-profile.ttl`](../../schema/mira-profile.ttl).
Checked by `scripts/test_mira_profile.py` (in `make check`).

Our MIRA graphs are [MIRA](https://github.com/mira-science/schema) JSON-LD and nothing else, with
one small extension. MIRA has no way to say that a claim is the paper's hypothesis rather than its
finding, that a claim is a rival the paper argues against, that an observation defends a method
rather than deciding a question, or that a finding was taken from another paper. Our graphs need
all four, because they are what lets a reader see what a paper tested and what it ruled out. We
add them as subclasses of MIRA's own types, declared with the Discourse Graphs `NodeSchema`
mechanism MIRA imports, so that a tool that knows only MIRA still reads every node as an ordinary
Claim or Evidence. This document states everything a delivered graph contains that MIRA itself
does not define, and why.

The first graph built to this profile is the hand-built Gädeke graph delivered to eLife (v1.1.1,
97 nodes, 162 edges; `runs/gadeke-2026-guilt-insula/mira-hand/` in the corpus).

## The four subclasses

| Term | Parent | Definition |
|---|---|---|
| `cg:type/Hypothesis` | `mira:Claim` | A claim the paper commits to and sets out to test — an untested claim, in the Discourse Graphs sense. |
| `cg:type/Alternative` | `mira:Claim` | A claim the paper raises in order to test or argue against, or leaves open: a rival explanation of a finding. |
| `cg:type/Check` | `mira:Evidence` | An observation whose job is to defend a finding or a method — a manipulation check, positive control, replication of a known effect, or assumption test — rather than to argue for or against a hypothesis. |
| `cg:type/Cited` | `mira:Evidence` | A finding this paper takes from another publication, as this paper states it; its `sourceDocument` is the cited work, not this paper. |

A node of a subclass carries all three types, most specific first:
`"@type": ["cg:type/Hypothesis", "cg:type/Claim", "Claim"]`. A Claim with no subclass is a
*finding*: the proposition a group of evidence supports.

Why these and not others. *Hypothesis* is the claim stated before the result ("we hypothesized",
"may evoke"); keeping it apart from the finding is what lets the graph show a prediction and the
result that tested it. *Alternative* is the only one with no name anywhere upstream; it is what
makes elimination visible, since an `opposes` edge into an Alternative is a result the paper used
to rule a rival out. *Check* keeps manipulation checks and controls from being read as evidence
for the hypothesis they protect; a Check still `supports` the finding it underwrites. *Cited* marks
evidence whose source is another paper, so the reader can tell this paper's results from the work
it leans on.

## Scaffolding the Discourse Graphs mechanism requires

MIRA imports the Discourse Graphs base, in which a relation definition's domain and range must be
`NodeSchema` nodes. A graph therefore declares its own `NodeSchema` for each MIRA type, and
abstract and concrete definitions for each relation it uses. None of these adds meaning; they
would disappear if MIRA shipped the declarations itself.

- **Mirror types**, one per MIRA node type: `cg:type/Question`, `Claim`, `Evidence`, `Study`,
  `Protocol`, `SourceDocument`, `Request`, `Argument`, each `subClassOf` its `mira:` type.
- **Relation definitions**, for the seven MIRA relations our graphs use. For each, an
  `AbstractRelationDef` `cg:rel/<name>` (a subclass of `mira:<name>`, restricted to its predicate)
  and a `RelationDef` `cg:rel/<name>/def` with domain and range:

  | Relation | Domain | Range |
  |---|---|---|
  | `addresses` | Claim | Question |
  | `supports` | Argument (Evidence or Claim) | Claim |
  | `opposes` | Argument (Evidence or Claim) | Claim |
  | `grounds` | Study | Evidence |
  | `follows` | Study | Protocol |
  | `describesActivity` | SourceDocument | Study |
  | `request_target` | Request | Claim |

  We add no relation of our own. Each edge is typed with both its `cg:rel` and its MIRA name:
  `"@type": ["cg:rel/opposes", "opposes"]`.

## Conventions

These use MIRA's own fields; what is ours is how we fill them.

- **Identifiers.** Nodes are `urn:claim-graphs:<paper-slug>:<build>:<id>`, edges
  `…:<build>:edge/<n>`; a source document is its DOI URL. The `<id>` is typed by its first
  letter: Q question, H hypothesis, F finding, A alternative, E evidence (cited evidence too),
  K check, C cited work, R request, S study, P protocol, D the paper itself.
- **`title`** is the node's statement in the paper's own terms. For Evidence it states one result
  with its statistic.
- **`description`** is an `Item` (`text/plain`) holding a plain summary of one or two sentences,
  readable without the paper, with no numbers and no editorial labels ("Rival…", "Manipulation
  check…"), followed by ` — Anchor: “…”`: a passage copied character for character from the
  version of the paper the graph was built against. MIRA has no slot for an anchor, so it rides in
  the description; see *Toward MIRA* below.
- **`sourceDocument`** on every Evidence node: the paper's DOI, or for Cited evidence the cited
  work's DOI.
- **`observationBase`** on Evidence from a figure: the figure's IIIF image URL, declared in the
  graph as a `prov:Entity`, since MIRA's range for `observationBase` is a `prov:Entity`.
- **Provenance.** A `UserAccount` per build version (`urn:claim-graphs:<build>`), named as
  `creator` with `created`/`modified` stamps on every declaration and edge.
- **Context.** `["https://purl.org/mira-science/mira.jsonld", {"cg": "https://w3id.org/claim-graphs/schema#", …}]`.
  Use the PURL for MIRA's context, never the github.io copy (see `scripts/export_mira.py`).

## The working-graph form

Before it is MIRA JSON-LD, a graph is the working JSON the eLife prototype ingests
(`*.graph.json`). Both emitters write it: the hand builder (`gadeke_hand.py` in the corpus) and
the de novo pipeline (`scripts/mira_denovo.py`, stage 8). Its nodes carry `subtype` (one of the
four), and fields that the JSON-LD folds into MIRA's: `text` → `title`; `description` and
`anchor` → `description`; `figure.image` → `observationBase`. Fields with no JSON-LD counterpart
(`anchors`, `panel`, `study`, `notes`, `key`) stay in the working graph only. Today only the hand
builder writes the JSON-LD; the de novo pipeline stops at the working graph.

## Not part of this profile

The corpus exporter (`scripts/export_mira.py`) predates the profile and maps the old claim
vocabulary onto MIRA. It writes `cgx:epistemicStatus` with the values `mira:Hypothesis` and
`mira:Assumption`, which MIRA does not define, and mints relation definitions for relations MIRA
lacks. Those graphs are not built to this profile. The relation vocabulary in
[`claim-relations.ttl`](claim-relations.ttl) is likewise separate: it maps our older relations onto
CiTO.

## Toward MIRA

The profile is meant to shrink. MIRA's README invites platforms to inherit the common schema and
to propose improvements by pull request, and the right home for what is general here is MIRA
itself. Candidates, in order of how clearly they belong upstream:

1. **Alternative.** No vocabulary upstream names a rival explanation, and without it a graph
   cannot show what a paper ruled out.
2. **A structured anchor** (a verbatim quote, and where it is from) on every node. Today it is
   packed into `description`, where no tool can find it.
3. **Hypothesis.** Discourse Graphs has it; MIRA does not.
4. **Check.** Possibly better expressed as a role of an `supports` edge than as a node type.

*Cited* may not need a term: Evidence whose `sourceDocument` is another paper already says it. The
scaffolding goes away by itself once MIRA declares the terms. A proposal waits on the vocabulary
ruling (#77), which may express Hypothesis and Alternative through an attributed belief
predicate rather than as node types.

The namespace `https://w3id.org/claim-graphs/schema#` is not registered, so its IRIs do not yet
resolve; registering it, or replacing it with MIRA's terms, is part of that step.
