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
for directory in (Path("_output"), Path("_output/notebooks")):
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "index.html").write_text(page)
