# SEGY Seismic Processing

![Project banner](assets/banner.svg)

SEGY reading and plotting, survey design, fold analysis, and seismic interferometry.

**Project status:** RUNNABLE

## How to run

```bash
# from this repository root
jupyter notebook
```

Run `python tools/make_demo_data.py` first if the large SEGY files are not included.

## Special dependencies

Use `requirements.txt` in the repository root.

## Data

| File | Status |
|---|---|
| `segy_3d_kerry.sgy` | LARGE_EXCLUDED |
| `segy_shot_gather_new.sgy` | LARGE_EXCLUDED |
| `data_input_spgather.sgy` | PRESENT |
| `data_input_spgather.sgy` | PRESENT |
| `segy_shot_gather_new.sgy` | LARGE_EXCLUDED |

See `DATA_MANIFEST.md` for original paths and next actions.

## Notebooks

| Notebook | Status | Notes |
|---|---|---|
| `segy_input_gather_plotting.ipynb` | RUNNABLE |  |
| `segy_plot_shot_gather.ipynb` | RUNNABLE |  |
| `segy_reader_kerry3d.ipynb` | RUNNABLE |  |
| `seismic_interferometry_simulation.ipynb` | RUNNABLE |  |
| `seismic_survey_acquisition_simulation.ipynb` | RUNNABLE |  |

## Generated figures

![Variable-area wiggle display of the real shot gather used in the SEGY notebooks.](assets/figures/shot_gather_real.png)

*Variable-area wiggle display of the real shot gather used in the SEGY notebooks. Source: `Data_Input_SPGather.sgy`.*


## Notes

- Notebook outputs were cleared to keep the repository small; rerun a notebook to regenerate plots.
