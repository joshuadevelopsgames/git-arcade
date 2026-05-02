# 🎮 Git Arcade

> A tiny arcade of genuinely useful Git & GitHub tricks — searchable from your terminal.

[![CI](https://github.com/joshuadevelopsgames/git-arcade/actions/workflows/ci.yml/badge.svg)](https://github.com/joshuadevelopsgames/git-arcade/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Good First Issues](https://img.shields.io/github/issues/joshuadevelopsgames/git-arcade/good%20first%20issue)](https://github.com/joshuadevelopsgames/git-arcade/labels/good%20first%20issue)
[![Discussions](https://img.shields.io/github/discussions/joshuadevelopsgames/git-arcade)](https://github.com/joshuadevelopsgames/git-arcade/discussions)

`arcade` is a zero-dependency Python CLI that surfaces a curated list of Git tricks
("how do I move a commit between branches?", "how do I bisect a regression?") with
copy-paste-ready commands. Think `tldr` but focused on the workflows people Google
every six months and forget again.

## ✨ Why this exists

Every developer re-learns `git rebase --onto` three times in their career. This stops
that. Each entry is one screen, with a real command and a one-paragraph "why."

## 🚀 Install

```bash
pipx install git-arcade
# or
pip install git-arcade
```

## 🕹️ Usage

```bash
arcade list                    # show all tricks
arcade search rebase           # filter by keyword
arcade show rebase-onto        # full entry
arcade random                  # surprise me
```

## 📚 Featured tricks

- [Move a branch onto a new base with `--onto`](docs/tricks/01-rebase-onto.md)
- [Find a regression in O(log n) with `git bisect`](docs/tricks/02-bisect.md)
- [Work on two branches at once with `git worktree`](docs/tricks/03-worktrees.md)

## 🤝 Contributing

We love new tricks! Submitting one is a great first PR — see [CONTRIBUTING.md](CONTRIBUTING.md).
Look for [`good first issue`](https://github.com/joshuadevelopsgames/git-arcade/labels/good%20first%20issue) to get started.

## 💬 Discussions

Have a Git question? Ask in [Discussions](https://github.com/joshuadevelopsgames/git-arcade/discussions) — answered questions become tricks.

## 📜 License

MIT — see [LICENSE](LICENSE).

---

⭐ **If this saved you a Stack Overflow trip, a star is the kindest thank-you.**
