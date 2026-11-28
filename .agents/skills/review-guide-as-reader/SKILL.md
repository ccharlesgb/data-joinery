---
name: review-guide-as-reader
description: Test whether a fresh reader can use a data-joinery guide page to accomplish the task it teaches. Use when drafting or revising a lesson, or when asked to review a guide page from its reader's perspective. Skip spelling and formatting fixes.
---

# Review a guide page as a reader

Before drafting, write down one realistic task the reader should be able to do after reading the page. For an existing draft, derive the task from the lesson's purpose. Describe the reader's starting point and desired outcome in words they could use before learning the lesson. Keep your expected solution private.

## Give a fresh reader the page

Spawn a sub-agent with `fork_turns="none"`. Give it the task and the current reader-facing page with its headings, links, tab labels, code and output. Use the rendered draft or expand its snippet includes yourself. Include enough surrounding material to read the lesson in context. Omit the diff, author commentary, conversation history and any hints about the change.

Show collapsed admonitions by title only, where they appear on the page. If the task needs guidance inside one, check whether the reader recognizes when to open it.

Give the reviewer these instructions along with the task and page:

> Work only from the supplied guide. Leave the workspace and external tools closed. If you'd follow a guide link or open a collapsed note, ask me for it and say what you're looking for. Show what you would do for the task and what result you expect. Point to the words or example that led you there. If you had to guess, identify the decision and explain what you understood at that point.
>
> Even if you complete the task, flag any example you would have looked for under a different heading, or that makes an unrelated concept seem necessary. Name the example, say what you expected the section to teach, and explain where you would have looked or what you thought you had to do.

If the reader requests a linked page or a collapsed note, supply its reader-visible contents without coaching. The parent handles all file access. A fresh conversation clears inherited discussion; it does not restrict filesystem permissions.

## Use what the reader did

Compare the attempted task with the behavior you verified as the author. Trace a wrong step or unsupported guess back to the passage that prompted it. Fix the smallest thing that helps the reader proceed. This might mean removing a sentence that only makes sense to someone who saw the development discussion. Leave prose alone when the reader succeeds, their reasoning is grounded in the guide, and they identify no problem with the example’s placement or focus.

After a substantive correction, give the same task and revised page to a new reader with no history. Finish when the reader can take the intended step and explain it from the guide. If a needed prerequisite or product decision is outside the scope of the edit, report the specific gap.
