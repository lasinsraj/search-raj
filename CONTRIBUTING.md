# Contributing

Corrections to search facts are the most useful help, because they expire quickly.

1. Open an issue first for a new skill or a large change.
2. Keep one job per skill. The folder name must match `name` in `SKILL.md`.
3. Write the description as the situations a person would be in. Keep it under 400 characters.
4. Add a source link and a date for every claim about how a search engine works. Label it Official, Study or Opinion.
5. Run the checks:

```bash
python3 -m unittest discover tests -v
claude plugin validate .
```

For a release, update `version` in `plugins/search-everywhere/.claude-plugin/plugin.json`, add a line to `CHANGELOG.md`, and push a tag such as `v1.0.1`. GitHub then builds the zip.
