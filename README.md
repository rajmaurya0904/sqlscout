# Sqlscout

**An agent-optimized SQL schema explorer that introspects databases, detects foreign key relationships, and outputs concise markdown table summaries for LLMs.**

Sqlscout removes the tedious, error‑prone process of manually inspecting a database schema. Developers no longer need to write ad‑hoc SQL queries or sift through documentation to discover tables, columns, and foreign key relationships. Instead, Sqlscout automatically introspects the database and outputs concise markdown summaries that can be fed directly into LLMs or documentation tools.

## Example

<!-- A real command and its REAL pasted output. Run it first. -->

## Install

```bash
pip install -e ".[dev]"
```

## Usage

<!-- The 2-4 commands people actually need, one line each. -->

## How it works

<!-- 3-6 bullets: what it checks, computes or produces. -->

## Limitations

- Supports only PostgreSQL and SQLite databases; other DBMSs are not yet implemented.
- Does not generate ER diagrams or visual schema representations.
- Edge cases like circular foreign key references or extremely large schemas may cause performance degradation.

## Development

```bash
pip install -e ".[dev]"
pytest -q
ruff check .
```

## License

MIT -- see [LICENSE](LICENSE).
