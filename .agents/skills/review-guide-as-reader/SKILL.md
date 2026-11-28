---
name: review-guide-as-reader
description: Review a data-joinery guide with two fresh readers. One attempts the task and one teaches back the purpose of the features and critiques the page's flow and length. Use when drafting or revising a lesson, or when asked to review a guide page from its reader's perspective. Skip spelling and formatting fixes.
---

# Review a guide page as a reader

Before drafting, write down one realistic task the reader should be able to do after reading the page. For an existing draft, derive the task from the lesson's purpose. Describe the reader's starting point and desired outcome in words they could use before learning the lesson. Keep your expected solution private.

## Give two fresh readers the page

Spawn two independent sub-agents with `fork_turns="none"`. Give each the same current reader-facing page with its headings, links, tab labels, code and output. Use the rendered draft or expand its snippet includes yourself. Include enough surrounding material to read the lesson in context. Keep the diff, author commentary, conversation history and the other reader's findings private.

Show collapsed admonitions by title only, where they appear on the page. Tell both readers to work only from the supplied guide and leave the workspace and external tools closed. If they would follow a link or open a note, ask them to say what they are looking for and supply its reader-visible contents without coaching. The parent handles all file access.

## Ask one reader to attempt the task

Give this reader the task and ask:

> Show what you would do and what result you expect. Point to the words or example that led you there. If you had to guess, identify the decision and explain what you understood at that point.
>
> Even if you complete the task, flag any example you would have looked for under a different heading, or that makes an unrelated concept seem necessary. Name the example, say what you expected the section to teach, and explain where you would have looked or what you thought you had to do.

If the task needs guidance inside a collapsed note, check whether the reader recognizes when to open it.

## Ask the other reader to teach it back

Give this reader the page alone, withholding the task, intended takeaways and feature list. Start with one open prompt and wait for their answer:

> Imagine a teammate asks what you learned from this page. In your own words, what problem would you reach for it to solve? Walk them through the features you took away, when you would use each one, and why. If a feature's purpose was unclear to you, say where you lost the thread.

Keep that first answer as evidence of what came through unaided. Then ask about their reading experience:

> What use case did you expect from the opening? Where did you have enough information to handle it? Walk me through any point where you needed a later explanation sooner, or had to read about a special case before you understood the usual one.
>
> Which passage, if any, would you shorten, move or skip on a second read? Point to the heading or words and explain what you would still need to know if it changed. If the order and detail worked for you, say what helped.

## Use both accounts to revise the page

Compare the attempted task with the behavior you verified. Compare the teach-back with the purpose of each feature the page sets out to teach. If the reader missed one, return to the passage and check what reason it gives for using that feature. Trace a misunderstanding or a detour to specific wording, an example or its placement before editing.

Make the smallest change that addresses the difficulty. For example, if an optional variation obscured the usual case, move it after the first usable example. Keep prerequisites and warnings where readers need them. Leave passages alone when the readers' accounts support their purpose and placement.

After a substantive correction, repeat the affected review with a fresh reader. Finish when the task reader can explain their solution from the guide, the teach-back conveys why someone would use the features taught, and neither account reveals a remaining obstacle in the page's order or level of detail. Report any specific gap that needs a prerequisite or product decision outside the edit.
