# LeetCode Practice

Python coding exercises and reference solutions, organized by algorithm pattern.
The focus is on understanding the approach, testing edge cases, and explaining
trade-offs clearly during technical interviews.

## Repository structure

- `arrays_hashing/` — arrays, hash maps, and sets.
- `two_pointers/` — two-pointer techniques.
- `sliding_window/` — fixed and variable sliding windows.
- `stack/` — stack-based algorithms and data structures.
- `binary_search/` — binary search on arrays and search spaces.
- `linked_list/` — linked-list algorithms and fundamentals.
- [`neetcode150.csv`](neetcode150.csv) — problem catalogue and tracking template.
- [`NOTES`](NOTES) — study notes and links to reusable prompts.
- [`docs/`](docs/) — study workflow and public-repository checklist.
- [`prompts/`](prompts/) — exercise-generation and portfolio-planning prompts.

## Practice and reference files

Each problem generally has two files in the same topic folder:

- `NNN_problem_name.py` contains the exercise, test cases, and a practice attempt.
- `NNN_problem_name_solution.py` contains reference implementations, explanations,
  and complexity notes.

`NNN` is the LeetCode problem number. Existing filenames are retained. Some practice
files are intentionally unfinished and may fail until their stubs are implemented.

## How to practice

1. Read the problem and work through its examples.
2. Implement the practice file without consulting the reference.
3. Run the included checks and inspect the results.
4. Compare approaches and explain their time and space complexity.
5. Record your progress in your existing tracker and revisit difficult problems.

For example, run the Merge Two Sorted Lists reference from the repository root:

```sh
python3 linked_list/021_merge_two_sorted_lists_solution.py
```

The exercises use Python 3. Existing scripts usually print their test results, so
read the output rather than relying only on the exit code. One legacy Two Sum
reference imports `pytest`; that dependency is separate from the other exercises.

Progress tracking remains separate. There is no tracking application, installer,
or additional framework to set up in this repository.

## Study resources

- [LeetCode problems](https://leetcode.com/problemset/)
- [Study workflow](docs/study-workflow.md)
- [Practice/reference generation prompt](prompts/generate-problem.md)
- [Public-repository checklist](docs/publishing-checklist.md)

The catalogue uses a NeetCode-style grouping. This is a personal learning repository,
not an official LeetCode or NeetCode project. Reference solutions may be AI-assisted
and should be reviewed and tested before use.
