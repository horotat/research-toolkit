---
name: paper-summary
description: Produce a short general Markdown summary of a full paper for a researcher or another toolkit workflow, given a Zotero paper record. Preview a Better Notes–compatible child note and native Zotero highlights before saving.
---

# Paper summary

Accept a Zotero item key, item link, or unambiguous record supplied by the user or a calling workflow. Resolve the parent paper and library, then inspect metadata and attachments. Use a supplied full text if it matches the record. Otherwise retrieve the matching attachment or use the full-text-access skill. Prefer the version matching the requested record. Check that the body is readable through the results or main argument and conclusion. For scanned PDFs use OCR and inspect uncertain passages visually. If only metadata, an abstract or incomplete text is available, return the access problem to the caller and stop before generating the summary.

## Read and condense

Write a bold, one-sentence overview followed by two to four short Markdown bullets. Aim for 100–150 words in total and use fewer when sufficient. Keep the note easy to skim in less than half a page. Use plain language. Select what matters for understanding the whole paper, without citation advice, a critique rubric, or fixed section labels.

Infer the paper type from its content. For empirical studies, explain what was studied, how and with what result. For qualitative work, capture the setting and principal themes. For systematic reviews, describe the evidence base and synthesis; for meta-analyses, include the pooled result and uncertainty when central. For umbrella reviews, identify what the included reviews collectively found. For opinion or theory, attribute the main argument and reasoning to the authors. For methods papers, describe the contribution and how it was demonstrated. For mixed papers, combine the relevant elements. Preserve qualifications that change the takeaway. Never supply an unreported finding or treat a proposal as demonstrated.

## Preview and save

Return the Markdown summary to the requester even if the library is read-only. Keep workflow status and the highlight preview outside the note body. For PDF or EPUB, select two to four short passages when warranted, using the exact text and verified one-based PDF page index or EPUB chapter from the same attachment. Verify a unique match on the indicated page. Skip uncertain locations and explain why. For other readable formats, return the same summary and identify any unavailable native annotation support.

Show the parent paper, proposed child note titled “Paper summary”, target attachment, exact passages and locations together. Ask the user once to approve that batch before any Zotero write. An internal workflow may request a preview and return it for review; it cannot grant approval. A user who requests only a summary receives the Markdown directly.

After approval, recheck the record, its child notes and existing annotations. Reuse matching highlights and an identical summary. Preserve user edits; if a note would be replaced or the planned batch changes, show the change for approval. Create approved highlights with the attachment key and exact passage via zotero_create_annotation. Create the child note with the parent item key via zotero_create_note, converting the approved paragraph and bullets to escaped, simple Zotero HTML for Better Notes. Where supported, link verified annotation targets without changing the summary wording. Read back the saved note and annotations. On partial failure, report what succeeded, return the Markdown and retry only missing approved writes after checking current state.
