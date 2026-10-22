# BUSM 371-02 Final Review

Study site for the BUSM 371-02 final: the full review sheet in the professor's order, flashcards, and a quiz with 5-question microtests and 30/50/60/all-question tests. Every wrong answer explains why it's wrong and why the correct one is right.

Live: https://nearcore.github.io/busm371-final-review/

## Editing

Content lives in `src/` (`topics.js`, `cards.js`, `q1.js`, `q2.js`); the page shell is `src/app.html`. Rebuild after any change:

```
python3 build.py
```

That writes `index.html` (the website) and `dist/artifact.html` (the Claude Artifact version).
