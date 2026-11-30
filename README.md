# vale-api-style-guide

Catch the prose problems that make API references expensive to read: filler
like "please", lowercase HTTP methods in endpoint headings, and Latin
abbreviations. This is a small [Vale](https://vale.sh) package plus a wrapper
script for running it over a docs directory in CI.

The rules here are written for reference pages: short descriptions, endpoint
headings of the form `GET /v1/charges`, and request examples. They do not try to
cover tutorials or conceptual guides.

## Prerequisites

- [Vale](https://vale.sh/docs/vale-cli/installation/) 3.0 or newer on `PATH`
- Python 3.9 or newer

## Install

```sh
git clone https://github.com/wjscr4u6pj/vale-api-style-guide
cd vale-api-style-guide
vale sync
```

`vale sync` is only needed when a rule package is pulled from a registry. The
local rules in `styles/` are used as-is.

## Usage

Lint the sample page:

```sh
python3 scripts/lint_docs.py fixtures/charges.md
```

Lint a docs tree and fail the build on error-level alerts:

```sh
python3 scripts/lint_docs.py ../api-docs/reference
echo $?   # 1 when an error was reported
```

Run Vale directly when you want its native output:

```sh
vale --config .vale.ini ../api-docs/reference
```

## Rules

| Rule | Level | Scope | Checks |
| --- | --- | --- | --- |
| `ApiReference.NoPlease` | warning | prose | Drops "please" from instructions |
| `ApiReference.HttpMethodsUpper` | error | heading | HTTP methods must be uppercase |
| `ApiReference.Substitutions` | suggestion | prose | "e.g." and "i.e." become English |

## Tests

The suite runs Vale over two fixtures: one dirty page that must trigger every
rule, and one clean page that must stay silent. It skips when `vale` is not on
`PATH`.

```sh
python3 -m unittest discover tests
```

## Layout

```
.vale.ini                       Vale config; rules apply to Markdown only
styles/ApiReference/*.yml       Rule definitions
scripts/lint_docs.py            Runs Vale and prints a severity summary
fixtures/charges.md             Sample page with known violations
tests/                          Fixtures and rule assertions
```

## Adding a rule

Create a YAML file in `styles/ApiReference/`, give it a `message` that says what
to write instead, and add a line to the table above. Keep the scope as narrow as
the problem: heading rules belong on `scope: heading`, not on all prose.

## License

MIT, see [LICENSE](LICENSE).
