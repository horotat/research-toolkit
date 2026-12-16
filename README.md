# Academic Research Toolkit

Start with [the setup guide and downloads](https://ai.ali.mk/research). To try it, give your assistant one paper you can share and one sentence that cites it.

> Which words in this sentence go beyond what the paper measured? Show the passage and page. Mark anything you cannot verify and leave the draft unchanged.

## Install

- **Claude Code** — run `/plugin install academic-research-toolkit --marketplace horotat/research-toolkit`.
- **ChatGPT web** — download the [plugin ZIP](https://ai.ali.mk/research/academic-research-toolkit.zip) and choose Plugins → Add ZIP file where available. Leave the file zipped.
- **Codex** — run `codex plugin marketplace add horotat/research-toolkit`, then `codex plugin add academic-research-toolkit@research-toolkit`.
- **Antigravity** — download and extract the [desktop bundle](https://ai.ali.mk/research/desktop.zip). In that folder run `agy plugin install ./plugins/academic-research-toolkit`.

Restart your client. For literature searches, authorise OpenAlex with your own account. Local file access, OCR and script execution depend on the host and installed dependencies. Direct installation is separate from listing in a vendor directory.

## What's included

- Search literature, locate authorised full text, summarise papers, check each claim against its citations, and mark missing citations in a draft. The LaTeX helper links inline markers to a checklist.
- Co-author documents, work with PDFs, Word documents, presentations and spreadsheets, and use ten workflows for querying, checking, analysing and visualising data. See [component credits and licences](plugins/academic-research-toolkit/upstream/SOURCES.md).
- Optionally connect [Zotero Local](plugins/zotero-local/README.md). Install only on a trusted desktop. It runs a separately installed connector with your local permissions. Check tools before enabling it. The toolkit requests approval before library changes.

Inspect quotations, locators and conclusions yourself. Keep confidential drafts and data out of services you are not authorised to use. See [data handling](https://ai.ali.mk/research#privacy).

## Contribute

Contributions are very welcome. [Open an issue](https://github.com/horotat/research-toolkit/issues/new) to share a citation check that went wrong, suggest a workflow from your field or flag a confusing setup step. Please use public or fictional examples and keep private research data out of reports.

The [contribution guide](https://github.com/horotat/research-toolkit/blob/main/CONTRIBUTING.md) includes a sample report, directions for editing a skill and instructions for testing and submitting a pull request.

## Build

Run `python3 scripts/build.py` from a Git checkout. It rebuilds dist/ from tracked sources. The web ZIP includes only the portable plugin and its resources. The desktop ZIP contains the marketplaces and both plugins. Verify downloads using [SHA256SUMS](https://ai.ali.mk/research/SHA256SUMS). Run `claude plugin validate .` and `agy plugin validate` on each plugin directory before a release.

## Licence and attribution

The original work is licensed under [Apache 2.0](LICENSE). Retain applicable attribution notices when redistributing it. See [NOTICE](NOTICE) and [third-party credits](plugins/academic-research-toolkit/upstream/SOURCES.md).

If you use the toolkit in your research, please cite the software using [CITATION.cff](CITATION.cff). A scholarly citation is appreciated and voluntary.
