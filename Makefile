# Gates for the machinery. The corpus lives in its own repository; targets that need one say so.
#
# A checkout of a corpus is optional. Without it the suite runs and four prompt-contract tests
# skip, because the contract renders real claim pairs as its worked examples. With it, point
# CLAIM_GRAPHS_CORPUS_DIR at the corpus's claims/ directory and everything runs.
#
#   make check                                    # 110 tests, 4 skipped
#   make check CORPUS=path/to/corpus/claims   # 114 tests
#   make check CORPUS=path/to/corpus/claims GRAPH=path/to/corpus   # also checks delivered MIRA graphs

PYTHON ?= python3
CORPUS ?=
ifneq ($(CORPUS),)
export CLAIM_GRAPHS_CORPUS_DIR = $(CORPUS)
endif
GRAPH ?=

# The graph to work on, when it is not this checkout: CLAIM_GRAPHS=/path/to/graph make -C <here> ...
# Lets the runners reach a graph in another repository without exporting CLAIM_GRAPHS_ROOT by hand.
CLAIM_GRAPHS ?=
ifneq ($(CLAIM_GRAPHS),)
export CLAIM_GRAPHS_ROOT = $(CLAIM_GRAPHS)
endif

.PHONY: help check contract skill validate test

help:  ## Show this help
	@grep -hE '^[a-z][a-zA-Z0-9_-]*:.*?## ' $(MAKEFILE_LIST) \
	  | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-12s\033[0m %s\n", $$1, $$2}'

check:  ## Gates that are clean on main. A failure here is this change's fault.
	cd extract && $(PYTHON) -c "import claim_graphs.cli, claim_graphs.edges, claim_graphs.layers, claim_graphs.write, claim_graphs.sources"
	cd extract && $(PYTHON) tests/test_layer_contract.py
	cd extract && $(PYTHON) tests/test_sources.py
	cd extract && $(PYTHON) tests/test_pandoc_source.py
	# The flat-text branch of prepare(). No corpus here exercises it — every eLife paper is
	# JATS — which is how it sat broken for the life of the repository (#47).
	cd extract && $(PYTHON) tests/test_flat_text_path.py
	# A paper that is not IMRaD. No corpus here exercises that either: every eLife paper has a
	# Results section, and a review's body was dropped whole.
	cd extract && $(PYTHON) tests/test_non_imrad_sections.py
	# The bootstrap index a new paper needs is not evidence its claim tree ran.
	$(PYTHON) scripts/test_not_evidence.py
	cd extract && $(PYTHON) tests/test_claimset.py
	# What a claim approval is granted to. Every field wrongly in the hash voids real
	# judgements for a reason unrelated to them.
	cd extract && $(PYTHON) tests/test_claim_approval.py
	$(PYTHON) scripts/standards_report.py --check
	node js/test-claim-set.mjs
	cd extract && $(PYTHON) tests/test_prompt_contract.py
	cd extract && $(PYTHON) tests/test_profiles.py
	cd extract && $(PYTHON) tests/test_skill.py
	cd extract && $(PYTHON) tests/test_config_roots.py
	cd extract && $(PYTHON) tests/test_one_frontmatter_parser.py
	cd extract && $(PYTHON) tests/test_edge_scoring.py
	cd extract && $(PYTHON) tests/test_evaluate_precision_and_edges.py
	cd extract && $(PYTHON) tests/test_verdicts.py
	$(PYTHON) scripts/test_warrant.py
	# The modules derivation: the six steps on a synthetic paper, byte-stability, and the two
	# check_relations warnings the layer adds. Builds its own corpus, so it needs no CORPUS.
	$(PYTHON) scripts/test_modules.py
	# The canon toy study through every mechanical layer, and composed==induced. Copies the
	# study to a temp root, so it needs no CORPUS and modifies nothing.
	$(PYTHON) scripts/test_canon.py
	# Canon versioning and the page: the content digest, the ledger stamp, the concept approval,
	# and the committed page equals the rendered one. Standalone, temp graph, no corpus.
	$(PYTHON) scripts/test_canon_version.py
	# The canon: every entry complete, every vocabulary term owns an entry, the schema and method
	# closed sets track the canon, the committed page is the rendered one, and the contract and
	# skill surfaces render (folded in). Needs a corpus for the folded surface checks.
	$(PYTHON) scripts/canon.py --check
	$(PYTHON) scripts/test_pipeline_versions.py
	# No runner may derive a corpus path from its own location (#50).
	$(PYTHON) scripts/test_roots.py
	# An approval must name whoever granted it, or refuse to exist.
	$(PYTHON) scripts/test_promote_attribution.py
	$(PYTHON) scripts/test_agent_mode.py
	# A bare graph — one index, no corpus.yaml — reports empty rather than crashing (#70).
	$(PYTHON) scripts/test_empty_graph.py
	# The MIRA profile: Turtle, de novo subtypes and verifier grammar agree; with GRAPH, every
	# delivered *.mira.jsonld declares exactly what the profile defines (#83).
	$(if $(GRAPH),MIRA_PROFILE_GRAPH=$(GRAPH)) $(PYTHON) scripts/test_mira_profile.py

test:  ## The whole suite under pytest
	cd extract && $(PYTHON) -m pytest tests/ -q

contract:  ## Regenerate the prompt contract from vocabulary.py, relations.py and schema.py
	@test -n "$(CLAIM_GRAPHS_CORPUS_DIR)" || { echo "needs a corpus: make contract CORPUS=/path/to/claims"; exit 1; }
	cd extract && $(PYTHON) -m claim_graphs.cli contract --write

skill:  ## Regenerate the agent-facing skill from docs/skill/ and the declarations
	@test -n "$(CLAIM_GRAPHS_CORPUS_DIR)" || { echo "needs a corpus: make skill CORPUS=/path/to/claims"; exit 1; }
	cd extract && $(PYTHON) -m claim_graphs.cli skill --write

standards:  ## Regenerate the standards table from standards.yaml
	$(PYTHON) scripts/standards_report.py --write

validate:  ## SHACL-validate MIRA exports (needs pyshacl, and exports to validate)
	$(PYTHON) scripts/validate_mira.py
