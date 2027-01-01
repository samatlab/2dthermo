# TDEP Lattice Thermal Conductivity Calculations

This directory contains the input preparation, forceconstant extraction to calculate the lattice thermal conductivity of Sn$_2$SSe and GePbSSe using the stochastic temperature dependent effective potential (sTDEP) method.

## Computational Workflow

### 1. Structure refinement

Refine the unit-cell structure:

```bash
refine_structure --unitcell infile.ucposcar \
    --tolerance_lattice 1e-8 \
    --tolerance_internal 1e-8
```

Replace the original unit-cell structure with the refined structure:

```bash
cp outfile.refined_cell infile.ucposcar
```

### 2. Supercell generation

Generate a 5 × 5 × 1 supercell:

```bash
generate_structure --dimensions 5 5 1
```

### 3. TDEP is for 3D, so change the scaling to maintain 2D

```bash
python change_scaling.py
```

### 4. generate stochastic configuration, using the maximum frequency from band.yaml

Generate 50 canonical configurations at 300 K, using a maximum frequency of 8.65 THz:

```bash
canonical_configuration \
    --temperature 300 \
    --nconf 50 \
    --maximum_frequency 8.65 \
    --output_format 1
```

### 5. First-principles force calculations

Perform self-consistent VASP calculations for all generated configurations to obtain the corresponding atomic forces.

### 6. Force extraction and formatting

Extract the forces from the VASP calculation directories:

```bash
python extract_forces.py path_to_folder folder_result
```

Convert the extracted forces into the TDEP-compatible format:

```bash
python forces2tdep_format.py
```

### 7. Force-constant extraction

Extract the second- and third-order force constants using the selected interaction cutoffs:

```bash
extract_forceconstants -rc2 5.0 -rc3 4.099
```

### 8. Prepare force constants for subsequent calculations

Copy the generated force-constant files into the required input filenames:

```bash
cp outfile.forceconstants infile.forceconstants

cp outfile.thirdorder_forceconstants \
   infile.thirdorder_forceconstants
```

### 9. Lattice thermal conductivity calculation

Calculate the lattice thermal conductivity using the TDEP Boltzmann transport equation implementation on a 75 × 75 × 1 q-point grid:

```bash
mpirun thermal_conductivity_2023 --temperature 300 -qg 75 75 1
```

The resulting thermal conductivity data can then be processed and visualized using the analysis and plotting scripts provided in the analysis directory.
