# Prompt: generate a practice problem

Copy everything below the line into an AI assistant and fill in the placeholders.

---

Create a Python practice/reference pair for LeetCode problem **<number> <title>** (public URL: <url>) in topic folder **<folder>**.

## Output format (copy-paste mode)

- Reply with **exactly two code blocks**: first `NNN_slug.py` (practice), then `NNN_slug_solution.py` (reference). Use the three-digit problem number and a snake_case slug.
- Outside the code blocks, at most a few lines of summary. Nothing else.
- Do **not** create, edit, or overwrite files unless I explicitly ask for file creation in this message. Never overwrite my current practice file.
- Do **not** mark the problem solved or change any progress records.

## Content

Both files start with a docstring containing the public LeetCode URL and an **original, concise summary** of the task (inputs, output, key constraints) in your own words. Do not copy the full problem statement.

**Practice file**
- An interview plan as a short checklist: clarify the contract, work small examples, state a brute force, find the better approach, code it, test edge cases, state complexity. Keep it spoiler-light.
- Function signature(s) with an unimplemented body.
- The same tests as the reference file.

**Reference file**
- A numbered `INTERVIEW PLAN`: clarify assumptions, explain the invariant, walk through an example and a boundary case, and state time/space complexity.
- A **preferred** implementation and a meaningful **alternative** implementation, each with a one-line mnemonic and its time/space complexity. Explain recursion-depth or mutation limitations where applicable.
- Working support helpers for linked lists and trees in both files, so the practice task is the algorithm rather than debugging the fixture.
- Tests run against both implementations.

## Tests

- **5–8 assertions** under `if __name__ == "__main__":`, covering normal and edge cases. Use `assert` so a failure raises and the script exits non-zero.
- Build **fresh mutable inputs** (lists, linked lists, trees) for every call and every implementation; never reuse an object a previous call may have modified.
- Be contract-aware. Do not assume exactly one valid answer unless the problem guarantees it. When multiple answers are valid or output order is unspecified, normalize (e.g. sort pairs or groups) or validate the required property (e.g. indices distinct and values sum to target) instead of comparing to one literal.
- Standard library only.
