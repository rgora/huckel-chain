"""Generate preview panels from the same functions students can edit in Jupyter."""
import json
from pathlib import Path

notebook = json.loads(Path("content/linear-chain.ipynb").read_text())
cell = next(cell for cell in notebook["cells"] if cell["cell_type"] == "code")
source = "".join(cell["source"])
model = source[source.index("from math import sin, pi"):source.index("slider = widgets.")]
namespace = {}
exec(model, namespace)
panels = {n: namespace["comparison_view"](n) for n in range(2, 21, 2)}
page = Path("explore.html").read_text().replace("COMPARISON_DATA", json.dumps(panels))
page = page.replace("BENCHMARK_AND_RING", namespace["experimental_shift"]() + 'POLYENE_SPECTRA <div id="fit-location"></div>' + namespace["benzene_ring"]())
reference = {n: [wave for _, wave in namespace["compare_models"](n)["transitions"]] for n in (4, 6)}
page = page.replace("FIT_REFERENCES", json.dumps(reference))
figures = [
    ("polyene-spectra", "polyene-absorption.svg", "Measured polyene spectra and predicted frontier gaps"),
    ("benzene-spectrum", "benzene-absorption.svg", "Measured benzene spectrum and predicted frontier gaps"),
]
for directory in (Path("_output"), Path("_output/notebooks")):
    directory.mkdir(parents=True, exist_ok=True)
    prefix = "../" if directory.name == "notebooks" else "./"
    rendered = page
    for anchor, filename, alt in figures:
        cell = next(cell for cell in notebook["cells"] if cell["id"] == anchor)
        title, _, caption = "".join(cell["source"]).split("\n\n", 2)
        section = (f'<h2 id="{anchor}">{title.removeprefix("## ")}</h2>'
                   f'<img src="{prefix}figures/{filename}" style="width:100%" alt="{alt}">' + caption)
        rendered = rendered.replace(anchor.upper().replace("-", "_"), section)
    (directory / "index.html").write_text(rendered)
