"""Check Turtle output in a temporary directory, with optional RDF round trips."""

import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.linked_data import write_linked_data

try:
    from rdflib import Graph, Literal, Namespace, URIRef
    from rdflib.namespace import DCTERMS, FOAF, RDF, RDFS, SKOS, XSD
except ImportError:
    Graph = None


class LinkedDataTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.dataset = json.loads((ROOT / "data/papers.json").read_bytes())
        self.path = self.root / "exports/papers.ttl"

    def test_catalog_links_and_reproducibility(self):
        write_linked_data(self.root, self.dataset)
        text = self.path.read_text(encoding="utf-8")
        self.assertEqual(text.count(" a bibo:Article"), self.dataset["count"])
        self.assertEqual(text.count("    bibo:doi "), self.dataset["stats"]["with_doi"])
        for paper in self.dataset["papers"]:
            key = paper["citekey"]
            self.assertIn(f'<{paper["page_url"]}#article> a bibo:Article', text)
            self.assertIn(f'dcterms:identifier "{key}"', text)
            self.assertIn(f'rdfs:seeAlso <{self.dataset["site_url"]}/papers/{key}.bib>', text)
        for topic in self.dataset["topics"]:
            self.assertIn(f'foaf:page <{topic["site_url"]}>', text)
        write_linked_data(self.root, self.dataset)
        self.assertEqual(self.path.read_bytes(), text.encode("utf-8"))

    def test_escaping_and_optional_fields(self):
        paper = self.dataset["papers"][0]
        self.dataset["papers"] = [paper]
        paper.update(title='A "title"\nwith \\ math', authors=["李明", "李明", "Zoë"],
                     year=None, doi="", abstract="", topics=[])
        write_linked_data(self.root, self.dataset)
        text = self.path.read_text(encoding="utf-8")
        self.assertIn(r'dcterms:title "A \"title\"\nwith \\ math"', text)
        self.assertEqual(text.count('foaf:name "李明"'), 2)
        self.assertIn('foaf:name "Zoë"', text)
        for field in ("bibo:doi", "dcterms:abstract", "dcterms:issued", "dcterms:subject"):
            self.assertNotIn(field, text)
        if Graph is not None:
            self.check_graph()

    @unittest.skipUnless(Graph is not None, "Install rdflib to check the RDF graph")
    def test_catalog_round_trip(self):
        write_linked_data(self.root, self.dataset)
        self.check_graph()

    def check_graph(self):
        graph = Graph().parse(self.path, format="turtle")
        bibo = Namespace("http://purl.org/ontology/bibo/")
        topics = {}
        for topic in self.dataset["topics"]:
            concept = URIRef(topic["site_url"] + "#concept")
            topics[topic["slug"]] = concept
            self.assertIn((concept, SKOS.prefLabel, Literal(topic["name"])), graph)
            self.assertIn((concept, FOAF.page, URIRef(topic["site_url"])), graph)

        papers = self.dataset["papers"]
        self.assertCountEqual(graph.subjects(RDF.type, bibo.Article),
                              [URIRef(p["page_url"] + "#article") for p in papers])
        seen_authors = set()
        for paper in papers:
            key = paper["citekey"]
            with self.subTest(citekey=key):
                article = URIRef(paper["page_url"] + "#article")
                bib = URIRef(f'{self.dataset["site_url"]}/papers/{key}.bib')
                self.assertEqual(graph.value(article, RDFS.seeAlso), bib)
                self.assertEqual(graph.value(article, FOAF.page), URIRef(paper["page_url"]))
                self.assertEqual(graph.value(article, DCTERMS.identifier), Literal(key))
                self.assertEqual(graph.value(article, DCTERMS.title), Literal(paper["title"]))
                year = Literal(str(paper["year"]), datatype=XSD.gYear) if paper["year"] else None
                self.assertEqual(graph.value(article, DCTERMS.issued), year)
                for predicate, key in [(bibo.doi, "doi"), (DCTERMS.abstract, "abstract")]:
                    expected = Literal(paper[key]) if paper[key] else None
                    self.assertEqual(graph.value(article, predicate), expected)
                self.assertCountEqual(graph.objects(article, DCTERMS.subject),
                                      [topics[s] for s in paper["topics"]])
                authors = list(graph.items(graph.value(article, bibo.authorList)))
                self.assertCountEqual(graph.objects(article, DCTERMS.creator), authors)
                self.assertEqual([graph.value(a, FOAF.name) for a in authors],
                                 [Literal(name) for name in paper["authors"]])
                self.assertTrue(seen_authors.isdisjoint(authors))
                seen_authors.update(authors)


if __name__ == "__main__":
    unittest.main()
