# Interface design: Core pack

Use this pack when building or reviewing anything people look at: a website, landing page, dashboard, app screen, or redesign. The Frontend domain asks whether the UI is built correctly; the Product/UX domain asks whether the flow works; this pack asks whether the screen communicates — what the eye lands on, whether it looks deliberate, and whether a first-time visitor understands it without effort.

Visual work is not verified until it has been rendered and looked at. Reading the CSS is not checking the design: take a screenshot at each target width and judge the image, not the code.

## Can a first-time visitor tell what this is and what to do next?

**Default answer pattern:** Within five seconds of landing, a new visitor should be able to say what this is, who it is for, and what the one next action is. Lead with a plain-language headline that names the outcome, not the technology, and one primary call to action. Cut every word that does not serve those three answers — then cut again.

**Tradeoffs:** Saying one thing clearly means not saying the other nine things the team is proud of. Those move below the fold or onto other pages.

**Anti-patterns:** A clever or abstract headline that needs the subheading to explain it. Three competing calls to action of equal weight. A hero section of marketing adjectives ("powerful", "seamless", "next-generation"). Leading with the stack instead of the outcome.

**Escalate when:** The positioning itself is undecided — who the page is for and what it promises is a product and business decision, not a layout one. Pair with `product-discovery` if the audience is unproven.

**Verify:** Show only the first screen, at desktop and phone width, to someone (or a fresh agent with no context) for five seconds. Ask what it is, who it is for, and what they would click. Any wrong answer is a design failure, not a reader failure.

## What should the eye land on first?

**Default answer pattern:** Each screen has one focal point, then a clear second and third level. Build hierarchy with weight, colour, and space — not size alone. De-emphasize secondary content (lighter colour, smaller weight) instead of making the primary content louder.

**Tradeoffs:** Strong hierarchy forces a ranking. Stakeholders whose content becomes secondary will notice, and the ranking has to be defended.

**Anti-patterns:** Everything bold, so nothing is. Hierarchy built only from font size, producing a page of shouting headings. Primary and secondary buttons styled identically. Labels as prominent as the values they label.

**Escalate when:** Two items genuinely compete for primary and the choice depends on a business priority — which goal the screen serves is an authority decision.

**Verify:** Blur or squint at a grayscale screenshot. Name the first, second, and third thing you see. If the order differs from the intended priority, or two things tie for first, the hierarchy is wrong.

## Do spacing and type come from a scale?

**Default answer pattern:** Define a spacing scale (for example a 4- or 8-pixel base: 4, 8, 12, 16, 24, 32, 48, 64) and a type scale of roughly six to eight sizes before styling, and draw every value from them. Start with more white space than feels necessary, then remove it; group related elements by putting less space between them than between groups.

**Tradeoffs:** A scale occasionally forbids the exact value that would look perfect in one spot. Consistency across hundreds of spots is worth more than perfection in one.

**Anti-patterns:** Values chosen by eye per component (13px here, 15px there, 17px elsewhere). Equal spacing everywhere, so nothing visibly groups. Cramming content to fit "above the fold". Line length running past roughly 75 characters for body text.

**Escalate when:** The project already has a design system or brand guidelines with their own scale — follow it rather than inventing one; changing it is the brand owner's call.

**Verify:** List the distinct font-size, margin, padding, and gap values in the stylesheet or design tokens. Every value should be on the scale; count and fix the outliers.

## Does colour carry meaning, and does it pass contrast?

**Default answer pattern:** Use a small palette: a range of neutrals for most of the interface, one primary brand colour for actions, and semantic colours for success, warning, and danger, each with predefined lighter and darker shades. Text meets WCAG 2.2 contrast: 4.5:1 for normal text, 3:1 for large text, and 3:1 for UI component boundaries and meaningful graphics. Never use colour as the only signal.

**Tradeoffs:** Accessible contrast rules out some fashionable low-contrast palettes, light grey body text in particular.

**Anti-patterns:** Grey text on a coloured background. Placeholder or disabled text too faint to read. Red/green alone distinguishing error from success. A new colour invented for each new component. Brand colour used for both actions and decoration, so nothing reads as clickable.

**Escalate when:** Brand colours fail contrast. Adjusting the brand palette is the brand owner's decision; the engineering default is to keep the hue and adjust lightness for text and controls, and to flag it.

**Verify:** Run a contrast checker on every text/background pair, including hover, focus, disabled, placeholder, and dark mode if present. View a grayscale screenshot and confirm every state is still distinguishable.

## Is this a new component or an existing one?

**Default answer pattern:** Reuse the components and design tokens the codebase already has. The same thing looks and behaves the same everywhere: one button hierarchy, one input style, one card style. Add a new variant only when an existing one genuinely cannot express the need, and add it to the shared set, not inline.

**Tradeoffs:** Reuse sometimes means accepting a component that is slightly wrong for one screen. Inline one-offs feel faster and cost more every time anyone touches the interface later.

**Anti-patterns:** Three button styles that mean the same thing. Overriding a component library's styles inline per page. Copy-pasting a component and changing one value. A "temporary" style that becomes permanent.

**Escalate when:** The project has no design system and is long-lived or team-owned — adopting or building one is a decision with lasting cost. For a one-off page, the default is the existing library's defaults.

**Verify:** Inventory the buttons, inputs, cards, and headings across the changed screens. Each should map to one shared component or token set; list any that do not.

## Does it follow the conventions users already know?

**Default answer pattern:** Users spend most of their time on other sites and expect yours to work the same way. Use established web and platform conventions for navigation, links, forms, icons, and controls. Spend novelty only where the product actually differentiates.

**Tradeoffs:** Convention can look generic. A distinctive look belongs in typography, colour, imagery, and content — not in reinvented controls that users must learn.

**Anti-patterns:** Links that do not look clickable, or non-links that do. Custom dropdowns, scrollbars, or date pickers that break keyboard and screen-reader behaviour. Placeholder text used as the only field label. Icons without labels for anything but the most universal actions. A hamburger menu hiding a handful of desktop links.

**Escalate when:** A convention conflicts with a deliberate product or brand differentiator — whether the novelty is worth the learning cost is a product call.

**Verify:** Land on any inner page cold and answer: what site is this, what page am I on, where can I go, and what can I do here? Then complete the main task with keyboard only.

## Was the layout designed for each screen size, or just squeezed?

**Default answer pattern:** Decide what matters most on a small screen first, then design how the layout changes at each breakpoint rather than letting it collapse by accident. Content reflows at 320 CSS pixels wide without horizontal scrolling, works at 200% zoom, and interactive targets are at least 24×24 CSS pixels (WCAG 2.2 AA), with primary touch targets nearer 44.

**Tradeoffs:** Designing each breakpoint deliberately takes more time than one fluid layout. It is the only way to control what the majority of visitors on phones actually see first.

**Anti-patterns:** Desktop layout shrunk until it fits. Tables and wide content that force sideways scrolling. Fixed headers or chat widgets covering half a phone screen. Hover-only interactions with no touch equivalent. Layouts that break with long names, translated text, or real content instead of lorem ipsum.

**Escalate when:** Supported devices and browsers are unknown and the audience matters — which devices to support is a product decision; the default is current evergreen browsers at phone, tablet, and desktop widths.

**Verify:** Screenshot at 320, 768, 1280, and 1920 pixels wide, plus 200% zoom. Repeat with the longest realistic content. Every width should have an intended layout, not an accidental one.
