# Find the commit that broke things in O(log n)

`git bisect` does a binary search across history. You tell it a commit where
things worked and one where they didn't, and it checks out the midpoint for you
to test. Even on a branch with thousands of commits, you'll find the offender in
~10 steps.

```bash
git bisect start
git bisect bad                 # current HEAD is broken
git bisect good v1.2.0         # this tag worked
# ... test the checked-out commit, then mark it ...
git bisect good                # or: git bisect bad
# ... repeat until git names the bad commit ...
git bisect reset
```

## Automate it

If your test is scriptable, let bisect run itself:

```bash
git bisect run ./scripts/repro.sh
```

`repro.sh` should exit 0 when good, non-zero when bad.

## Gotchas

- Don't forget `git bisect reset` to return to your branch.
- A flaky test will mislead bisect — make `repro.sh` deterministic.
