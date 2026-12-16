# Contributing to Academic Research Toolkit

Contributions are very welcome. A single sentence that exposes a mistake can improve a skill for everyone who uses it.

## Report a problem or suggest a workflow

[Search existing issues](https://github.com/horotat/research-toolkit/issues) and add your example to a matching discussion, or [open a new issue](https://github.com/horotat/research-toolkit/issues/new). You can do this without writing code.

For a problem, include the assistant and toolkit version if known, the smallest prompt or steps that reproduce it, what happened and what you expected. For a citation check, a public DOI or link and a page or table number are especially useful.

Here’s a fictional example you can adapt.

- **Task** — Check the claim “Practice improved long-term retention.”
- **Evidence** — The study tested recall only at the end of the session.
- **Observed** — The assistant accepted the whole sentence.
- **Expected** — Flag “long-term” and ask for evidence from a delayed test.

For a new workflow, describe the research question, what you start with and what a useful result would look like. If a setup step was confusing, tell us where you got stuck and what worked for you.

**Issues, pull requests and commit history are public.** Use invented examples or public sources you can share. Leave out participant information, private drafts, credentials, personal file paths, library exports and restricted PDFs. Check screenshots and logs before posting. For sensitive concerns, [contact the maintainer](https://ali.mk/work/contact/) with a brief description and no confidential material.

## Send a change

1. Fork the [repository](https://github.com/horotat/research-toolkit) and create a branch from `main`. Small wording fixes are welcome. For a larger idea, opening an issue first can save work.
2. Keep the change focused. Research workflows live in [skills](plugins/academic-research-toolkit/skills). Each skill has a `SKILL.md` file. See [Zotero Local](plugins/zotero-local) for the optional connector and [website/research](website/research) for the setup guide.
3. Try the same example before and after the change. For the retention example, also try a study with a six-month follow-up. The skill should distinguish the two cases. For setup changes, list the client and steps you tested.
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
