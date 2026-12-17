"""Ontology is the dictionary. The graph is the facts written in it.

Run from anywhere:

    python3 01-ontology-and-knowledge-graph/demo.py
"""

from __future__ import annotations

from dataclasses import dataclass


# Types the company is willing to talk about.
TYPES = {"Person", "Squad", "Service"}

# The only relationships those types may have.
ALLOWED = {
    ("Person", "works_on", "Squad"),
    ("Squad", "owns", "Service"),
}


class OntologyError(Exception):
    """A fact that the dictionary does not allow."""


@dataclass(frozen=True)
class Node:
    id: str
    type: str
    name: str


@dataclass(frozen=True)
class Edge:
    src: str
    rel: str
    dst: str


class Graph:
    def __init__(self) -> None:
        self.nodes: dict[str, Node] = {}
        self.edges: list[Edge] = []

    def add_node(self, node: Node) -> None:
        if node.type not in TYPES:
            raise OntologyError(f"{node.type} is not a type in the ontology")
        self.nodes[node.id] = node

    def add_edge(self, src: str, rel: str, dst: str) -> None:
        source = self.nodes[src]
        target = self.nodes[dst]
        signature = (source.type, rel, target.type)
        if signature not in ALLOWED:
            raise OntologyError(
                f"A {source.type} cannot {rel.replace('_', ' ')} a {target.type}. "
                "That relationship is not in the ontology."
            )
        self.edges.append(Edge(src, rel, dst))

    def follow(self, src: str, rel: str) -> list[Node]:
        return [
            self.nodes[edge.dst]
            for edge in self.edges
            if edge.src == src and edge.rel == rel
        ]


def service_for(graph: Graph, person_id: str) -> tuple[Node, Node]:
    """Answer using only edges the ontology allows."""
    squads = graph.follow(person_id, "works_on")
    if len(squads) != 1:
        raise OntologyError("a person must work on exactly one squad")
    services = graph.follow(squads[0].id, "owns")
    if len(services) != 1:
        raise OntologyError("a squad must own exactly one service")
    return squads[0], services[0]


def main() -> None:
    graph = Graph()
    graph.add_node(Node("p-ada", "Person", "Ada"))
    graph.add_node(Node("sq-pay", "Squad", "Payments"))
    graph.add_node(Node("svc-checkout", "Service", "Checkout"))

    graph.add_edge("p-ada", "works_on", "sq-pay")
    graph.add_edge("sq-pay", "owns", "svc-checkout")

    squad, service = service_for(graph, "p-ada")
    print(f"{graph.nodes['p-ada'].name}'s squad owns {service.name}.")
    print(
        f"Path: Ada --works_on--> {squad.name} --owns--> {service.name}"
    )

    try:
        graph.add_edge("p-ada", "owns", "svc-checkout")
    except OntologyError as err:
        print(f"Rejected: {err}")


if __name__ == "__main__":
    main()
