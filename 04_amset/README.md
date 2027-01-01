# AMSET Electronic Transport Calculations

This directory contains the input preparation, electronic transport calculations, and analysis scripts used to evaluate the thermoelectric transport properties of Sn$_2$SSe and GePbSSe using the AMSET package.

## Computational Workflow

### 1. Electronic band structure calculation

Perform the electronic band structure calculation using VASP. The following files are required for the subsequent AMSET calculations:

- `vasprun.xml`
- `WAVECAR`
- `POTCAR`
- `OUTCAR`

Ensure that these files are available in the calculation directory.

### 2. Wavefunction preparation

Generate the wavefunction information required by AMSET:

```bash
amset wave
```

### 3. Calculation of scattering parameters

Calculate the following material properties using VASP:

- Elastic constants
- Piezoelectric constants
- High-frequency dielectric tensor

Extract the corresponding constants from the VASP calculations for use in the AMSET configuration.

### 4. AMSET settings preparation

Prepare the `settings.yaml` file by specifying the deformation potential, scattering parameters, carrier concentrations, temperatures, and other required AMSET calculation settings.

### 5. Electronic transport calculations

Run AMSET using the prepared settings:

```bash
amset run
```

This generates the electronic transport data, including `transport.json`.

### 6. Transport data extraction

Generate the directional transport property data files from `transport.json`:

```bash
amset plot transport transport.json --gnuplot --no-average 
```

This produces the following output files:

- `seebeck.dat`
- `conductivity.dat`
- `thermal_conductivity.dat`

### 7. Data analysis and plotting

Use `amset_utils.py` as helper and other plotting scripts provided in this directory to process the transport data and visualize the electronic transport properties and thermoelectric figure of merit (ZT).

### 8. Do 1-7 for Sn$_2$SSe and GePbSSe and for armchair and zigzag direction since the deformation potential is different
