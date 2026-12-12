# Repository checks

Run from the repository root with Python 3.11 or newer and Git:

```sh
python3 tools/check.py
```

The command prints the Python and Git versions, inspects local documentation and
skill metadata, runs checker controls, then runs the receipt and empirical
decision examples' tests.
Any reported error, failed test or suite discovering zero tests produces a nonzero
exit status. It uses the standard library, no network requests, no credentials and
no package installation.
The same command is used by the [CI workflow](../.github/workflows/check.yml).
This checks reference artifacts, not third-party package-manager compatibility
or agent runtime behavior; see the [skills guide](../skills/README.md) for limits.

## What is inspected

Files come from `git ls-files --cached --others --exclude-standard -z`. This covers
tracked files and untracked work eligible for inclusion, including filenames with
spaces. It excludes Git's internal directory and ignored, untracked artifacts.
Tracked files remain in scope even if an ignore rule later matches them. A listed
file that is absent is an error; stage an intended deletion to remove it from the
inventory. Linked targets must belong to that inventory, so a local-only ignored
file cannot accidentally satisfy a published document link.

Every Markdown file is read as UTF-8. Links and listed files must resolve within
the repository. Symbolic links are unsupported and rejected, including a symlink
in any path component or an inferred directory `README.md`. This preserves the
distinction between listed files and excluded targets instead of allowing a
listed symlink to make its unlisted target count as included. Relative `..` links
are allowed when they remain inside the repository. Submodules, whose index
entries represent directories rather than ordinary files, are outside this
repository's supported layout and will be reported.

## Supported Markdown subset

This is a small repository checker, not a CommonMark parser. Keep navigation links
and headings within these conventions:

- Simple inline links and images: `[label](relative/path.md#heading)` and
  `![label](relative/image.png)`. Labels must not contain nested square brackets;
  local destinations must not contain literal whitespace, parentheses, backslashes,
  angle brackets, titles or query strings. Percent-encoded path characters are
  decoded. Empty paths and same-document fragments are supported.
- Relative file targets must exist in the file inventory. A directory target
  resolves to its `README.md`; directories without that file are unsupported.
- Fragments target nonempty, plain-text ATX headings (`#` through `######`).
  For the headings used here, slugs lowercase letters, remove punctuation other
  than hyphens and underscores, and replace spaces with hyphens. Repeated slugs
  receive `-1`, `-2` and later suffixes, checking collisions with existing slugs.
  Optional trailing heading markers are removed before generating the slug.
- Backtick or tilde fenced code blocks, with up to three leading spaces, and
  backtick code spans are excluded from inspection. Headings inside code do not
  create anchors. Multiline code spans and longer matching delimiters are handled.
- Targets beginning with a URI scheme, such as `https:` or `mailto:`, and
  protocol-relative URLs beginning with `//` are excluded. They are not fetched.

Reference-style links, HTML links or explicit anchors, setext headings, indented
code blocks, nested Markdown structures, inline formatting in headings, entities
and the complete set of Unicode slug rules are outside coverage. Their presence
is not exhaustively detected. Links in those constructs may be missed or treated
as ordinary text. A green result therefore does not promise full rendered-document
compatibility. Unsupported local destination syntax detected by the inline-link
pattern produces an error; use a simple relative destination or extend this
documented subset and its controls together.

## Skill metadata contract

Every file named `SKILL.md` must start with `---`, contain exactly one `name` and
one `description`, and close with `---`. This repository deliberately permits only
these two fields, each on one line with `key: value` syntax. Comments, blank
frontmatter lines, extra keys and multiline YAML values are unsupported. Values
may be single-quoted strings with doubled internal quotes, JSON-compatible
double-quoted strings, or a conservative subset of plain strings. A plain string
must begin with an ASCII letter, cannot contain a colon followed by whitespace
or a comment introduced by whitespace, and cannot be a reserved boolean or null
word. Quote other strings, including digit-leading skill names. This deliberately
restricted reader rejects bare numeric YAML values instead of attempting to
implement YAML's complete scalar type system.

Names contain 1–64 lowercase ASCII letters or digits, with optional single
internal hyphens. A name must match its containing directory. Descriptions contain
1–1024 characters and must not be blank. Lengths apply to parsed string content:
formatting whitespace outside the scalar is ignored; whitespace inside quoted
strings is preserved and counted. These checks enforce this repository's minimal
metadata contract and the basic name and
description constraints; they do not validate all optional Agent Skills fields,
provide general Agent Skills certification or establish runtime compatibility.

## Controls and interpretation

`test_check.py` uses temporary fixtures to check rejection of missing or excluded
files, bad anchors, escaping paths, symlink aliases, malformed metadata, bare YAML
types and invalid names. Positive
controls cover directory links, encoded paths, repeated-heading collisions, code
sample exclusion and the Git inventory. Tests call checker functions directly;
two controls also run the actual child test runner against temporary empty and
deliberately failing suites. The complete checker is never invoked recursively.
Run the checker tests separately with:

```sh
python3 -B -m unittest discover -s tools -p 'test_*.py' -v
```

The receipt suite exercises the tutorial's bounded behavior and deliberately
broken variants. See the [delivery example](../examples/delivery/README.md) for the
contract and limits. The [empirical decision example](../examples/empirical-decision/README.md)
tests a deterministic FIFO/LRU trace model and its CLI, not agent judgment.
Each suite runs as a subprocess with an explicit repository working directory
and a 60-second timeout; Git commands have a 15-second timeout.
The child runner inspects the discovered test count and the unittest result
directly. It rejects an empty suite instead of accepting unittest's default
successful exit when no tests are discovered. The standalone unittest command
above does not add that empty-suite safeguard; use the full checker as the gate.

These checks do not inspect external URL availability, assess prose semantics,
verify source claims, execute skills in an agent runtime, audit security or prove
that AASE improves software engineering outcomes. Changed rules, checker behavior
and expectations still need the separate review required by
[the contributor guide](../CONTRIBUTING.md). Effectiveness claims require the
[research protocol](../research/README.md), measured outcomes and their limits.
