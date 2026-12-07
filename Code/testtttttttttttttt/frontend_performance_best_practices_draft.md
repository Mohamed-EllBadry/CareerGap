# Frontend Performance — best-practice checklist draft (validation sample)

**Source:** live `roadmap.sh/api/v1-official-roadmap/frontend-performance-best-practices`.
**Why this track:** it is a best-practice track, so it should be a **checklist, not a learning sequence**.

**Stats:** 3 checklist groups, 40 checklist items, 0 content-to-content edges.

**Reading rule used here:** best-practice tracks have no arrows and no required order. The groups are **priority tiers**. Items inside a tier can be done in any order.

---

## High Priority (19 items)

- [ ] Keep your page weight < 1500 KB (ideally < 500 kb)
- [ ] Keep your page load time < 3 seconds
- [ ] GZIP / Brotli compression is enabled
- [ ] Minimize HTTP Requests
- [ ] Compress your images / keep the image count low
- [ ] Set HTTP cache headers properly
- [ ] Keep the Time To First Byte < 1.3 seconds
- [ ] Non Blocking JavaScript: Use async / defer
- [ ] Minify your JavaScript
- [ ] Minified CSS - Remove comments, whitespaces etc
- [ ] Inline the Critical CSS (above the fold CSS)
- [ ] CSS files are non-blocking
- [ ] Use HTTPs on your website
- [ ] Choose your image format appropriately
- [ ] Avoid requesting unreachable files (404)
- [ ] Serve files from the same protocol
- [ ] Minimize number of iframes
- [ ] Avoid the embedded / inline CSS
- [ ] Analyse stylesheets complexity

---

## Medium Priority (13 items)

- [ ] Minified HTML - Remove comments and whitespaces
- [ ] Use Content Delivery Network
- [ ] Prefer using vector image rather than bitmap images
- [ ] Set width and height attributes on images (aspect ratio)
- [ ] Avoid using Base64 images
- [ ] Offscreen images are loaded lazily
- [ ] Ensure to serve images that are close to your display size
- [ ] Avoid multiple inline JavaScript snippets <script>
- [ ] Keep your dependencies up to date
- [ ] Check for performance problems in your JavaScript files
- [ ] Service Workers for caching / performing heavy tasks
- [ ] Cookie size should be less than 4096 bytes
- [ ] Keep the cookie count less than 20

---

## Low Priority (8 items)

- [ ] Pre-load URLs where possible
- [ ] Concatenate CSS into a single file
- [ ] Remove unused CSS
- [ ] Use WOFF2 font format
- [ ] Use preconnect to load your fonts faster
- [ ] Keep the web font size under 300kb
- [ ] Prevent Flash or Invisible Text
- [ ] Keep an eye on the size of dependencies

---

## Side panel — tools, not checklist items

The page has a separate **Performance Tools** area with links:

- Page Speed Insights
- Lighthouse
- WebPageTest
- Chrome DevTools
- Bundlephobia
- Squoosh.app

These are tools you can use while working through the checklist. They are not extra steps.

## Continue learning

- Frontend Roadmap
- Full Stack Roadmap

These are links to other tracks, not part of this checklist.
