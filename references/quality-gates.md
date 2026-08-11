# Website Quality Gates

Use the gates that apply to the chosen stack. Record `pass`, `fail`, or `not run`; absence of a tool is not a pass.

## Functional

- Main route and every linked route render without a fatal error.
- Navigation, logo/home link, primary CTA, secondary CTA, and footer links go somewhere honest.
- Forms have validation and a real submission path, or are replaced with an explicit contact action.
- There are no dead buttons, fake controls, placeholder routes, or uncaught console errors.

## Responsive

- Inspect at least one compact mobile viewport near 375 px and one desktop viewport near 1440 px when browser tooling exists.
- Check navigation collapse, hero wrapping, grids, cards, tables, media cropping, long words, horizontal overflow, and sticky/fixed elements.
- Keep readable line lengths and comfortable touch targets. Critical actions must remain visible and reachable.

## Accessibility

- Use semantic landmarks and a logical heading order.
- All controls are keyboard reachable and have visible focus.
- Images have meaningful alternative text or are correctly decorative.
- Inputs have labels; error feedback is understandable without color alone.
- Text and controls maintain usable contrast.
- Honor `prefers-reduced-motion`; avoid autoplay or flashing content.

## Content and conversion

- The first screen states what this is, who it is for, the outcome, and the main action.
- Section order answers: why care, why trust, how it works, why this option, what next.
- Claims can be traced to user-provided facts or conservative synthesis.
- The page has one dominant CTA phrase and destination.
- Mobile copy does not become repetitive or excessively long.

## Visual quality

- The site has one coherent design direction rather than a collection of unrelated effects.
- Typography, spacing, radii, borders, color, imagery, and interaction states form a small consistent system.
- Motion explains hierarchy or state. Remove motion that exists only to impress.
- Use real or intentionally abstract visuals; do not pass generic gray boxes off as finished design.

## Technical and metadata

- Run the applicable build and existing lint, typecheck, and test scripts.
- Set a specific page title and description, canonical/OG data when the final domain is known, favicon/icon assets when available, and sensible language/viewport metadata.
- Avoid unnecessary dependencies, oversized media, blocking font chains, secret values, and obvious layout shifts.
- Keep deployment-specific assumptions out of local code unless the target platform is known.
