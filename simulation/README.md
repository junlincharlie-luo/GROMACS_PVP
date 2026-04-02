# PVP Polymer Molecular Dynamics Simulation

## Overview

All-atom molecular dynamics simulation of a polyvinylpyrrolidone (PVP) 10-mer in aqueous TBE buffer, using GROMACS with GPU acceleration. This simulation investigates PVP polymer dynamics in solution as a foundation for studying PVP adsorption on glass surfaces and DNA vertex pinning (Ma et al., 2025).

## System Description

| Component | Details |
|-----------|---------|
| Polymer | PVP 10-mer (polyvinylpyrrolidone, MW ~1142 Da) |
| Force field | GAFF2 (General AMBER Force Field 2) |
| Charges | Gasteiger (AM1-BCC recommended for production) |
| Water model | TIP3P |
| Ions | 2 Na+, 2 Cl- (~28 mM ionic strength) |
| Buffer | Mimics 1x TBE (89 mM Tris, 89 mM boric acid, 2 mM EDTA) |
| Temperature | 293 K (20 C, per experimental conditions) |
| Box type | Cubic, ~4.9 nm side length |
| Total atoms | ~11,400 |

## Simulation Pipeline

### 1. Structure Generation
- PVP 10-mer built from SMILES using RDKit
- 3D coordinates generated with ETKDG algorithm
- Geometry optimized with MMFF94 force field
- Script: `scripts/build_pvp.py`

### 2. Topology Generation
- ACPYPE (AnteChamber PYthon Parser interfacE) with GAFF2 atom types
- Gasteiger partial charges assigned
- TIP3P water and Joung-Cheatham ion parameters added manually
- Output: `topologies/pvp_10mer.itp`, `topologies/topol.top`

### 3. System Preparation
- Solvation: `gmx solvate` with SPC216 water box
- Ion addition: `gmx genion` at 28 mM concentration (neutral system)
- Script: `scripts/prepare_system.sh`

### 4. Energy Minimization
- Algorithm: Steepest descent
- Converged in 211 steps
- Final potential energy: -166,594 kJ/mol
- Parameters: `mdp/em.mdp`

### 5. NVT Equilibration (100 ps)
- Thermostat: V-rescale at 293 K
- Constraints: H-bonds (LINCS)
- Wall time: 47 seconds (CPU)
- Parameters: `mdp/nvt.mdp`

### 6. NPT Equilibration (200 ps)
- Thermostat: V-rescale at 293 K
- Barostat: C-rescale at 1 bar
- Wall time: 95 seconds (CPU)
- Parameters: `mdp/npt.mdp`

### 7. Production MD (10 ns, GPU-accelerated)
- Thermostat: V-rescale at 293 K
- Barostat: Parrinello-Rahman at 1 bar
- Electrostatics: PME (rcoulomb = 1.2 nm)
- Van der Waals: cutoff (rvdw = 1.2 nm)
- Timestep: 2 fs
- nstlist: 150 (GPU-optimized)
- GPU offload: NB + PME + bonded + update
- Parameters: `mdp/md_gpu.mdp`

## Performance

| Stage | Duration | Wall Time | Hardware |
|-------|----------|-----------|----------|
| Energy minimization | 211 steps | ~5 sec | CPU (32 cores) |
| NVT equilibration | 100 ps | 47 sec | CPU (32 cores) |
| NPT equilibration | 200 ps | 95 sec | CPU (32 cores) |
| **Production MD** | **10 ns** | **763 sec (12.7 min)** | **1x NVIDIA A100 80GB PCIe** |

**GPU performance: 1133 ns/day** on a single A100 GPU with full offloading.

## Directory Structure

```
simulation/
├── README.md                  # This file
├── structures/
│   ├── pvp_10mer.pdb          # Initial PVP structure
│   ├── pvp_10mer.mol          # MOL format
│   └── pvp_10mer.acpype/      # ACPYPE output (topology generation)
├── topologies/
│   ├── topol.top              # Master topology file
│   ├── pvp_10mer.itp          # PVP force field parameters
│   ├── pvp_10mer.gro          # PVP coordinates (GROMACS format)
│   ├── posre_pvp_10mer.itp    # Position restraints
│   ├── em.*                   # Energy minimization files
│   ├── nvt.*                  # NVT equilibration files
│   ├── npt.*                  # NPT equilibration files
│   └── md_prod.*              # Production MD output
├── mdp/
│   ├── em.mdp                 # Energy minimization parameters
│   ├── nvt.mdp                # NVT equilibration parameters
│   ├── npt.mdp                # NPT equilibration parameters
│   └── md_gpu.mdp             # GPU-optimized production parameters
├── scripts/
│   ├── build_pvp.py           # PVP structure generation
│   ├── prepare_system.sh      # System preparation pipeline
│   └── submit_production.sh   # SLURM GPU job submission
└── analysis/                  # (Analysis scripts, to be added)
```

## Key Output Files

| File | Description |
|------|-------------|
| `md_prod.xtc` | Production trajectory (40 MB, 2001 frames) |
| `md_prod.edr` | Energy data |
| `md_prod.gro` | Final coordinates |
| `md_prod.log` | Simulation log with performance data |
| `md_prod.tpr` | Run input file (for analysis tools) |
| `md_prod.cpt` | Checkpoint (for extending simulation) |

## Software

- **GROMACS 2024.5** (compiled from source with CUDA 12.5)
- **RDKit** (structure generation)
- **ACPYPE 2023.10.27** (topology generation)
- **AmberTools** (antechamber, for GAFF2 parameterization)

## Hardware

- **Login node**: Intel Xeon Silver 4216, 32 cores
- **GPU node**: NVIDIA A100 80GB PCIe (gpu-ampere partition)
- **Job scheduler**: SLURM

## Extending This Simulation

To extend the production run by another 10 ns:
```bash
gmx convert-tpr -s md_prod.tpr -extend 10000 -o md_extend.tpr
gmx mdrun -deffnm md_extend -cpi md_prod.cpt -nb gpu -pme gpu -bonded gpu -update gpu -ntmpi 1 -ntomp 4
```

## Scientific Context

This simulation is part of a study investigating the PVP Scaffold Hypothesis for DNA vertex pinning in microfluidic channels. The hypothesis proposes that high molecular weight PVP (>=360 kDa) adsorbs to glass surfaces and forms scaffold structures with loops extending beyond the electric double layer (~2 nm), enabling DNA trapping under electric fields. See `PVP_Scaffold_Hypothesis/` for the full research documentation.

### Future Simulation Targets
- Larger PVP chains (50-mer, 100-mer) to approach experimental MW
- PVP adsorption on SiO2 surfaces
- Electric field application (0.0075-0.045 V/nm)
- Coarse-grained simulations (MARTINI) for longer timescales
