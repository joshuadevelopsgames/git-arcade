# Two branches checked out at once

Stashing every time you need to context-switch gets old. `git worktree` gives
you a second working directory tied to the same repo, on a different branch.

```bash
git worktree add ../proj-hotfix hotfix-branch
cd ../proj-hotfix
# ... fix and push ...
cd -
git worktree remove ../proj-hotfix
```

## When to use it

- Reviewing a coworker's branch without disturbing your in-progress work.
- Running the test suite on `main` while you keep editing on `feature/x`.
- Cherry-picking a hotfix without stashing 20 minutes of dirty changes.

## Gotchas

- Don't check out the same branch in two worktrees (Git won't let you).
- Worktrees share `.git/objects`, so they're cheap on disk.
