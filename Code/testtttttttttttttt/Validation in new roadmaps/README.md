# Roadmap Data Validator

A small, dependency-free browser tool for inspecting the generated CareerGap roadmap catalog by **role**, **skill**, and **best-practice** category. It reads the existing JSON files without changing them.

## Open the tool

### Recommended: serve the project folder

Open a terminal in the project directory and run:

```bash
cd "/home/mo2/Projects/CareerGap/Code/testtttttttttttttt"
python3 -m http.server 8000
```

Then open this URL in your browser:

```text
http://localhost:8000/Validation%20in%20new%20roadmaps/
```

The page automatically loads `generated/ordered_roadmaps.json` and `roadmap_dataset.json`. Leave the terminal running while you use the page; press **Ctrl+C** when you are done.

### Or open `index.html` directly

If you open the HTML file from the file manager, browser security may prevent automatic JSON loading. Use the two file pickers at the top to select:

1. `generated/ordered_roadmaps.json` for the roadmap catalog and learning order.
2. `roadmap_dataset.json` for the original graph layout, nodes, and arrows.

Both files are in the project directory above this folder. The graph view needs both; the learning-order view works with the ordered catalog alone.

## What you can check

- Switch category, filter the roadmap list, and click a roadmap to open it.
- **Graph:** inspect the saved graph, click nodes for descriptions and resources, drag the canvas to pan, scroll to zoom, and use **Fit** to see the full graph.
- **Learning order:** review stages, grouped items, branches, background lanes, and checklists. Checklist ticks are saved in this browser only.
- **Data checks:** review structural errors and generator warnings for the selected roadmap, or click **Check all 102 roadmaps** for a catalog-wide check. Generator flags and unplaced archived items are warnings for human review, not automatically data corruption.
- Click a roadmap resource when its destination is in this catalog to switch to that roadmap in the viewer. Other resource links open in a new tab.

## Files

- `index.html` — the viewer and validation checks.
- Source JSON is loaded from the project directory; no JSON copies or third-party libraries are required here.
