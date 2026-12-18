# Agentic Maintenance Assistant

A local, human-reviewed maintenance planning workflow. It retrieves illustrative guidance from a small knowledge base and prepares a proposal with an execution trace.

## Run

Requires Python 3.10+ with no external packages.

```bash
python -m maintenance
python -m maintenance --asset "Pump 02" --observation "High temperature" --decision approved --note "Reviewed by technician"
python -m unittest discover -s tests -v
```

Use `--observation` multiple times and `--output proposal.json` to save a result.

## Workflow

The planner validates observations, the retriever ranks matching guides, and the reviewer gate keeps proposals pending until a person records a decision. The CLI uses deterministic rules and does not call an LLM or perform equipment actions.

## Limitations

Guides and priorities are fictional examples. Recommendations require qualified review. Future work includes a validated document corpus, retrieval evaluation and persistent multi-user review.
