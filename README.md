# Interview Fieldguide

A complete personal study library for LeetCode's **Top Interview 150**. The official plan, statements, constraints, examples and illustrations were snapshotted on **November 22, 2026**. All solution explanations and implementations were authored for this project.

## Open the library

Hosted with GitHub Pages from the `dist/` folder. The `.github/workflows/pages.yml` workflow deploys the validated static output on pushes to `main`.

Open **[dist/index.html](dist/index.html)** in your browser. This is a self-contained HTML file: statements, all 90 illustrations, typefaces, explanations and code are embedded. It does not need a server or an internet connection.

For a local HTTP preview:

```sh
python3 -m http.server 8765 --directory dist --bind 127.0.0.1
```

Then open `http://127.0.0.1:8765/`.

## What's included

- All 150 official problems in the study plan's 23 categories, including the original statement, constraints, examples, API example inputs and hints.
- A problem-specific baseline, step-by-step optimization, alternative approaches, correctness argument, time and space complexity, and implementation pitfalls. Each C++ implementation has a code explanation and a concrete execution table showing the state after each important step.
- 150 C++17 implementations and 150 retained Python implementations with required LeetCode class/method names, meaningful names, standard includes/imports and supporting node definitions where applicable. C++ is the default reader language; use the language selector to switch to Python. Website code omits `std::` qualifiers and `#include` lines as requested, assuming the judge’s standard setup. Copy, download, and the editable source bundle retain the standalone compilation setup used by the tests.
- Two selected, fully coded variations for every problem: **300 solved extensions, implemented in both C++ and Python**. Each states the changed contract and assumptions, derives the changed algorithm, explains its C++ code in logical stages, and walks through an example in a state table before summarizing complexity. Variations are open-ended; these are representative extensions, not an exhaustive list of every conceivable change.
- Full-text search across statements, explanations, variations, personal notes and tags; official category, topic and difficulty filters; sorting; bookmarks; review/completion status; personal notes; custom tags; and progress backup/restore.

The reader has four sections: **Statement**, **Reasoning**, **Code**, and **Variations**. The 150-cell progress map uses arrow keys to navigate and Enter to open a problem. Press `/` to focus search and Escape to return to the library. Reader tabs support arrow keys, Home and End.

Progress, notes, bookmarks and tags stay in the current browser's local storage. The hosted site and local HTML have separate storage. Use **Back up progress** and **Restore progress** to transfer your work. The selected solution language is saved too. Some browsers restrict storage for local files; the app reports storage failures and can still export a backup.

## Source layout

| Path | Contents |
| --- | --- |
| `data/manifest.json` | The exact official study plan, ordering, category, number and source URL |
| `data/raw/` | Full original GraphQL responses, including statements, all language starter signatures, public example inputs and metadata |
| `data/guides/` | Readable per-problem authored explanations and variation implementations |
| `solutions_cpp/` | Portable standalone C++17 implementations (default language) |
| `solutions/` | Retained standalone Python 3.10+ implementation modules |
| `tests/` | Authored scenarios, randomized/differential checks, long-chain checks and official-example replay adapters |
| `data/validation.json` | The latest complete content and executable-test validation report |
| `data/source.json` | API provenance and snapshot timestamp |
| `assets/` | Local source diagram and font assets |
| `web/` | Editable HTML, CSS and vanilla JavaScript interface |
| `scripts/` | Fetching, validation and reproducible build tools |
| `dist/index.html` | Fully self-contained offline website |
| `dist/library.json` | Machine-readable assembled library |
| `dist/fieldguide-source.zip` | Complete editable source, including code, tests, snapshots, guides, assets and build tools |

## Validate and rebuild

Python 3.10+ and a C++17 compiler (`clang++` or `g++`) are required to validate everything. No third-party Python or JavaScript packages are needed. Reading the generated website requires only a browser.

```sh
python3 scripts/validate.py
python3 scripts/build.py
```

Validation checks every content contract, original judge API, both variation snippets, test coverage and local diagrams, then executes all Python suites and verifies up-to-date C++ compilation/execution reports. Missing or changed C++ code is compiled and exercised automatically. C++ harnesses group problems into isolated namespaces and use `-std=c++17 -O1 -Wall -Wextra -pedantic`. The final build refuses incomplete or failed validation. `--draft` exists only for internal preview during authoring.

Run an individual test family:

```sh
python3 -m unittest discover -s tests -p 'test_batch_1.py'
python3 -m unittest discover -s tests -p 'test_official_examples.py'
python3 tests/cpp_batch_1.py
python3 tests/cpp_batch_2.py
python3 tests/cpp_batch_3.py
```

The official-example suites extract expected results from the saved LeetCode statements. `python3 tests/cpp_official_examples.py` independently replays value-based public examples in C++; node/design APIs are covered by the C++ batch harnesses. Judge-style adapters handle lists, trees, graphs, design classes, mutated outputs and multiple valid answers. Randomized tests use fixed seeds except where the implementation itself is explicitly randomized.

Standalone C++ node types are included for local compilation. When submitting on LeetCode, retain the judge-supplied node definitions instead of duplicating those declarations. C++ variations copied from the site include the original module and any preceding snippet they depend on. Counts that can exceed fixed-width integer limits use the explicitly documented checked contracts.

**Testing scope:** LeetCode exposes public examples and sample inputs, not hidden judge tests. No hidden tests were downloaded or submitted. Passing local tests is evidence of the checked behavior, not a claim of LeetCode acceptance. Complexity statements distinguish auxiliary/output space and expected/amortized costs where relevant; the best choice can change with mutation, memory or extension requirements.

## Refresh the public snapshots

```sh
python3 scripts/fetch_leetcode.py --refresh
python3 scripts/fetch_assets.py
```

This uses LeetCode's public GraphQL endpoint with resume support and bounded retries. Network access is required. A refresh can change upstream contracts: review the changes and rerun validation before rebuilding. The fetcher stops if the plan no longer contains exactly 150 unique questions.

## Attribution

Original problem statements, hints and illustrations belong to LeetCode. Each problem links to its original source; the site is an independent personal study companion. The [official study plan](https://leetcode.com/studyplan/top-interview-150/) and `data/source.json` identify the source. IBM Plex fonts are used under the SIL Open Font License; see `assets/fonts/OFL.txt`.
