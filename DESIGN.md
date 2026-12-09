# DESIGN.md --- PT Panatek Mulya Sejahtera

## Premium Industrial Welding & Technical Equipment

> Design system and visual direction for the PT Panatek Mulya Sejahtera
> company profile website. This document defines the visual language,
> component styling, layout principles, and interaction direction. Use
> `sitemap.md` as the source of truth for page structure and content.

------------------------------------------------------------------------

## 1. Product Identity

**Business type:** Company profile, supplier of welding products and
technical equipment, and provider of welding-related services.

**Primary objectives** - Present Panatek as an established,
professional, and trustworthy industrial supplier. - Showcase welding
machines, technical equipment, tools, and building accessories through a
clear product catalog. - Communicate service capabilities, dealer
coverage, and after-sales support. - Encourage visitors to contact the
company or request a product quotation.

**Brand attributes**

`Premium` · `Industrial` · `Precise` · `Reliable` · `Modern` ·
`Professional`

The website should feel like an established industrial brand with a
refined digital presence. Avoid the appearance of a generic marketplace,
low-cost hardware store, or outdated industrial catalog.

## 2. Visual Direction

Combine the strongest visual characteristics of the supplied references:

### 2.1 Cinematic industrial presentation

-   Use large, immersive hero imagery featuring welding processes,
    industrial workshops, machinery, or technical environments.
-   Apply controlled dark overlays or gradients to keep text legible.
-   Use strong headline placement, concise supporting copy, and clear
    calls to action.
-   Treat the hero as a brand statement, not just a banner with text.

### 2.2 Refined corporate editorial layout

-   Use clean white and soft-neutral content areas with generous
    whitespace.
-   Alternate image-led sections, editorial text layouts, product grids,
    and dark feature panels.
-   Use asymmetric compositions selectively to create a premium
    editorial feel.
-   Keep content easy to scan, with clear hierarchy and concise copy.

### 2.3 Premium product presentation

-   Product photography should be prominent, sharp, and consistent.
-   Use elegant cards with restrained borders, soft shadows, and
    carefully controlled corner radii.
-   Show enough product information to support a decision without
    overcrowding each card.
-   Avoid excessive badges, decorative icons, gradients, and unnecessary
    UI elements.

### 2.4 Industrial credibility

-   Use real-world imagery of welding machines, tools, metal
    fabrication, workshops, technicians, and finished work.
-   Visuals should communicate precision, durability, safety, and
    technical expertise.
-   Avoid unrelated lifestyle imagery, generic office photography, and
    visuals that do not represent the welding industry.

**Overall direction:** cinematic and bold at the top, clean and
editorial through the content, and structured and conversion-focused in
product and contact sections.

## 3. Brand Color System

Source: **Graphic Standard Manual (GSM) PT Panatek Mulya Sejahtera**. The
three GSM colours are the brand; every other step below is a digital
extension of them (lighter or darker, same hue). Tokens live in
`css/tokens.css` as OKLCH.

  -----------------------------------------------------------------------
  Token                   Hex                     Usage
  ----------------------- ----------------------- -----------------------
  GSM Navy                `#1b3c73`               Primary brand colour,
  (`--color-brand`)                               buttons, headings, key
                                                  UI, logo

  GSM Copper              `#c27c3f`               Accent: primary CTA,
  (`--color-accent`)                              icons, active marks,
                                                  footer band

  GSM Black               `#231f20`               Primary text
  (`--color-ink`)

  Deep Navy               `#0a1a33` (approx.)     Hero overlay, dark
  (`--color-deep`)                                panels, footer

  Navy hover              `#24498a`               Navy button hover
  (`--color-brand-2`)

  Copper text             `#a8652c`               Copper text and icons
  (`--color-accent-2`)                            on light surfaces
                                                  (4.6:1 on white)

  Copper hover            lighter copper          Copper button hover
  (`--color-accent-3`)                            (keeps dark text
                                                  readable)

  Soft Copper             `#f8eee4`               Accent backgrounds,
  (`--color-accent-soft`)                         "Tanya Harga" pills

  Warm Grey               `#5d585a`               Secondary text
  (`--color-ink-2`)

  White / Off-white       `#FFFFFF` / `#F6F7F9`   Content surfaces
  -----------------------------------------------------------------------

Contrast notes: copper buttons carry dark navy text (5.2:1), never white
text (3.4:1). Copper as text on white uses the darker copper text step.

### Logo (GSM)

-   Files: `assets/brand/panatek-logo.svg` (official colours, for white or
    light surfaces) and `assets/brand/panatek-logo-white.svg` (reverse,
    all white, for navy, copper or black surfaces), both drawn from the
    official horizontal logo PDF.
-   Never recolour, re-type, redraw, stretch or rearrange the logo, and
    never drop a part of it (GSM "Inappropriate Logo Treatment").
-   Minimum size: horizontal logo 3 cm wide (113px); the site uses 44px
    tall (161px wide) in the nav, 40px on mobile, 64px in the footer.
-   Brand motif: the copper double band from the GSM pages closes the
    footer.

### Color application rules

-   Navy is the dominant brand color. It should establish trust and
    technical authority.
-   Copper is a controlled accent. Use it for primary action emphasis,
    small highlights, active indicators, and selected icons.
-   White and warm off-white should carry most content sections to
    maintain clarity.
-   Deep navy (a darker step of GSM navy) should be used for selected high-impact sections,
    especially the hero and footer.
-   Do not use orange as a large background across multiple sections.
-   Avoid neon blue, oversaturated gradients, and random colors outside
    the GSM palette.
-   Maintain accessible contrast for text, buttons, and interactive
    states.

## 4. Typography

**Font family: Gotham Pro (GSM typeface), set on the web in Montserrat.**

Gotham Pro is a commercial font, so the site loads Montserrat from Google
Fonts as its closest free stand-in. With a Gotham Pro web licence,
self-host the files and put "Gotham Pro" first in `--font-display` and
`--font-body`. Use one font family throughout the website. Establish hierarchy through
size, weight, line-height, and spacing rather than introducing
additional typefaces.

  Style               Desktop guideline Weight
  ----------------- ------------------- ----------
  Hero display                 60--76px 600--700
  H1                           48--60px 600--700
  H2                           36--44px 600--700
  H3                           22--28px 600
  H4                           18--20px 600
  Body large                       18px 400--500
  Body                             16px 400
  Small / caption              12--14px 400--500
  Button / label               14--16px 600

**Typography principles** - Use concise headlines with strong visual
hierarchy. - Keep paragraph line lengths comfortable and readable. - Use
medium or semibold weights for section headings. - Use uppercase labels
sparingly for eyebrow text and category indicators. - Avoid excessive
bold text inside paragraphs. - Do not use italic display typography as a
dominant style; keep the overall direction modern and technical.

## 5. Layout, Grid & Spacing

### Container

-   Maximum content width: `1280–1360px`.
-   Center the main content container.
-   Use consistent horizontal gutters across all pages.
-   Use a 12-column desktop grid where useful.

### Section spacing

-   Desktop section padding: approximately `96–136px` vertical.
-   Tablet section padding: approximately `72–96px`.
-   Mobile section padding: approximately `52–72px`.
-   Keep consistent spacing between headings, descriptions, cards, and
    CTAs.

### Layout principles

-   Allow the hero to use a wide, cinematic composition.
-   Use alternating section backgrounds to establish page rhythm.
-   Mix full-width image sections with constrained editorial content.
-   Product listing should use a consistent grid and image ratio.
-   Avoid making every section follow the same two-column or card-grid
    pattern.
-   Use whitespace intentionally; do not fill empty space with
    decorative elements without purpose.

## 6. Component Design System

All components should feel refined, premium, and consistent. Prefer
simple shapes, clear hierarchy, and subtle interaction feedback.

### 6.1 Navbar

-   Clean horizontal navigation with logo on the left.
-   Main navigation aligned to the right.
-   Primary CTA: **Minta Penawaran**.
-   Keep the header visually light and uncluttered.
-   Use a white or slightly translucent surface over light sections.
-   On dark hero imagery, ensure sufficient contrast through a suitable
    navbar surface.
-   Sticky behavior may be used with a subtle background and shadow
    after scrolling.
-   Dropdown menus should be compact, readable, and easy to navigate.

### 6.2 Buttons

**Primary button** - Navy background with white text. On dark surfaces (hero, dark panels, footer) the action button is white with copper text and a copper arrow disc. - Use copper for a
high-priority CTA variant when appropriate. - Medium-to-bold label
weight. - Rounded rectangle or restrained pill shape.

**Secondary button** - White or transparent background. - Navy border
and text. - Use on image sections or alongside primary actions.

**Text button** - Minimal treatment with a clear hover indicator or
arrow.

**Interaction** - Smooth color transition. - Small arrow movement on
hover. - Avoid exaggerated scaling, glow, or bounce effects.

### 6.3 Product Cards

-   Product image is the main visual anchor.
-   Use a consistent image container and aspect ratio.
-   Include product name, brand/category, short description, and
    relevant technical highlight.
-   CTA: **Lihat Detail** or **Tanya Harga**.
-   Use white surfaces, subtle border, and restrained shadow.
-   Hover may apply a subtle image zoom or card elevation.
-   Do not display invented prices, ratings, stock status, or
    specifications.

### 6.4 Product Detail Elements

-   Clear product title and brand identity.
-   Large product image or gallery.
-   Technical specifications in a structured table or grouped
    specification list.
-   Separate product benefits and applications.
-   Model / variant selector when product data supports it.
-   Related products displayed in a consistent card system.
-   Prominent quotation CTA.

### 6.5 Service Cards

-   Use relevant workshop, welding, repair, or fabrication imagery.
-   Include service title, concise explanation, and detail link.
-   Use image-led cards or dark feature cards for visual variation.
-   Keep icon usage minimal and consistent.

### 6.6 Brand / Partner Logo Strip

-   Present logos in a clean horizontal row or responsive grid.
-   Use consistent visual height and spacing.
-   Preserve original logo proportions.
-   Use grayscale treatment only if it does not reduce brand
    recognition.

### 6.7 Statistics / Trust Indicators

-   Use large, clear figures and short labels.
-   Keep the layout compact and aligned.
-   Use only verified company data.
-   Avoid decorative charts or counters that do not communicate
    meaningful information.

### 6.8 Editorial / About Section

-   Use a split composition with photography on one side and concise
    company information on the other.
-   Images should feel authentic and relevant to the company.
-   Use a small eyebrow label, clear heading, short paragraph, and
    contextual CTA.

### 6.9 FAQ

-   Use a clean accordion pattern.
-   Clear question labels and readable answer spacing.
-   Only one subtle indicator icon is needed.
-   Ensure keyboard and touch accessibility.

### 6.10 Forms

-   Use clear field labels above inputs.
-   Inputs should have consistent height, border, radius, and focus
    state.
-   Keep the quotation form short and easy to complete.
-   Provide visible validation and submission feedback.
-   Do not use placeholder text as the only field label.

### 6.11 Badges & Labels

-   Use compact pill labels for product categories, brands, or section
    identifiers.
-   Prefer soft blue, soft orange, or neutral surfaces.
-   Avoid stacking multiple badges on one card.

### 6.12 Footer

-   Use deep navy background.
-   Include logo, short company description, navigation, product links,
    contact details, and social links.
-   Use white text with muted blue-gray supporting text.
-   Copper may highlight important links or contact actions.
-   Keep columns aligned and spacing generous.

## 7. Image & Art Direction

### Image subjects

Prioritize authentic and high-quality imagery of: - Welding machines and
inverter / transformer welding equipment. - Welding processes and
controlled welding sparks. - Welding electrodes, wire, cutting tools,
and technical accessories. - Technicians or welders using appropriate
personal protective equipment. - Metal fabrication, industrial
workshops, and finished metal structures. - Product close-ups that show
materials, controls, details, and build quality. - Dealer, service,
warehouse, and distribution activities when relevant.

### Photography treatment

-   **Hero:** cinematic wide image, strong subject, controlled contrast,
    dark navy overlay or gradient.
-   **Products:** clean and sharp product photography with minimal
    distraction.
-   **Services:** authentic documentary-style workshop photography.
-   **Company profile:** real facilities, team, distribution, and
    company activities.
-   **Project imagery:** show process and finished output where
    available.

### Asset rules

-   Prioritize assets supplied by the company.
-   Do not use unrelated lawn care, landscaping, gardening, or generic
    lifestyle imagery.
-   Avoid visibly inaccurate machinery, fabricated product details, and
    unsafe welding scenes.
-   When using human subjects, show realistic industrial workwear and
    appropriate safety equipment.
-   Keep image treatment consistent across the website.

## 8. Page Composition Principles

The exact page and section structure must follow `sitemap.md`. This
section describes how those sections should be visually expressed, not a
replacement for the sitemap.

### Home

-   Cinematic hero with strong headline and quotation CTA.
-   Trust indicators close to the hero.
-   Brand and product highlights with clean logo and product
    presentation.
-   Company introduction using editorial image-and-text composition.
-   Product and service cards with clear hierarchy.
-   Dealer / service coverage section that communicates reach and
    support.
-   Article preview, concise FAQ, and final quotation CTA.

### About

-   Company story presented through editorial layouts.
-   Timeline or milestone composition for company history.
-   Clear visual separation between company profile, vision and mission,
    brand portfolio, contribution, and gallery.

### Product listing

-   Clear page introduction.
-   Category and brand navigation that is easy to scan.
-   Consistent product grid.
-   Product cards should prioritize product image, name, brand, and
    detail action.

### Product detail

-   Product image and key identity above the fold.
-   Specifications must be easy to compare and scan.
-   Benefits, applications, variants, related products, and quotation
    action should have clear separation.

### Dealer & Service Center

-   Map and location information should be the main focus.
-   Service center locations should be easy to identify.
-   Warranty, after-sales, and dealer partnership content should use
    clear supporting sections.

### Article listing and detail

-   Editorial layout with readable typography.
-   Category navigation and article cards should be consistent.
-   Article detail should prioritize reading comfort, table of contents,
    and relevant product links.

### Contact

-   Contact information should be immediately visible.
-   Quotation form should be clear and approachable.
-   WhatsApp and map actions should be easy to find.

## 9. Motion & Interaction

Motion should support clarity and give the website a premium feel
without becoming distracting.

-   Hero: subtle image reveal, gentle scale, or controlled entrance
    animation.
-   Section reveal: light fade-up with restrained movement.
-   Product cards: subtle image zoom and small elevation on hover.
-   Buttons: smooth color transition and minor arrow movement.
-   Navbar: subtle surface transition on scroll.
-   Editorial imagery: optional restrained parallax on large image
    sections.
-   Stagger: use only for related card groups or lists.
-   Use consistent easing and timing across the website.
-   Respect `prefers-reduced-motion`.
-   Avoid excessive scroll-jacking, cursor effects, constant floating
    objects, aggressive parallax, and long entrance animations.

## 10. Responsive Behavior

### Desktop

-   Preserve the editorial composition and generous whitespace.
-   Use wide hero imagery and multi-column product grids.
-   Maintain clear alignment and visual balance.

### Tablet

-   Reduce heading sizes and section spacing.
-   Simplify multi-column compositions.
-   Use two-column product grids where appropriate.
-   Ensure dropdowns and navigation remain usable.

### Mobile

-   Prioritize readability and clear CTA placement.
-   Use an intentional image crop that keeps the main subject visible.
-   Stack editorial layouts vertically.
-   Use one or two product columns depending on available width.
-   Make technical specifications readable without horizontal overflow.
-   Use a compact navigation pattern.
-   Ensure touch targets are comfortable.
-   Avoid fixed elements that cover important content.

## 11. Content & UX Principles

-   Use professional, concise, informative Indonesian copy unless
    another language is requested.
-   Explain technical products in language that is clear to the intended
    customer.
-   Keep headings specific and meaningful.
-   Every section should have one clear communication purpose.
-   Use consistent CTA language: **Lihat Produk**, **Lihat Detail**,
    **Tanya Harga**, **Minta Penawaran**, and **Hubungi Kami**.
-   Do not invent company claims, certifications, customer logos,
    testimonials, product specifications, or performance figures.
-   If information is unavailable, use clearly marked content
    placeholders for later replacement.
-   Keep product and service information distinct and easy to
    understand.

## 12. Design Dials

-   **ENERGY: 2/3** --- confident and bold through cinematic industrial
    imagery, strong typography, and controlled orange accents. Premium
    and authoritative, never loud.
-   **RHYTHM: 3/3** --- dynamic editorial pacing through alternating
    dark and light sections, varied image compositions, product grids,
    logo strips, and asymmetrical layouts. Maintain clear breathing
    space.
-   **MOTION: 2/3** --- polished and smooth through image reveals,
    subtle parallax, card hover transitions, and restrained
    micro-interactions. Motion must never compete with content.

## 13. Design Quality Checklist

-   [ ] Website feels like a premium, established industrial brand.
-   [ ] Original Panatek logo is preserved.
-   [ ] Navy and orange palette is applied consistently.
-   [ ] Montserrat (stand-in for GSM Gotham Pro) is the only font family.
-   [ ] Hero has strong imagery, clear headline, and visible CTA.
-   [ ] Product photography is relevant, sharp, and consistent.
-   [ ] Product cards are elegant and easy to scan.
-   [ ] Section compositions have visual variation without losing
    consistency.
-   [ ] Information density is informative but not crowded.
-   [ ] Technical specifications are structured and readable.
-   [ ] All content and section order follow `sitemap.md`.
-   [ ] No unsupported company or product claims are introduced.
-   [ ] Responsive layouts work across desktop, tablet, and mobile.
-   [ ] Motion is smooth, restrained, and performance-conscious.
-   [ ] All interactive elements have clear hover, focus, and active
    states.
