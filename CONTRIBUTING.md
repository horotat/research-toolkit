# Contributing to Academic Research Toolkit

Contributions are very welcome. A new skill can start with a task you repeat in your own research. You can describe it in an issue, share a test case or write the instructions yourself.

## Propose a new skill

[Check existing issues](https://github.com/horotat/research-toolkit/issues) and [suggest a skill](https://github.com/horotat/research-toolkit/issues/new). No code is needed. Walk us through a small example and explain how you would judge the result.

Here’s an example proposal for a future skill that compares research methods.

- **Task** — Compare how studies measure vocabulary retention.
- **Input** — Three public papers with different testing schedules.
- **Output** — A table with one row per study, the test format, the delay between practice and testing, and the page that reports it.
- **Uncertainty** — If the authors say “later” without a date, record the delay as unknown. Leave the decision about whether to group studies to the researcher.
- **Test** — Include a paper with both immediate and delayed tests. The table should preserve both time points.

## Improve an existing skill

[Report a problem](https://github.com/horotat/research-toolkit/issues/new) with your assistant and toolkit version, a short prompt, what happened and what you expected. For example, an analysis might count repeated observations as separate participants. A small invented table showing the difference is a useful test case. For a citation check, a public DOI and page number can help reproduce the problem.

**Issues, pull requests and commit history are public.** Use invented examples or public sources you can share. Leave out participant information, private drafts, credentials, personal file paths, library exports and restricted PDFs. Check screenshots and logs before posting. For sensitive concerns, [contact the maintainer](https://ali.mk/work/contact/) with a brief description and no confidential material.

## Write a skill

Create a folder such as `plugins/academic-research-toolkit/skills/compare-methods/` and put a `SKILL.md` file inside it. Use a short lowercase name with hyphens. The name in the file must match the folder. Here’s a starting point for the proposal above.

```markdown
---
name: compare-methods
description: Compare methods across full research papers when a researcher asks how studies measured the same outcome.
---

Ask which outcome to compare. Identify the design, measure and timing in each paper.
Report a table with a page or section for each entry. Keep multiple time points.
Mark missing details as unknown and flag differences for the researcher to review.
```

Include any prerequisites, the expected output and what to do when information is missing. Explain how to check the result. Add new files to Git before building so the packager can find them.

## Send a change

1. Fork the [repository](https://github.com/horotat/research-toolkit) and create a branch from `main`. Small wording fixes are welcome. For a larger idea, opening an issue first can save work.
2. Keep the change focused. Research workflows live in [skills](plugins/academic-research-toolkit/skills). Each skill has a `SKILL.md` file. See [Zotero Local](plugins/zotero-local) for the optional connector and [website/research](website/research) for the setup guide.
3. Try the same example before and after the change. For a new skill, try both a typical case and one with missing or ambiguous information. For setup changes, list the client and steps you tested.
4. [Open a pull request](https://github.com/horotat/research-toolkit/compare) against `main`. Explain what changed, link any related issue, describe your checks and mention anything you couldn’t test. Keep generated files and local configuration out of the pull request.

## Check a local build

From the repository root, run `python3 scripts/build.py` to rebuild the site and ZIP files in `dist/`. The builder reads Git-tracked files, so stage any new source files you want to test. Check the generated downloads with `cd dist/research && shasum -a 256 -c SHA256SUMS`.

For plugin changes, run the checks available for your client from the repository root.

```sh
claude plugin validate .
claude plugin validate ./plugins/academic-research-toolkit --profile directory
agy plugin validate ./plugins/academic-research-toolkit --strict
```

For the companion, use `./plugins/zotero-local` as the plugin directory. Use a disposable library for tests. Preserve the preview and approval step before any library changes.

Please respect the [licence](LICENSE), [attribution notice](NOTICE) and [third-party credits](plugins/academic-research-toolkit/upstream/SOURCES.md). Include the source and licence for any material you add.
