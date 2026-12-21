# 2D Thermoelectric Materials Screening and Analysis

This repository present a computational framework developed for the high-throughput screening, machine-learning analysis, and first-principles investigation of two-dimensional thermoelectric materials.

The project combines unsupervised machine learning with uniform manifold approximation(UMAP), supervised classification, SHAP analysis, similarity-based ranking, and first-principles calculations to identify and investigate promising two-dimensional thermoelectric candidates from C2DB database.

## Research Workflow

The computational workflow consists of four main stages:

1. **Unsupervised clustering:** UMAP dimensionality reduction and clustering methods are used to perfectly partition the nonlinear datasets.
2. **Supervised classification:** XGBoost classifier are employed to reproduce clustering results and enable explainability.
3. **First-principles lattice thermal transport:** sTDEP are used to calculate lattice thermal conductivity.
4. **Electronic transport:** AMSET code is employed to calculate electronic transport properties and evaluate thermoelectric performance.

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
│   └── TDEP input generation and analysis
│
├── 04_amset/
│   └── AMSET input generation and analysis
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

Some computational workflows also require external scientific software, including VASP and TDEP. These programs must be installed and configured separately according to their respective documentation.

## Computational Workflows

### 1. Unsupervised Clustering

Directory: `01_clustering/`

This workflow performs dimensionality reduction and clustering to identify groups of materials with similar chemical, structural, and electronic characteristics.

The workflow includes:

- UMAP dimensionality reduction.
- Density-based and other clustering approaches.
- Cluster visualization and analysis.

### 2. Supervised Classification

Directory: `02_classification/`

This workflow evaluates the cluster-derived classifications using supervised machine-learning models.

The workflow includes:

- Training and evaluation of classification models.
- Model performance assessment.
- Classification results and validation.
- Identify the TE cluster and rank materials based on their similarity to the choosen established TE materials.

### 3. Lattice Thermal Transport

Directory: `03_tdep/`

This directory contains input-generation and analysis scripts for TDEP-based lattice-dynamical and thermal transport calculations.

The workflow includes:

- Generation of calculation inputs.
- Analysis of phonon properties.
- Lattice thermal conductivity analysis.

### 4. Electronic Transport

Directory: `04_amset/`

This directory contains input-generation and analysis scripts for electronic transport calculations using AMSET.

The workflow includes:

- Preparation of AMSET input files.
- Electronic transport calculations.
- Analysis of transport coefficients and thermoelectric performance.

## Data Availability

The original materials dataset and selected input files are described in the corresponding workflow directories.

Large first-principles calculation outputs and external datasets are not necessarily included in this repository. Users should consult the relevant documentation and data sources to obtain the required input data.

## Reproducibility

The Python dependencies are listed in `requirements.txt`.

Reproducing the calculations may additionally require:

- The appropriate input structures and materials data.
- Compatible versions of external scientific software.
- Access to computational resources for first-principles calculations.

Please consult the README files in the individual workflow directories for detailed instructions.

## Citation

If you use this repository in your research, please cite the associated research publication:

**[Insert the final publication reference and DOI here.]**

## License

This project is distributed under the MIT License. See `LICENSE` for details.

