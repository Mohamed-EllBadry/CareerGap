# Frontend — draft learning order (v1, for review)

**Source:** snapshot of `https://roadmap.sh/api/v1-official-roadmap/frontend` (2026-12-07)
**Lesson boxes:** 120 (`topic` + `subtopic`) · **Non-lesson boxes ignored:** 36 (titles, sections, buttons, labels)
**Edges used:** 58 between lessons (24 solid) + layout position + badges
**Loops:** none in this track
**Version note:** this draft follows the live API snapshot. An older PDF of the roadmap is missing the AI section and contains topics that no longer exist on the live page; those are deliberately not included.

> This is a **draft to correct**, not a final curriculum. The arrows in the data are incomplete (most topics have no arrow), so vertical position and badges were used to fill gaps.
>
> Markers: `[rec]` = personal recommendation · `[alt]` = alternative option · `[optional]` = learn anytime / order not strict.

---

## Stage 1 — Web foundations (start here)

1. **Internet**
   - How does the internet work?
   - What is HTTP?
   - What is Domain Name?
   - What is hosting?
   - DNS and how it works?
   - Browsers and how they work?
2. **HTML** *(summary box — full lessons in the `html` track, 88 boxes)*
3. **CSS** *(summary box — full lessons in the `css` track, 104 boxes)*
4. **JavaScript** *(summary box — full lessons in the `javascript` track, 126 boxes)*

> HTML, CSS and JavaScript are one summary box each in this track. Their order comes from vertical position only — there are no arrows between them.
5. **Version Control**
   - Git `[rec]`
6. **VCS Hosting**
   - GitHub `[rec]`
   - GitLab `[alt]`
7. **Package Managers**
   - npm `[rec]`
   - pnpm `[alt]`
   - yarn `[alt]`
   - Bun `[alt]`

**Checkpoint:** you can build modern vanilla-JS frontend applications.

---

## Stage 2 — Styling and your first framework

Order: **CSS first, then a framework.**

8. **CSS Frameworks**
   - Tailwind `[rec]`
9. **Learn a Framework** (pick one path)
   - React `[rec]`
   - Vue.js `[alt]`
   - Angular `[alt]`
   - Svelte `[alt]`
   - Solid JS `[alt]`

> The page puts CSS Frameworks above Learn a Framework, so they are sequential here. There is no direct arrow between them; the solid chain is Package Managers → CSS Frameworks, and the main path resumes at Learn a Framework.

---

## Stage 3 — AI in development

The page splits into a **main spine** and a **right-side branch**.

**Main spine** (solid arrows):

10. **AI Assisted Coding**
    - Claude Code `[rec]`
    - Cursor `[alt]`
    - Copilot `[alt]`
    - Antigravity `[alt]`
11. **Prompting Techniques** *(content title: "Prompt Engineering")*
12. **Agents**
13. **MCP** *(positioned after Agents; no arrow in the data)*
14. **Skills**
15. **Implementing AI**
    - Gemini
    - OpenAI
    - Anthropic

**Side branch — "AI in Development"** (branches right off Learn a Framework; can be learned in parallel):

16. **Learn the Basics**
    - How LLMs work
    - AI vs Traditional Coding
    - Applications
17. **AI practices**
    - Code Reviews
    - Refactoring
    - Docs Generation

**Side links** (buttons, not lessons):

- **Prompt Engineering** → separate roadmap
- **AI Agents Roadmap** → separate roadmap

> `Prompting Techniques` is a lesson (its content title is "Prompt Engineering"), while the `Prompt Engineering` button is only a link to the dedicated roadmap. Same name, different form.

After this, the page moves to **Advanced Frontend** → Stage 4.

---

## Stage 4 — Professional tooling and security

18. **Linters & Formatters**
    - Prettier `[rec]`
    - ESLint `[rec]`
    - Biome `[alt]`
19. **Module Bundlers**
    - Vite `[rec]`
    - esbuild `[rec]`
    - SWC `[alt]`
    - Rollup `[alt]`
    - Parcel `[alt]`
    - Rolldown
20. **Auth Strategies**
21. **Testing**
    - Vitest `[rec]`
    - Playwright `[rec]`
    - Jest `[alt]`
    - Cypress `[alt]`
22. **Web APIs**
23. **Web Security**
    - CORS `[rec]`
    - HTTPS `[rec]`
    - CSP `[rec]`
    - OWASP Risks `[rec]`

**Checkpoint:** intermediate-level frontend developer.

---

## Stage 5 — Rendering, frameworks, and shipping

24. **Framework + meta-framework paths** (pick one path)
    - React path: React → Next.js / TanStack Start / react-router / Astro
    - Vue path: Vue.js → Nuxt.js
    - Angular path: Angular
    - Svelte path: Svelte → SvelteKit
    - (the page repeats React/Vue/Angular/Svelte here on purpose — keep them as **SSR options**, not merged into Stage 2)
25. **SSR**
26. **SSG**
    - Astro `[rec]`
    - Next.js `[rec]`
    - Nuxt.js `[alt]`
    - Vuepress `[alt]`
    - Eleventy `[alt]`
27. **Type Checkers**
28. **Deployment**
    - GitHub Pages `[rec]`
    - Vercel `[alt]`
    - Cloudflare `[rec]`
    - Netlify `[alt]`
    - Render `[alt]`
    - Railway `[alt]`
29. **Design Systems**

---

## Stage 6 — Performance, platform, accessibility

30. **Performance**
    - Lighthouse `[rec]`
    - DevTools Usage `[rec]`
    - Service Workers `[rec]`
    - Cache-Control `[rec]`
    - Streamed Responses `[rec]`
31. **Web Components**
    - HTML Templates `[optional]`
    - Custom Elements `[optional]`
    - Shadow DOM `[optional]`
32. **GraphQL** `[rec]`
    - Apollo `[rec]`
    - Relay Modern `[alt]`
33. **Accessibility**
34. **PWAs** `[optional]`

---

## Stage 7 — Beyond the browser (optional)

35. **Desktop Apps**
    - Electron `[rec]`
    - Tauri `[rec]`
    - Flutter `[alt]`
36. **Mobile Apps** `[optional]`
    - React Native `[rec]`
    - Flutter `[alt]`
    - Ionic `[alt]`

---

## Answers used (checked against the live page / API)

1. **Testing vs Web APIs** — ✅ Testing (y≈1853) comes before Web APIs (y≈2077). The solid chain is Auth → Testing → checkpoint → Web APIs.
2. **AI in Development** — ✅ AI follows Learn a Framework. Main spine: AI Assisted Coding → Prompting → Agents → MCP → Skills → Implementing AI. "AI in Development" is a side branch holding Learn the Basics + AI practices.
3. **CSS Frameworks vs Learn a Framework** — ✅ CSS Frameworks first, then Learn a Framework (page order). The data has no direct arrow between them, but this is the reading order.
4. **Framework repeat** — ✅ Kept as SSR options. The live page repeats React/Vue/Angular/Svelte in the SSR/SSG area.
5. **Default framework** — ✅ React, because the live page marks it "Personal Recommendation"; the others are "Alternative Option".
6. **PDF-only items** — ❌ Not added. Qwik, BEM, Sass/PostCSS, CSS-in-JS, Web Sockets/SSE/Location, PRPL/RAIL, JWT/OAuth/SSO etc. are not in the live frontend graph. They belong to an older version of the roadmap.

No open questions on the frontend order right now.
