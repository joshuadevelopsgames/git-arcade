# Move a branch onto a new base

You forked `feature-new` from `feature-old`, but `feature-new` should really sit
on top of `main`. `--onto` lets you transplant just the new commits.

```bash
git rebase --onto main feature-old feature-new
```

**Read it as:** "take commits in `feature-new` that aren't in `feature-old`, and
replay them on top of `main`."

## When to use it

- Branch was started off the wrong base.
- You squash-merged a parent branch and the child still references its old commits.

## Gotchas

- Force-push afterward (`git push --force-with-lease`).
- Don't run on shared branches without telling collaborators.
