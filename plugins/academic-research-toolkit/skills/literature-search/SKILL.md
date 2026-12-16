---
name: literature-search
description: Discover scholarly literature using OpenAlex, trace citations, and return a reproducible reading list. Use Lacuna Research or Consensus when the user opts in.
---

# Literature search

Use the connected OpenAlex search tools first. If authorization is required, direct the user to the host’s OpenAlex connection flow. Use the user's free allowance unless they explicitly authorize paid usage.

Preserve the search terms, filters and search date. Report the title, year, venue, DOI or stable record link, and available open-access link for each selected work. Identify whether the result is based on metadata, an abstract, or full text.

Use Lacuna Research for ML and NLP coverage or Consensus for evidence-oriented searches only when requested or enabled for this workflow by the user. If an optional provider is unavailable, name it and continue with OpenAlex where possible. Deduplicate combined results by DOI or, if absent, by title, authors and year.

Read from a connected Zotero library as needed. Before saving search results, metadata or attachments to Zotero, show the proposed records and destination and ask for approval.
