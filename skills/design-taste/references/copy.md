# Copy on the screen

Text is part of the design. Long, vague or machine-sounding text makes a good layout look cheap.

## Length

- One idea per line. Headlines up to about 22 characters on mobile cards, explanations up to about 70.
- Cut subtitles and explanations nobody needs. "A pile of information" is a defect, not thoroughness.
- Button text is large and short. If it does not fit, shorten the words, never shrink the font.
- Headlines break by meaning into at most two lines, never with a single word left on the second line, never hyphenated.

## Words

- Plain everyday words, no jargon. Say what the person gets, not what the product is.
- Buttons are a verb plus an object: "Send invoice", "Save changes", "Add card". Never "Submit", "OK", "Click here".
- Errors say what happened and how to recover: "Card declined. Try another card or contact your bank." Never "Oops" or "Something went wrong".
- Empty states say why it is empty and what to do next.
- Banned filler: unlock the power, seamless, elevate, empower, supercharge, next-level, revolutionize, welcome to the future.
- Only true claims: no feature the product does not have, no "delivery" for digital goods, no numbers that will go stale, no promises nobody measured.
- Never write about fees, commissions or what the company earns in marketing copy unless the brief asks.

## Punctuation

- Hyphen only. No em dash, no en dash, no Unicode arrows anywhere: UI, content, docs, prompts.
- Quotes and apostrophes follow the language and the project: Russian and Uzbek UI text uses the project's chosen marks; never impose your own. Check the existing strings before typing new ones.
- No exclamation marks in system messages. No ALL CAPS sentences.

## Language

- Every string comes from i18n or a content file, never hardcoded in a component.
- Write natively in each language; never calque one language into another. Jokes and calls to action are adapted by meaning.
- Use the spelling the audience reads today (for Uzbek, ask which alphabet the product uses).
- Test the longest language in every button, tab and label.

## Tone

- Short, direct, polite. No apologies, no flattery, no "we are happy to".
- Address the user consistently (formal or informal, as the project decided), everywhere including buttons and notifications.
