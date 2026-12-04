# The claim-graphs MIRA profile

**Version 1.0.0, 2026-12-04.** Machine-readable form: [`schema/mira-profile.ttl`](../../schema/mira-profile.ttl).
Checked by `scripts/test_mira_profile.py` in `make check`; `make check GRAPH=<corpus>` also checks
every delivered graph against it.

Our MIRA graphs are [MIRA](https://github.com/mira-science/schema) JSON-LD with one small
extension. MIRA has no way to say that a claim is the paper's hypothesis rather than its finding,
that a claim is a rival the paper argues against, that an observation defends a method rather
than deciding a question, or that a finding was taken from another paper. Our graphs need all
four, because they are what lets a reader see what a paper tested and what it ruled out. We add
them as subclasses of MIRA's own types, declared with the Discourse Graphs `NodeSchema` mechanism
MIRA imports, so that a tool that knows only MIRA still reads every node as an ordinary Claim or
Evidence. This document states what a delivered graph contains beyond MIRA's own definitions, and
why.

The first graph built to this profile is the hand-built Gädeke graph delivered to eLife (v1.1.1,
97 nodes, 162 edges; `runs/gadeke-2026-guilt-insula/mira-hand/` in the corpus).

## The four subclasses

| Term | Parent | Definition |
|---|---|---|
| `cg:type/Hypothesis` | `mira:Claim` | A claim the paper commits to and sets out to test — an untested claim, in the Discourse Graphs sense. |
| `cg:type/Alternative` | `mira:Claim` | A claim the paper raises in order to test or argue against, or leaves open: a rival explanation of a finding. |
| `cg:type/Check` | `mira:Evidence` | An observation whose job is to defend a finding or a method — a manipulation check, positive control, replication of a known effect, or assumption test — rather than to argue for or against a hypothesis. |
| `cg:type/Cited` | `mira:Evidence` | A finding this paper takes from another publication, as this paper states it; its `sourceDocument` is the cited work, not this paper. |

A node of a subclass carries three types, most specific first:
`"@type": ["cg:type/Hypothesis", "cg:type/Claim", "Claim"]`. A Claim with no subclass is a
*finding*: the proposition a group of evidence supports.

Why these. *Hypothesis* is the claim stated before the result ("we hypothesized", "may evoke");
keeping it apart from the finding is what lets the graph show a prediction and the result that
tested it. *Alternative* makes elimination visible: an `opposes` edge into an Alternative is a
result the paper used to rule a rival out. *Check* keeps manipulation checks and controls from
being read as evidence for the hypothesis they protect; a Check still `supports` the finding it
underwrites. *Cited* marks evidence whose source is another paper, so the reader can tell this
paper's results from the work it leans on. Neither MIRA nor the Discourse Graphs schemas MIRA
imports name any of the four.

## Per-graph declarations

Besides the four subclasses, each graph declares eight mirror types and fourteen relation
definitions in our namespace. They add no meaning: MIRA's own `mira.ttl` already makes its node
types `dgb:Node` subclasses (so they count as `NodeSchema`) and declares its relations as
`dgb:RelationDef` with domain and range. We repeat the pattern of MIRA's `sampleData.json`, where a
graph declares its own `NodeSchema` and relation definitions and points at those, and the profile
records them so the namespace is complete. They could be dropped in favour of MIRA's declarations
without changing what a graph says.

- **Mirror types**: `cg:type/Question`, `Claim`, `Evidence`, `Study`, `Protocol`,
  `SourceDocument`, `Request` (MIRA's seven node types) and `cg:type/Argument` (MIRA's `Argument`
  mixin, which our relation definitions use as the domain of `supports` and `opposes`). Each is
  `subClassOf` its `mira:` class.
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
  | `describesActivity` | SourceDocument | Study (MIRA: CreativeWork → Activity) |
  | `request_target` | Request | Claim |

  We add no relation of our own. Each edge is typed with both names,
  `"@type": ["cg:rel/opposes", "opposes"]`, and titled `[[E6]] -opposes-> [[A3]]`.

## Conventions

These use MIRA's own fields; what is ours is how we fill them.

- **Identifiers.** Nodes are `urn:claim-graphs:<paper-slug>:<build>:<id>`, where `<build>` names
  the method (`hand` for the hand-built graph); edges are `…:<build>:edge/<n>`. Source documents
  are their DOI URLs. The `<id>` is typed by its first letter: Q question, H hypothesis,
  F finding, A alternative, E evidence (cited evidence too), K check, R request, S study,
  P protocol. The working graph also gives source documents ids (C a cited work, D the paper);
  in the JSON-LD they become DOIs.
- **`title`** is the node's statement in the paper's own terms. For Evidence it states one result,
  with its statistic where the paper reports one.
- **`description`** is an `Item` (`text/plain`) holding a plain summary of one or two sentences,
  readable without the paper and free of editorial labels ("Rival…", "Manipulation check…"),
  followed by ` — Anchor: “…”`: a passage copied character for character from the version of the
  paper the graph was built against. MIRA has no slot for an anchor, so it rides in the
  description.
- **`sourceDocument`** on every Evidence node: the paper's DOI, or for Cited evidence the cited
  work's DOI.
- **`observationBase`** on Evidence from a figure: the figure's IIIF image URL, declared in the
  graph as a `prov:Entity`, since MIRA's range for `observationBase` is a prov Entity.
- **Provenance.** One `UserAccount` per graph version, `urn:claim-graphs:<graph>-v<version>`
  (for example `urn:claim-graphs:gadeke-mira-v1.1.1`), named as `creator` with
  `created`/`modified` stamps on every declaration and edge.
- **Context.** `["https://purl.org/mira-science/mira.jsonld", {…}]`, where the second object maps
  `cg`, `dgb`, `owl`, `prov` and `rdf`, and redefines MIRA's `onProperty` and `hasValue` terms as
  `@id`-typed so the relation restrictions read as IRIs. Use the PURL for MIRA's context, never the
  github.io copy (see `scripts/export_mira.py`).

## The working-graph form

Before it is MIRA JSON-LD, a graph is the working JSON the eLife prototype ingests
(`*.graph.json`). Both emitters write it: the hand builder (`gadeke_hand.py` in the corpus) and
the de novo pipeline (`scripts/mira_denovo.py`, stage 8). Its nodes carry `subtype` (one of the
four), and fields that the JSON-LD folds into MIRA's: `text` → `title`; `description` and
`anchor` → `description`; `figure.image` → `observationBase`; a source document's `doi` or `url`
→ its `@id`. The rest stay in the working graph only: `anchors`, `panel`, `study`, `notes`,
`key`, and a source document's bibliographic fields (`title`, `authors`, `year`, `journal`,
`volume`, `pages`). Today only the hand builder writes the JSON-LD; the de novo pipeline stops at the working
graph.

## Not part of this profile

The corpus exporter (`scripts/export_mira.py`) predates the profile and maps the old claim
vocabulary onto MIRA. It writes `cgx:epistemicStatus` with the values `mira:Hypothesis` and
`mira:Assumption`, which MIRA does not define, and mints relation definitions for relations MIRA
lacks. Those graphs are not built to this profile. The relation vocabulary in
[`claim-relations.ttl`](claim-relations.ttl) is likewise separate: it maps our older relations onto
CiTO.

## Toward MIRA

The profile is meant to shrink: MIRA asks platforms to inherit its schema and to propose
improvements upstream. What is general here — Alternative above all, a structured anchor in place
of the one packed into `description`, and perhaps Hypothesis and Check — belongs in MIRA, after
the vocabulary ruling (#77), which may express Hypothesis and Alternative through an attributed
belief rather than as node types. *Cited* may need no term, since Evidence whose `sourceDocument`
is another paper already says it. The namespace `https://w3id.org/claim-graphs/schema#` is not
registered, so its IRIs do not yet resolve.
