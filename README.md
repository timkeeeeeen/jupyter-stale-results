# Catch stale results in Jupyter

Change a selection, skip a cell, and watch a plausible percentage appear under the wrong heading. In five Python cells you'll reproduce the error, catch it with a check, and verify the result after a kernel restart.

[Open the notebook on GitHub](./stale-results.ipynb) · [Download the notebook](https://raw.githubusercontent.com/timkeeeeeen/jupyter-stale-results/main/stale-results.ipynb)

## Run the exercise

1. Open `stale-results.ipynb` in JupyterLab with a Python 3 kernel. Both observations are embedded, so the notebook runs offline without extra packages.
2. Run all cells once. Then follow **Reproduce the mistake** below cell E.
3. Expect a `RuntimeError` only when you deliberately skip C. Follow **Recover and verify** to rebuild the result.

If you have [uv](https://docs.astral.sh/uv/) and need JupyterLab, run this from the directory containing the notebook.

```sh
uv run --with jupyterlab --with ipykernel jupyter lab stale-results.ipynb
```

## Source

Adapted from Maestro’s [public Jupyter exercise](https://maestrogtm.com/linkedin-ad-format-study/#jupyter). The two pairs of counts come from the `ads` and `industry_total` columns of the Video rows in the [public CSV](https://maestrogtm.com/linkedin-ad-format-study/formats.csv). Each denominator counts all ad formats for that industry.

## Test the notebook

Run the tests with Python 3.9 or later from this directory. They execute the notebook code in memory using the standard library.

```sh
python3 -m unittest -v test_notebook
```

## Troubleshooting

If the label changes but the percentage stays the same, compare the selected industry and counts with the saved snapshot. [Notebook discussions](https://github.com/timkeeeeeen/jupyter-stale-results/discussions) include a worked example and a place to ask about your run.
