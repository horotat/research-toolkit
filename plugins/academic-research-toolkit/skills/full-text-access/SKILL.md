---
name: full-text-access
description: Retrieve the full text of an identified paper for a user or research workflow. Discover and test a user's institutional resolver and authorized access routes during setup.
---

# Full-text access

## First use

Ask which institution to use, unless the user has specified it. Search its public library website for full-text retrieval instructions, OpenURL resolver, proxy prefix, campus or VPN access, and any documented article delivery API. If public guidance is insufficient, ask the user to sign in to their intranet and consult the relevant internal library instructions within the user's authorization. Let the user handle institutional sign-in and MFA. Keep passwords, cookies and session URLs out of configuration and notes.

Test with one identified article known to be covered. Report separately whether the resolver matched the record, confirmed holdings, returned a publisher link, and delivered a readable PDF. Save only public configuration and verified route status in a user-approved destination, with date and source. Remote clients need a local retrieval capability to use campus network access.

## Retrieve a paper

1. Start with the DOI or resolve the title to a record through OpenAlex or Zotero. Check authors, year and venue if the title is ambiguous.
2. Check for an existing Zotero attachment, then a legitimate open-access version. Identify whether the available copy is a preprint, accepted manuscript or published version.
3. For subscribed material, query the user's documented resolver by DOI. Follow its full-text link from the authorized local network or use a library-approved API when available. Follow the provider's usage terms. Use interactive access when the service requests login. Do not copy browser session credentials into scripts.
4. Check the response for PDF content and open it with a PDF parser. Verify the paper identity against the requested record. A login page, an abstract, or a holdings record is an intermediate result. If the available full text is HTML, identify the format and use it when suitable.
5. Report the source, version and access outcome. Ask before adding an item or attachment to Zotero.

