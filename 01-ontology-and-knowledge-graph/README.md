# Ontology and knowledge graph

An **ontology** is the dictionary: which types exist, and which relationships are allowed between them.

A **knowledge graph** is the facts written in that dictionary. Ada, Payments, and Checkout are facts. `works_on` and `owns` are the only edges the dictionary permits.

## Product decision

The graph is the product. Tables are storage. Agents are clients.

"Which service does Ada's squad own?" is a walk: Person `works_on` Squad, Squad `owns` Service. The ontology refuses a shortcut edge from Ada straight to Checkout. If an agent were allowed to invent that edge, the answer would be a guess. The product decision is to make the legal path explicit before any model is asked to talk.

## Run

```bash
python3 demo.py
```

You should see Checkout as the service, the two-edge path that got there, and a rejected fact that tries to let a Person own a Service.
