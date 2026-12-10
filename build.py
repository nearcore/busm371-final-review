"""Build the site (index.html) and the Claude Artifact version (dist/artifact.html) from src/."""
from pathlib import Path

root = Path(__file__).parent
src = root / "src"
app = (src / "app.html").read_text()
data = "\n".join((src / f).read_text() for f in ["topics.js", "cards.js", "q1.js", "q2.js", "final.js", "q3.js"])
body = app.replace("/*DATA*/", data)

# The Artifact host wraps the page in its own skeleton; the website needs a full document.
(root / "dist").mkdir(exist_ok=True)
(root / "dist" / "artifact.html").write_text(body)

head, rest = body.split("<style>", 1)
site = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="description" content="BUSM 371-02 final review: 61 topics by subject, the 44-item checklist, 150 flashcards with spaced review, a 317-question quiz, worked problems and memory challenges.">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect x='2' y='6' width='28' height='20' rx='4' fill='%23F4B400'/%3E%3Ccircle cx='9' cy='16' r='3' fill='%23121C27'/%3E%3C/svg%3E">
{head.strip()}
<style>
body{{margin:0}}[hidden]{{display:none!important}}img{{max-width:100%}}
{rest.replace("</style>", "</style>\n</head>\n<body>", 1)}
</body>
</html>
"""
(root / "index.html").write_text(site)
print("built index.html and dist/artifact.html")
