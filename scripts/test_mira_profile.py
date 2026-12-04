"""The MIRA profile's Turtle agrees with the code that emits it and with the graphs we delivered.

Our MIRA graphs declare four subclasses and their Discourse Graphs declarations inside every
file, and until #83 nothing stated them in one place. `schema/mira-profile.ttl` now does; this
keeps it honest in three directions:

- the subclass table in `mira_denovo.py` (`"subtypes": {...}`) and the Turtle name the same
  four subclasses under the same parents;
- every relation the Turtle defines is in `mira_verify.LEGAL`, with a domain and range the
  verifier accepts (MIRA's `Argument` covers Evidence and Claim);
- given a graph root in `MIRA_PROFILE_GRAPH` (`make check GRAPH=<corpus>`), every delivered
  `runs/**/*.mira.jsonld` is expanded to RDF and must declare exactly what the Turtle defines:
  every IRI in our namespace, in any position, is a profile term; every profile term is declared
  in the graph; and each declaration says exactly what the Turtle says, every predicate compared
  except the provenance stamps. Given a root, finding no graph is a failure, not a skip.

The delivered-graph check compares expanded triples, not the JSON's strings: the first version
scanned compact `cg:` values only, so a `cg:` property key, a full IRI, a context alias or a
remapped prefix all passed unseen, and a corpus with no graphs counted as a pass. The second
compared only declarations present in the graph, on a fixed list of predicates, so a dropped
declaration or an extra statement passed; and it keyed off `CLAIM_GRAPHS_ROOT`, which a shell or
the Makefile's `CLAIM_GRAPHS=` may already set for other reasons (#84 reviews).

No network: the MIRA context comes from the corpus's vendored copy (`validate_mira.offline`).
Runs standalone or under pytest.
"""
from __future__ import annotations

import ast
import os
import re
import sys
import tempfile
from pathlib import Path

from rdflib import BNode, Graph, Literal, Namespace, URIRef
from rdflib.namespace import DCTERMS, OWL, RDF, RDFS

MACHINERY = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(MACHINERY / "scripts"))
from mira_verify import LEGAL  # noqa: E402

CG = "https://w3id.org/claim-graphs/schema#"
MIRA = Namespace("http://purl.org/mira-science/mira#")
DGB = Namespace("https://discoursegraphs.com/schema/dg_base#")
SIOC = Namespace("http://rdfs.org/sioc/ns#")
TTL = MACHINERY / "schema" / "mira-profile.ttl"


def profile() -> Graph:
    return Graph().parse(TTL, format="turtle")


def cg(local: str) -> URIRef:
    return URIRef(CG + local)


def local(iri) -> str:
    return str(iri)[len(CG):]


def denovo_subtypes() -> dict[str, str]:
    src = (MACHINERY / "scripts" / "mira_denovo.py").read_text(encoding="utf-8")
    m = re.search(r'"subtypes":\s*(\{[^}]*\})', src)
    assert m, "mira_denovo.py no longer carries a subtypes table"
    return ast.literal_eval(m.group(1))


def test_subclasses_match_denovo():
    g, subs = profile(), denovo_subtypes()
    declared = {local(s)[5:] for s in g.subjects(RDF.type, DGB.NodeSchema)
                if any((s, RDFS.subClassOf, cg(f"type/{p}")) in g for p in ("Claim", "Evidence"))}
    assert declared == set(subs), f"Turtle subclasses {sorted(declared)} != mira_denovo {sorted(subs)}"
    for sub, sup in subs.items():
        for parent in (cg(f"type/{sup}"), MIRA[sup]):
            assert (cg(f"type/{sub}"), RDFS.subClassOf, parent) in g, f"{sub} is not declared under {parent}"
        assert g.value(cg(f"type/{sub}"), RDFS.comment), f"{sub} has no definition"


def test_relations_are_legal():
    g = profile()
    covers = {"Argument": {"Evidence", "Claim"}}
    defs = list(g.subjects(RDF.type, DGB.RelationDef))
    assert defs, "no relation definitions"
    for d in defs:
        name = str(g.value(d, RDFS.label))
        assert name in LEGAL, f"{name} is not a relation mira_verify accepts"
        dom, rng = local(g.value(d, RDFS.domain))[5:], local(g.value(d, RDFS.range))[5:]
        ok_dom, ok_rng = LEGAL[name]
        assert covers.get(dom, {dom}) <= ok_dom, f"{name}: domain {dom} not in {ok_dom}"
        assert rng in ok_rng, f"{name}: range {rng} not in {ok_rng}"
        assert (d, RDFS.subClassOf, cg(f"rel/{name}")) in g, f"{name}/def does not refine rel/{name}"
        assert (cg(f"rel/{name}"), RDFS.subClassOf, MIRA[name]) in g, f"rel/{name} is not under mira:{name}"


STAMPS = {DCTERMS.creator, DCTERMS.created, DCTERMS.modified}


def term(g: Graph, o):
    """An object in comparable form: literals as text, a blank node as what it says."""
    if isinstance(o, BNode):
        return frozenset((p, term(g, v)) for p, v in g.predicate_objects(o))
    return str(o) if isinstance(o, Literal) else o


def signature(g: Graph, s: URIRef) -> set:
    """Everything a declaration says, but its provenance stamps. Two encodings are equated: the
    definition is rdfs:comment in the Turtle and dct:description → Item content in a graph, and
    `owl:Class` is stated only in the Turtle."""
    sig = set()
    for p, o in g.predicate_objects(s):
        if p in STAMPS or (p == RDF.type and o == OWL.Class):
            continue
        if p == RDFS.comment:
            sig.add(("definition", str(o)))
        elif p == DCTERMS.description:
            sig.add(("definition", str(g.value(o, SIOC.content))))
        else:
            sig.add((p, term(g, o)))
    return sig


def delivered() -> tuple[str | None, list[Path]]:
    root = os.environ.get("MIRA_PROFILE_GRAPH")
    return root, (sorted(Path(root).glob("runs/**/*.mira.jsonld")) if root else [])


def expanded(path: Path, root: str) -> Graph:
    os.environ["CLAIM_GRAPHS_ROOT"] = root  # validate_mira reads it at import, for the vendored context
    import validate_mira
    return Graph().parse(validate_mira.offline(str(path), tempfile.mkdtemp()), format="json-ld")


def test_delivered_graphs_match_the_profile():
    root, files = delivered()
    if root is None:
        print("skip: no graph root (make check GRAPH=<corpus>, or set MIRA_PROFILE_GRAPH)")
        return
    assert files, f"graph root {root} holds no runs/**/*.mira.jsonld to check"
    ttl = profile()
    defined = {s for s in ttl.subjects() if isinstance(s, URIRef) and str(s).startswith(CG) and str(s) != CG}
    for f in files:
        g = expanded(f, root)
        used = {t for triple in g for t in triple if isinstance(t, URIRef) and str(t).startswith(CG)}
        missing = used - defined
        assert not missing, f"{f.name} uses terms the profile does not define: {sorted(map(local, missing))}"
        # Every profile term declared, which also catches a remapped prefix (no term would be).
        undeclared = defined - set(g.subjects())
        assert not undeclared, f"{f.name} does not declare {sorted(map(local, undeclared))}"
        for s in defined:
            got, want = signature(g, s), signature(ttl, s)
            assert got == want, (f"{f.name}: {local(s)} differs from the profile —"
                                 f" graph only {sorted(map(str, got - want))}, profile only {sorted(map(str, want - got))}")


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print("ok", name)
