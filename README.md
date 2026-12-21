# GitHub Contribution Lab

A small, practical toolkit for making open-source pull requests easier to review.

This repository is a learning and engineering workspace for:
- repeatable pull-request quality checks;
- clear contribution documentation;
- small, independently testable developer tools.

## Tools

### Pull request readiness checker

A dependency-free Python command-line tool that checks a pull-request description for the information reviewers commonly need: a summary, motivation, testing evidence, and risk/compatibility notes.

The checker is intentionally advisory. It does not judge code quality or replace project-specific contribution guidelines.

## Development

Requires Python 3.10 or newer.

Run the test suite:

```bash
python -m unittest discover -s tests -v
```

Run the checker:

```bash
python tools/pr_readiness.py --help
```

## Project principles

- Prefer standard-library solutions where practical.
- Make checks deterministic and explain every failure.
- Keep examples safe to copy and easy to run.
- Never use automated activity to misrepresent real collaboration.

## License

MIT. See [LICENSE](LICENSE).
