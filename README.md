# Unpaywall Toolkit 🔓

**Find free, legal PDFs for any research paper using DOI. Access 30M+ open access articles.**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://python.org)

## Why Unpaywall?

You find a paper. It costs $35. But there's often a free, legal version somewhere — author's website, preprint server, institutional repository.

Unpaywall finds it for you. One API call per DOI. Free. No key — just your email.

## Quick Start

```python
import requests

doi = "10.1038/nature12373"
email = "your@email.com"

resp = requests.get(f"https://api.unpaywall.org/v2/{doi}?email={email}")
data = resp.json()

if data.get("is_oa"):
    print(f"FREE PDF: {data['best_oa_location']['url_for_pdf']}")
else:
    print("No free version found")
```

## Batch Check (100 Papers)

```python
from unpaywall_toolkit import UnpaywallClient

client = UnpaywallClient(email="your@email.com")

dois = [
    "10.1038/nature12373",
    "10.1126/science.1252229",
    "10.1016/j.cell.2014.11.021",
]

for doi in dois:
    result = client.check(doi)
    status = "FREE" if result["is_oa"] else "PAID"
    print(f"[{status}] {result['title'][:60]}")
    if result["is_oa"]:
        print(f"  PDF: {result['pdf_url']}")
```

## Features

- Check if any DOI has a free PDF available
- Get direct PDF download links
- Batch processing for lists of DOIs
- Export results to CSV
- Works with Crossref DOIs

## Part of the Research API Suite

- 🔓 [Unpaywall Toolkit](https://github.com/spinov001-art/unpaywall-toolkit) ← You are here
- 🔬 [Crossref Toolkit](https://github.com/spinov001-art/crossref-research-toolkit) — 150M+ articles
- 📚 [OpenAlex Toolkit](https://github.com/spinov001-art/openalex-research-toolkit) — 250M+ papers
- 🧠 [Semantic Scholar Toolkit](https://github.com/spinov001-art/semantic-scholar-toolkit) — AI summaries
- 📖 [CORE Toolkit](https://github.com/spinov001-art/core-research-toolkit) — 300M+ OA papers
- 🏥 [PubMed Toolkit](https://github.com/spinov001-art/pubmed-research-toolkit) — 36M+ medical
- 📄 [arXiv Searcher](https://github.com/spinov001-art/arxiv-paper-searcher) — 2M+ preprints
- 🎬 [YouTube Innertube](https://github.com/spinov001-art/youtube-innertube-toolkit) — YouTube data
- 🔎 [Research Paper CLI](https://github.com/spinov001-art/research-paper-cli) — search all from terminal

## License

MIT License
