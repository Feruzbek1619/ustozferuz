# Working with references

A studio owner who sends 1,300 reference images and 500 links over a few months is not being fussy. References are how a designer says "this level, not lower". An agent that builds from memory instead produces the average of everything it has seen, and the average is exactly the generated look.

## The method

1. **Collect before drawing.** For every screen or block, one or more shipped examples from top products. Many at once is normal: 5 to 15 images or links for one product.
2. **Read everything the owner sent.** Every image, link, Figma kit and video in the task pack, before the first screen. Videos and playable demos are watched, not skipped: motion and feel are part of the reference.
3. **Write it down** in `docs/REFERENCES.md`:

   ```
   | screen or block | reference (product, link) | take | do not take |
   | home | App X, link | card order, hero size, button style | colours, illustrations |
   ```

4. **Copy the structure exactly, then swap the content.** Section order, proportions, sizes, spacing, states and behaviour are taken as they are. Colours, fonts, texts, photos and the product's own signature are ours. "Exactly like this, in our colours and our words, with our twist."
5. **Never take** logos, characters, illustrations, texts or brand photos. Structure and manner are free to learn from; artwork is not.
6. **Prove it.** "Same as the reference" is claimed only with a side-by-side screenshot at the same width. Without it, say "based on".
7. **Two key screens first,** shown next to their references. The rest after a yes.
8. **Variants when the direction is open:** two or three options built from different references, so the owner picks instead of describing.

## Where to look, by kind of work

Use what the project has access to; a connected screen-gallery tool comes first because it shows real shipped flows, not concept shots.

| Work | First | Then |
|---|---|---|
| Mobile app screens and flows | scrn.gallery, Mobbin, Refero | App Store and Google Play top charts of the category, screensdesign.com |
| Paywalls and onboarding | scrn.gallery, Mobbin | paywall libraries of subscription tools, top grossing apps |
| Dashboards and admin panels | Figma Community dashboard kits, Refero | Stripe, Linear, Vercel dashboards; case studies of dashboard designers |
| Landing pages | Land-book, Godly, Awwwards | Framer templates, pricingpages.design, cta.gallery |
| UI components and motion | 21st.dev, shadcn/ui, Magic UI, Aceternity, HeroUI | transitions.dev, designbookmark, Emil Kowalski's articles |
| Mobile games | YouTube Playables, store top charts | gameuidatabase, published game UI kits |
| Branding, posters, ads | Behance, Pinterest | competitors' ad libraries, Dribbble |
| Icons and illustration | the product's own set, Figma Community packs | licensed icon libraries |

Shot galleries (Dribbble, Behance, Pinterest) are mood, not structure: concept shots often ignore real content, states and code. Structure comes from shipped products.

## Choosing references

- **Shipped and successful** beats beautiful and unbuilt.
- **This year** beats what the model remembers. "It looks like the 90s" is what happens otherwise.
- **The market the product competes in.** If the product must look as good as the best global apps, take references from the strongest markets, not only from local competitors. Ask the owner which markets set the bar.
- **The same register** (see `design-taste` section 1): a calm banking cabinet takes references from serious tools, a party game from top casual games.
- **The same density of content:** a reference with three words per card says nothing about a card that must hold a price, a status and a date.

## When the owner sends a reference

- "Like this" means the structure and the level. Ask nothing; build it and show it side by side.
- "Exactly like this" means section order, proportions and states 1:1, our content.
- "I like this style" (posters, logos, 3D) means a style sheet for the image model built from it (see `visual-assets`), then samples.
- A screenshot of our own product with a red mark means "fix this kind of problem", everywhere it occurs.
- A video of a competitor means "study how it behaves": timing, transitions, feedback, sound.

## Figma as the reference

When an approved Figma file exists, it is the truth: exact texts, numbers, spacing, states and transitions, pixel-perfect. Read variables and components from the file instead of guessing values. Anything the file lacks (a state, a breakpoint, an icon) goes to a gaps list for the owner, not into improvisation.
