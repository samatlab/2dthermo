# Uncovering latent 2D thermoelectric design spaces

<p align="center">
  <img src="./fig1.png" alt="Research workflow" width="850">
</p>

## Repository Structure

```text
2dthermo/
│
├── 01_clustering/
│   └── Clustering scripts and notebooks
│
├── 02_classification/
│   └── Classification scripts and notebooks
│
├── 03_tdep/
│   └── sTDEP input and output files
│
├── 04_amset/
│   └── AMSET input and output files
│
├── requirements.txt
├── README.md
└── LICENSE
```

## Installation

The Python workflows were developed using Python 3.10.

Clone the repository:

```bash
git clone git@github.com:samatlab/2dthermo.git
cd 2dthermo
```

Create a virtual environment:

```bash
python3.10 -m venv .venv
source .venv/bin/activate
```

Install the Python dependencies:

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

## Data Availability
The original access from the official C2DB database: https://cmr.fysik.dtu.dk/c2db/c2db.html

Other input files are described in the corresponding workflow directories.

Large first-principles calculation outputs are not necessarily included in this repository. Users should see the examples of Amset and sTDEP input files.

## Reproducibility

The Python dependencies are listed in `requirements.txt`.

Reproducing the calculations may additionally require:

- The appropriate input structures and materials data.
- Compatible versions of external scientific software.
- Access to computational resources for first-principles calculations.


## Citation

If you find this repository useful in your research, please cite the paper:

**[citation-later after publication]**

## License

This project is distributed under the MIT License. See `LICENSE` for details.

