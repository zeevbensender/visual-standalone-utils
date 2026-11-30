# Structure
- `src/imgutils/` one module per utility, each exposing `main(argv=None) -> int`.
- `tests/` pytest tests. `docs/steering/` project guidance. `docs/specs/` requirements, open questions, design, tasks.
- Each utility is registered as a console script in `pyproject.toml`.
