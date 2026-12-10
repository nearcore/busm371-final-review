# BUSM 371-02 Final Review

Study site for the BUSM 371-02 final: 61 topics grouped by subject (each folds into a one-line row), the TA's 44-item Last Final Review checklist mapped to topics, 150 flashcards with spaced review, and a 317-question quiz with 5-question microtests and 30/50/60/all-question tests. Every answer option has an explanation.

The Practice tab has worked problems (setup, units, calculation, answer), application sets (process-map shapes, Incoterms, internal vs external profiles), an ordering game, fill-the-blank, a true/false speed round, a two-way acronym drill, memory hooks, and the Thursday presentation checklist.

Class answers and standard usage are labeled separately where they differ (e.g., CIF risk transfer). Topics the review materials don't cover are marked as source gaps rather than filled in.

Live: https://nearcore.github.io/busm371-final-review/

## Editing

Content lives in `src/` (`topics.js`, `cards.js`, `q1.js`, `q2.js`, plus `final.js` for subjects, the checklist, notes, problems and challenges, and `q3.js` for the final-review questions); the page shell is `src/app.html`. Rebuild after any change:

```
python3 build.py
```

That writes `index.html` (the website) and `dist/artifact.html` (the Claude Artifact version).
