# Simulation Guide: PVP Topology on Glass Under Pressure and Electric Fields

## Objective

Simulate the adsorption topology and conformational dynamics of polyvinylpyrrolidone (PVP) polymers on glass/silica surfaces under:
1. Pressure-driven flow (hydrodynamic forces)
2. Electric fields (electrokinetic forces)

This will help understand the "scaffold" structure that may be responsible for DNA vertex pinning.

---

## Simulation Strategy Overview

```
┌─────────────────────────────────────────────────────────────┐
│                    MULTISCALE APPROACH                       │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  Scale 1: All-Atom MD          (1-100 ns, <100 nm)          │
│  ─────────────────────                                       │
│  • PVP-surface interaction details                          │
│  • Hydrogen bonding characterization                         │
│  • Local structure of adsorbed layer                        │
│                         ↓                                    │
│  Scale 2: Coarse-Grained MD    (100 ns - 10 µs, 100-1000 nm)│
│  ──────────────────────────                                  │
│  • Full polymer chain dynamics                               │
│  • Loop/tail/train distributions                            │
│  • Multiple polymer interactions                             │
│                         ↓                                    │
│  Scale 3: Mesoscale/Continuum  (µs - ms, µm scale)          │
│  ─────────────────────────────                               │
│  • Flow field coupling                                       │
│  • Electric field effects                                    │
│  • DNA-scaffold interactions                                 │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

## Part 1: All-Atom Molecular Dynamics

### 1.1 Recommended Software

| Software | Strengths | License |
|----------|-----------|---------|
| **GROMACS** | Fast, excellent for polymers, good GPU support | Free/Open Source |
| **LAMMPS** | Flexible, good for surfaces, scriptable | Free/Open Source |
| **NAMD** | Good for large systems, easy setup | Free for research |
| **OpenMM** | Python API, GPU-accelerated | Free/Open Source |

**Recommendation:** GROMACS or LAMMPS for this application.

### 1.2 System Components

#### A. Glass/Silica Surface Model

**Option 1: Crystalline Silica Slab**
```
# Create α-quartz or cristobalite slab
# Cleave along (001) or (111) plane
# Hydroxylate surface (add Si-OH groups)

Surface composition:
- Bulk: SiO₂ (tetrahedral network)
- Surface: Si-OH (silanol groups, ~4-5 per nm²)
- Some Si-O⁻ (deprotonated, gives negative charge)
```

**Option 2: Amorphous Silica**
```
# More realistic for glass
# Generate by melt-quench procedure:
1. Start with crystalline SiO₂
2. Heat to 4000-5000 K (melt)
3. Quench rapidly to 300 K
4. Anneal and equilibrate
5. Cleave to create surface
6. Hydroxylate surface
```

**Force Fields for Silica:**
- CLAYFF (for clay/silica surfaces)
- INTERFACE force field
- ReaxFF (reactive, can model hydroxylation)

#### B. PVP Polymer Model

**Monomer Structure:**
```
        O
        ‖
   ─CH₂─C─N─CH₂─
        │     │
        CH₂──CH₂
```

**Force Fields:**
- OPLS-AA (all-atom)
- CHARMM General Force Field (CGenFF)
- GAFF (General Amber Force Field)

**Building PVP Chain:**
```python
# Example using RDKit + AmberTools
from rdkit import Chem

# PVP monomer SMILES
monomer = "CC(N1CCCC1=O)"

# Build polymer of N units
# Use tools like:
# - Avogadro
# - Materials Studio
# - TopoTools (VMD plugin)
# - Polymer Builder in CHARMM-GUI
```

**Molecular Weights to Simulate:**

| Target MW | # Monomers | Notes |
|-----------|------------|-------|
| ~10 kDa | ~90 | No trapping observed |
| ~58 kDa | ~520 | No trapping observed |
| ~360 kDa | ~3,240 | Threshold for trapping |
| ~1300 kDa | ~11,700 | Best trapping |

*Note: Full 360+ kDa chains require coarse-graining for practical simulation.*

#### C. Water and Ions (TBE Buffer)

**Buffer Composition (1× TBE):**
- Tris: 89 mM
- Boric acid: 89 mM
- EDTA: 2 mM
- pH ~8.3

**Simplified Model:**
```
# For initial simulations, use:
- TIP3P or SPC/E water model
- Na⁺/Cl⁻ ions for ionic strength (~28 mM)
- Debye length: ~2 nm
```

### 1.3 System Setup

**Box Dimensions:**
```
┌────────────────────────────────┐
│         Water + Ions           │  z = 10-20 nm
│                                │
│      ~~~~PVP Chain~~~~         │
│                                │
│────────────────────────────────│
│     Silica Surface (fixed)     │  z = 1-2 nm
└────────────────────────────────┘
        x, y = 10-20 nm

Total atoms: ~100,000 - 500,000
```

### 1.4 Simulation Protocol

```
Step 1: Energy Minimization
─────────────────────────────
algorithm = steepest descent
max_steps = 50000
tolerance = 100 kJ/mol/nm

Step 2: NVT Equilibration (Temperature)
─────────────────────────────────────────
ensemble = NVT
temperature = 300 K
thermostat = V-rescale or Nosé-Hoover
duration = 1-5 ns
position_restraints = on PVP (initially)

Step 3: NPT Equilibration (Pressure)
─────────────────────────────────────
ensemble = NPT
temperature = 300 K
pressure = 1 bar (or target pressure)
barostat = Parrinello-Rahman
duration = 5-10 ns
# Note: For surface systems, use semi-isotropic pressure coupling

Step 4: Production Run
──────────────────────
ensemble = NPT or NVT
duration = 50-100 ns (or longer)
save_frequency = 10 ps
```

### 1.5 Applying External Fields

#### Electric Field

**In GROMACS:**
```
; mdp file parameters
; Electric field in z-direction (normal to surface)
electric-field-z = 0.1 0 0 0  ; E = 0.1 V/nm = 100 V/cm

; For oscillating field:
; electric-field-z = amplitude frequency phase
```

**In LAMMPS:**
```
# Constant electric field
fix efield all efield 0.0 0.0 0.001  # E in V/Å

# Or apply force directly to charged atoms
# F = q * E
```

**Field Strengths to Test:**

| Experimental E | Simulation E | Notes |
|----------------|--------------|-------|
| 75 V/cm | 0.0075 V/nm | Threshold (1300 kDa) |
| 185 V/cm | 0.0185 V/nm | Threshold (360 kDa) |
| 300 V/cm | 0.03 V/nm | High trapping rate |
| 450 V/cm | 0.045 V/nm | Maximum tested |

#### Pressure-Driven Flow

**Option 1: Add External Force (Gravity-like)**
```
# LAMMPS: Add force to water molecules
fix flow water addforce 0.001 0.0 0.0  # Force in x-direction

# This creates Poiseuille-like flow profile
```

**Option 2: Moving Wall (Couette Flow)**
```
# Move top boundary at constant velocity
fix move_wall top_wall move linear vx 0.0 0.0
```

**Option 3: Non-Equilibrium MD (NEMD)**
```
# Apply pressure gradient using NEMD methods
# Müller-Plathe or similar approaches
```

**Flow Velocities to Match Experiment:**
```
Experimental: pressure gradient ~4.8 kPa/mm
Channel depth: 0.9 µm

Estimate mean velocity using Poiseuille:
v_mean = (h² / 12η) × (dP/dx)
       ≈ 0.1 - 1 mm/s (depending on PVP concentration/viscosity)
```

---

## Part 2: Coarse-Grained Simulations

### 2.1 Why Coarse-Grain?

| Aspect | All-Atom | Coarse-Grained |
|--------|----------|----------------|
| Time scale | 10-100 ns | 1-100 µs |
| Length scale | 10-50 nm | 100-1000 nm |
| Full 360 kDa PVP | Not practical | Feasible |
| Atomic detail | Full | Reduced |

### 2.2 Coarse-Graining Approaches

#### A. MARTINI Force Field

**Mapping:**
```
All-atom PVP monomer → 2-3 MARTINI beads

    O
    ‖                      Bead 1 (P1): Pyrrolidone ring
─CH₂─C─N─CH₂─      →      Bead 2 (C1): Backbone CH₂
    │     │
    CH₂──CH₂

# Use MARTINI 3 for better accuracy
```

**Software:** GROMACS with MARTINI parameters

#### B. Custom Coarse-Grained Model

**Develop using:**
- Iterative Boltzmann Inversion (IBI)
- Force Matching
- Relative Entropy Minimization

**Tools:**
- VOTCA (Versatile Object-oriented Toolkit for Coarse-graining Applications)
- BOCS (Bottom-up Open-source Coarse-graining Software)

### 2.3 Coarse-Grained Surface

```
# Represent silica surface as:
- Smooth wall with Lennard-Jones potential
- Or explicit beads representing Si-OH groups

# Surface interaction parameters:
# Tune to reproduce:
# - Contact angle
# - Adsorption energy from all-atom
```

---

## Part 3: Mesoscale Simulations

### 3.1 Dissipative Particle Dynamics (DPD)

**Advantages:**
- Hydrodynamics included naturally
- Can simulate µm scales
- Good for polymer-flow coupling

**Software:**
- LAMMPS (USER-DPD package)
- DL_MESO
- HOOMD-blue

**DPD Setup:**
```
# Map PVP chain to DPD beads
# ~10-50 monomers per bead for 360 kDa polymer

# Interaction parameters:
# a_ij = repulsion between bead types
# Tune to match:
# - Polymer-polymer interaction (χ parameter)
# - Polymer-surface interaction
# - Polymer-water interaction
```

### 3.2 Lattice Boltzmann + Polymer

**Advantages:**
- Excellent for electrokinetic flows
- Couples hydrodynamics with polymer dynamics
- Can include electric fields naturally

**Software:**
- ESPResSo (excellent for polyelectrolytes)
- waLBerla
- Palabos

**Setup in ESPResSo:**
```python
import espressomd
from espressomd import electrokinetics
from espressomd import polymer

# Create system
system = espressomd.System(box_l=[100, 100, 50])

# Set up lattice Boltzmann fluid
lbf = espressomd.lb.LBFluid(
    agrid=1.0,
    dens=1.0,
    visc=1.0,
    tau=0.1
)
system.actors.add(lbf)

# Add polymer (PVP)
polymer.linear_polymer_positions(
    n_polymers=10,
    beads_per_chain=100,
    bond_length=1.0
)

# Add electric field
# Add surface interactions
```

---

## Part 4: Analysis Methods

### 4.1 Structural Analysis

#### A. Density Profiles
```python
# Calculate density of PVP vs. distance from surface
def density_profile(trajectory, surface_z, bin_width=0.1):
    """
    Returns: ρ(z) - number density vs height
    """
    bins = np.arange(0, max_z, bin_width)
    for frame in trajectory:
        z_coords = frame.positions[:, 2] - surface_z
        hist, _ = np.histogram(z_coords, bins=bins)
    return bins, hist / n_frames / bin_width / area
```

#### B. Train/Loop/Tail Analysis
```python
# Classify each monomer as:
# - Train: within cutoff of surface
# - Loop: between two train segments
# - Tail: end segment not in train

def classify_polymer_segments(positions, surface_z, cutoff=0.5):
    """
    Returns: list of (segment_type, start_idx, end_idx)
    """
    in_contact = positions[:, 2] - surface_z < cutoff

    # Find transitions
    # Classify segments
    # Return train/loop/tail distribution
```

#### C. Loop Size Distribution
```
# For each loop:
# - Number of monomers
# - Maximum height from surface
# - End-to-end distance

# Compare across MW and field conditions
```

### 4.2 Dynamic Analysis

#### A. Adsorption/Desorption Events
```python
# Track residence time of monomers on surface
def residence_time(trajectory, surface_z, cutoff=0.5):
    """
    Calculate how long monomers stay adsorbed
    """
    contact_times = []
    for monomer in range(n_monomers):
        in_contact = traj[:, monomer, 2] < cutoff
        # Find continuous contact periods
        # Record durations
    return contact_times
```

#### B. Polymer Mobility
```
# Mean squared displacement (MSD)
# - Of center of mass
# - Of individual monomers
# - Parallel vs perpendicular to surface
```

#### C. Response to Field Changes
```
# Apply field step and measure:
# - Relaxation time of polymer conformation
# - Changes in loop/tail distribution
# - Surface coverage changes
```

### 4.3 Visualization

**Tools:**
- VMD (Visual Molecular Dynamics)
- OVITO
- PyMOL
- NGLview (Jupyter notebooks)

**Key Visualizations:**
1. Side view showing polymer conformation on surface
2. Top view showing surface coverage
3. Time evolution of loop structures
4. Color-coded train/loop/tail segments

---

## Part 5: Computational Requirements

### 5.1 Hardware Recommendations

| Simulation Type | CPU Cores | GPU | RAM | Time |
|-----------------|-----------|-----|-----|------|
| All-atom (small) | 16-32 | 1× RTX 3080+ | 32 GB | Days |
| All-atom (large) | 64-128 | 2-4× A100 | 128 GB | Weeks |
| Coarse-grained | 8-16 | 1× GPU | 16 GB | Days |
| DPD/Mesoscale | 16-32 | 1× GPU | 32 GB | Hours-Days |

### 5.2 HPC Resources

**Recommended platforms:**
- XSEDE/ACCESS (US academic)
- PRACE (European)
- University HPC clusters
- Cloud (AWS, Google Cloud, Azure)

### 5.3 Estimated Computational Cost

```
All-atom simulation:
- 100,000 atoms × 100 ns
- ~500-1000 GPU-hours on modern hardware

Coarse-grained:
- 10,000 beads × 10 µs
- ~100-200 GPU-hours

DPD/Mesoscale:
- System-dependent
- Generally faster than atomistic
```

---

## Part 6: Step-by-Step Workflow

### Phase 1: Preparation (Week 1-2)

```
□ 1. Choose simulation software (GROMACS/LAMMPS recommended)
□ 2. Build silica surface model
   □ Generate amorphous silica
   □ Create surface slab
   □ Hydroxylate surface
   □ Validate surface properties

□ 3. Build PVP polymer model
   □ Generate monomer topology
   □ Parameterize with force field
   □ Build chains of target length
   □ Validate single-chain properties in solution

□ 4. Set up combined system
   □ Place polymer near surface
   □ Solvate with water
   □ Add ions
   □ Energy minimize
```

### Phase 2: Equilibrium Simulations (Week 3-6)

```
□ 5. Run adsorption simulations (no external field)
   □ Multiple independent runs
   □ Different initial polymer conformations
   □ Long enough to observe adsorption equilibrium

□ 6. Analyze equilibrium structure
   □ Density profiles
   □ Train/loop/tail distributions
   □ Adsorption energy
   □ Compare across MW
```

### Phase 3: Field-Applied Simulations (Week 7-10)

```
□ 7. Electric field simulations
   □ Apply fields matching experimental range
   □ Observe conformational changes
   □ Measure loop height changes
   □ Check for desorption

□ 8. Pressure/flow simulations
   □ Apply flow field
   □ Compare polymer response to E-field
   □ Look for differences that explain experimental results

□ 9. Combined field simulations (if relevant)
```

### Phase 4: Analysis and Interpretation (Week 11-12)

```
□ 10. Comprehensive analysis
    □ Compile all structural data
    □ Statistical analysis across conditions
    □ Identify key differences between E-field and flow

□ 11. Connect to experiment
    □ Do loop sizes match expected DNA interaction?
    □ Does E-field create structures that could trap DNA?
    □ Why might pressure flow be insufficient?

□ 12. Report and visualization
    □ Publication-quality figures
    □ Molecular movies
    □ Quantitative comparisons
```

---

## Part 7: Key Questions to Answer

### Primary Questions

1. **What is the equilibrium topology of adsorbed PVP?**
   - Train fraction, loop size distribution, tail lengths
   - How does it depend on MW?

2. **How far do PVP loops extend from the surface?**
   - Do they extend beyond the Debye length (~2 nm)?
   - Can they interact with DNA approaching the surface?

3. **How does electric field affect PVP conformation?**
   - Does it extend/compress loops?
   - Does it cause reorientation?
   - Does it affect adsorption strength?

4. **How does pressure-driven flow affect PVP?**
   - Different response than E-field?
   - Could explain why flow doesn't cause DNA trapping?

### Secondary Questions

5. **What is the density of potential "trapping sites"?**
   - How many loops per unit area?
   - Spacing between sites?

6. **What is the dynamics of the scaffold?**
   - How stable are loop structures?
   - Timescale of conformational fluctuations?

7. **How does MW affect scaffold architecture?**
   - Why is 360 kDa the threshold?
   - What changes between 58 kDa and 360 kDa?

---

## Part 8: Example GROMACS Input Files

### Minimal MDP for PVP-Surface Simulation

```ini
; run.mdp - Production run parameters

; Run control
integrator          = md
dt                  = 0.002      ; 2 fs timestep
nsteps              = 50000000   ; 100 ns total

; Output control
nstxout             = 0
nstvout             = 0
nstfout             = 0
nstenergy           = 5000
nstlog              = 5000
nstxout-compressed  = 5000       ; Save every 10 ps

; Neighbor searching
cutoff-scheme       = Verlet
nstlist             = 10
pbc                 = xyz

; Electrostatics
coulombtype         = PME
rcoulomb            = 1.2
fourierspacing      = 0.12

; Van der Waals
vdwtype             = Cut-off
rvdw                = 1.2
DispCorr            = EnerPres

; Temperature coupling
tcoupl              = V-rescale
tc-grps             = Polymer Water_and_ions
tau-t               = 0.1 0.1
ref-t               = 300 300

; Pressure coupling (semi-isotropic for surface)
pcoupl              = Parrinello-Rahman
pcoupltype          = semiisotropic
tau-p               = 2.0
ref-p               = 1.0 1.0
compressibility     = 4.5e-5 4.5e-5

; Electric field (optional)
electric-field-z    = 0.03 0 0 0  ; 300 V/cm in z-direction

; Constraints
constraints         = h-bonds
constraint-algorithm = LINCS
```

---

## References and Resources

### Software Documentation
- GROMACS: https://manual.gromacs.org/
- LAMMPS: https://docs.lammps.org/
- ESPResSo: https://espressomd.github.io/
- MARTINI: http://cgmartini.nl/

### Relevant Literature
- PVP adsorption on silica: DOI: 10.1021/la00017a015
- Polymer-surface simulations: DOI: 10.1063/1.4729153
- Electrokinetic simulations: DOI: 10.1016/j.cpc.2014.06.005

### Tutorials
- GROMACS polymer tutorial: http://www.mdtutorials.com/
- LAMMPS polymer examples: examples/polymer/
- MARTINI tutorials: http://cgmartini.nl/index.php/tutorials
