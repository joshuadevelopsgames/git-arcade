# Step-by-step: Your first PR

If you've never opened a pull request before, here's the full path.

```bash
# 1. Fork on GitHub (button top-right), then clone YOUR fork:
git clone https://github.com/YOUR-USERNAME/git-arcade.git
cd git-arcade

# 2. Branch:
git checkout -b add-trick-stash-pop

# 3. Edit src/arcade/data/tricks.json — append your entry inside the array.

# 4. Run tests:
pip install -e .
pip install pytest
pytest -q

# 5. Commit:
git add .
git commit -m "Add stash-pop trick"

# 6. Push to YOUR fork:
git push -u origin add-trick-stash-pop

# 7. Open a PR: GitHub will show a banner with a "Compare & pull request" button.
```

That's it. We'll review fast.
