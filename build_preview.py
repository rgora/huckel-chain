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
page = page.replace("BENCHMARK_AND_RING", namespace["experimental_shift"]() + namespace["benzene_ring"]())
spectrum_cell = next(cell for cell in notebook["cells"] if cell["id"] == "benzene-spectrum")
title, _, caption = "".join(spectrum_cell["source"]).split("\n\n", 2)
for directory in (Path("_output"), Path("_output/notebooks")):
    directory.mkdir(parents=True, exist_ok=True)
    prefix = "../" if directory.name == "notebooks" else "./"
    spectrum = (f'<h2 id="benzene-spectrum">{title.removeprefix("## ")}</h2>'
                f'<img src="{prefix}figures/benzene-absorption.svg" style="width:100%" '
                'alt="Measured benzene spectrum with predicted frontier gaps and expanded long-wavelength band">'
                + caption)
    (directory / "index.html").write_text(page.replace("BENZENE_SPECTRUM", spectrum))
