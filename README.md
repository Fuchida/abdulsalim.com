abdulsalim.com
==========

Personal site about who I am and what I do

## Writing

Posts live in `posts/<year>/<slug>.md` with a small header:

```
title: My Post
date: 2023-07-15
tags: Python
```

Build `index.html` and `writing/<slug>/` from them:

```
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python build.py
python3 -m http.server 8000   # preview at http://localhost:8000
```

Edit `templates/index.html` (not `index.html`, which is generated).
