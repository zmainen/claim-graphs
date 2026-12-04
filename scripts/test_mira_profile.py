"""The MIRA profile's Turtle agrees with the code that emits it and with the graphs we delivered.

Our MIRA graphs declare four subclasses and their Discourse Graphs scaffolding inside every
file, and until #83 nothing stated them in one place. `schema/mira-profile.ttl` now does; this
keeps it honest in three directions:

- the subclass table in `mira_denovo.py` (`"subtypes": {...}`) and the Turtle name the same
  four subclasses under the same parents;
- every relation the Turtle defines is in `mira_verify.LEGAL`, with a domain and range the
  verifier accepts (MIRA's `Argument` covers Evidence and Claim);
- with a corpus (`CLAIM_GRAPHS_ROOT`), every `cg:` IRI a delivered `*.mira.jsonld` uses is
  defined in the Turtle, and its subclasses carry the Turtle's parents and definitions word
  for word.

No network. Runs standalone or under pytest; the corpus part skips without a corpus.
"""
from __future__ import annotations

import ast
import json
import os
import re
import sys
from pathlib import Path

from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import RDF, RDFS

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from mira_verify import LEGAL  # noqa: E402

CG = "https://w3id.org/claim-graphs/schema#"
MIRA = Namespace("http://purl.org/mira-science/mira#")
DGB = Namespace("https://discoursegraphs.com/schema/dg_base#")
TTL = ROOT / "schema" / "mira-profile.ttl"


def profile() -> Graph:
    return Graph().parse(TTL, format="turtle")


def cg(local: str) -> URIRef:
    return URIRef(CG + local)


def denovo_subtypes() -> dict[str, str]:
    src = (ROOT / "scripts" / "mira_denovo.py").read_text(encoding="utf-8")
    m = re.search(r'"subtypes":\s*(\{[^}]*\})', src)
    assert m, "mira_denovo.py no longer carries a subtypes table"
    return ast.literal_eval(m.group(1))


def test_subclasses_match_denovo():
    g, subs = profile(), denovo_subtypes()
    declared = {str(s)[len(CG) + 5:] for s in g.subjects(RDF.type, DGB.NodeSchema)
                if (s, RDFS.subClassOf, URIRef(CG + "type/" + "Claim")) in g
                or (s, RDFS.subClassOf, URIRef(CG + "type/" + "Evidence")) in g}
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
        dom = str(g.value(d, RDFS.domain))[len(CG) + 5:]
        rng = str(g.value(d, RDFS.range))[len(CG) + 5:]
        ok_dom, ok_rng = LEGAL[name]
        assert covers.get(dom, {dom}) <= ok_dom, f"{name}: domain {dom} not in {ok_dom}"
        assert rng in ok_rng, f"{name}: range {rng} not in {ok_rng}"
        assert (d, RDFS.subClassOf, cg(f"rel/{name}")) in g, f"{name}/def does not refine rel/{name}"
        assert (cg(f"rel/{name}"), RDFS.subClassOf, MIRA[name]) in g, f"rel/{name} is not under mira:{name}"


def cg_iris(o, out: set[str]) -> set[str]:
    """Every `cg:` compact IRI used in a JSON-LD value, wherever it sits."""
    if isinstance(o, dict):
        for v in o.values():
            cg_iris(v, out)
    elif isinstance(o, list):
        for v in o:
            cg_iris(v, out)
    elif isinstance(o, str) and o.startswith("cg:"):
        out.add(o[3:])
    return out


def delivered() -> list[Path]:
    """`make check CORPUS=…/claims` exports CLAIM_GRAPHS_CORPUS_DIR, not the root; take either."""
    claims = os.environ.get("CLAIM_GRAPHS_CORPUS_DIR")
    root = os.environ.get("CLAIM_GRAPHS_ROOT") or (str(Path(claims).parent) if claims else None)
    return sorted(Path(root).glob("runs/*/mira-hand/*.mira.jsonld")) if root else []


def test_delivered_graphs_use_only_defined_terms():
    files = delivered()
    if not files:
        print("skip: no delivered graphs (make check CORPUS=…/claims, or set CLAIM_GRAPHS_ROOT)")
        return
    g = profile()
    defined = {str(s)[len(CG):] for s in g.subjects() if str(s).startswith(CG) and str(s) != CG}
    for f in files:
        doc = json.loads(f.read_text(encoding="utf-8"))
        used = cg_iris(doc["@graph"], set())
        missing = used - defined
        assert not missing, f"{f.name} uses cg: terms the profile does not define: {sorted(missing)}"
        for n in doc["@graph"]:
            if n.get("@type") == "NodeSchema" and n["@id"].startswith("cg:type/"):
                s = cg(n["@id"][3:])
                for parent in n.get("subClassOf", []):
                    p = cg(parent[3:]) if parent.startswith("cg:") else MIRA[parent.split(":", 1)[1]]
                    assert (s, RDFS.subClassOf, p) in g, f"{f.name}: {n['@id']} under {parent}, not in the profile"
                text = (n.get("description") or {}).get("content")
                if text:
                    assert g.value(s, RDFS.comment) == Literal(text), f"{f.name}: {n['@id']} definition drifted from the profile"


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print("ok", name)
