# Detailed Guide: Simulating PVP Topology at Glass Surface Under Electric Field

## Purpose

This guide provides a comprehensive, step-by-step methodology to simulate and understand:

1. How high molecular weight PVP (≥360 kDa) adsorbs to a glass surface
2. The equilibrium topology of adsorbed PVP (trains, loops, tails)
3. How an applied electric field affects PVP conformation at the glass-liquid interface
4. Why high MW PVP might extend beyond the electric double layer and enable DNA trapping

---

## Part 1: Physics Background

### 1.1 The Glass-Liquid Interface

#### Glass Surface Chemistry

Glass (amorphous SiO₂) in aqueous solution has a complex surface:

```
Bulk Glass:    Si-O-Si network (amorphous)
                    ↓
Surface:       Si-OH (silanol groups)
                    ↓ (in water, pH ~8)
Ionized:       Si-O⁻ + H⁺  (negatively charged)
```

**Key surface properties:**
| Property | Typical Value |
|----------|---------------|
| Silanol density | 4-5 OH/nm² |
| Surface charge density | -0.01 to -0.1 C/m² (pH dependent) |
| Zeta potential | -40 to -80 mV (in TBE buffer) |
| Point of zero charge | pH ~2-3 |

#### Electric Double Layer (EDL)

When glass contacts aqueous solution, an electric double layer forms:

```
                     Stern Layer    Diffuse Layer
                     (< 1 nm)       (Debye length)
                         │              │
Glass   │ ⊖ ⊖ ⊖ ⊖ │ ⊕ ⊕ │ ⊕   ⊕    ⊕       ⊕        │ Bulk
Surface │ ⊖ ⊖ ⊖ ⊖ │ ⊕ ⊕ │   ⊕   ⊕      ⊕     ⊕     │ Solution
        │ ⊖ ⊖ ⊖ ⊖ │ ⊕ ⊕ │ ⊕    ⊕   ⊕        ⊕      │
                         │              │
        ←───────────────────────────────────────────→
        z = 0           ~0.5 nm      ~2 nm (λD)

        Potential: ψ₀ ────────────────────────→ 0
                   (surface)              (bulk)
```

**Debye length (λD) in 1× TBE buffer:**
```
λD = √(ε₀εᵣkBT / 2NAe²I)

Where:
- I ≈ 28 mM (ionic strength of 1× TBE)
- εᵣ ≈ 80 (water dielectric constant)
- T = 300 K

Result: λD ≈ 1.8-2.0 nm
```

**Implication:** The repulsive electrostatic barrier extends only ~2 nm from the surface. PVP loops extending beyond this can interact with DNA without DNA feeling the wall repulsion.

### 1.2 PVP Polymer Physics

#### Molecular Structure

```
Polyvinylpyrrolidone (PVP) repeat unit:

        O                    Molecular formula: (C₆H₉NO)n
        ‖                    Monomer MW: 111 Da
   ─CH₂─C─N─CH₂─
        │     │              Key features:
        CH₂───CH₂            - Neutral (no net charge)
       (pyrrolidone)         - Hydrophilic (water-soluble)
                             - H-bond acceptor (C=O group)
```

#### Size Estimates for Different MW

| MW (kDa) | # Monomers | Contour Length* | Rg (estimated)** |
|----------|------------|-----------------|------------------|
| 10 | ~90 | ~23 nm | ~3 nm |
| 58 | ~520 | ~130 nm | ~8 nm |
| 360 | ~3,240 | ~810 nm | ~20 nm |
| 1,300 | ~11,700 | ~2,925 nm | ~38 nm |

*Contour length ≈ 0.25 nm per monomer (C-C bond projection)
**Rg estimated using Rg ~ N^0.588 × b, with b ≈ 0.5 nm

#### Polymer Adsorption Concepts

When a polymer adsorbs to a surface, it forms three types of segments:

```
                    TAIL
                      │
                      │    LOOP
                      │   ╭────╮
                      │   │    │     LOOP
                      │   │    │    ╭─────╮
                      ╰───╯    ╰────╯     │
═══════════════════════════════════════════════════════
        TRAIN         TRAIN      TRAIN    │
                                         TAIL
```

| Segment Type | Definition | Characteristics |
|--------------|------------|-----------------|
| **Train** | Monomers in direct contact with surface | Contribute to adsorption energy |
| **Loop** | Monomers between two trains, extending into solution | Can interact with DNA |
| **Tail** | End segments not in contact with surface | Extend furthest into solution |

### 1.3 Electric Field Effects on Neutral Polymers

PVP is electrically neutral, but electric fields can still affect it through:

#### A. Dielectric Effects
```
PVP has different dielectric constant than water:
- εwater ≈ 80
- εPVP ≈ 2-4 (polymer backbone)

In non-uniform field, dielectrophoretic force:
F_DEP = (1/2) α ∇E²

Where α = polarizability of polymer segment
```

#### B. Electroosmotic Flow Coupling
```
Near charged surface, EOF velocity:
u_EOF = -(εζ/η) E

This creates shear stress on adsorbed polymer:
τ = η (du/dz)

Could stretch or reorient polymer loops
```

#### C. Indirect Effects via Ion Redistribution
```
Electric field redistributes ions:
- Changes local ionic strength
- Affects polymer-surface interaction
- May compress or expand EDL
```

---

## Part 2: Simulation System Design

### 2.1 System Overview

```
┌─────────────────────────────────────────────────────────┐
│                                                          │
│                    BULK SOLUTION                         │  z = 15-20 nm
│                  (Water + Ions)                          │
│                                                          │
│                         │                                │
│           ╭─────────────╯                                │
│           │         TAIL                                 │
│           │                                              │
│       ╭───╯    ╭────────╮   LOOP                        │  z = 2-10 nm
│       │        │        │                                │
│   ╭───╯        │        ╰─────╮                         │  (Beyond EDL)
│   │            │              │                          │
│───╯────────────╯──────────────╯──────────────────────   │  z = 0-2 nm
│          TRAIN          TRAIN         TRAIN              │  (Within EDL)
│                                                          │
├──────────────────────────────────────────────────────────┤
│              GLASS SURFACE (SiO₂ + Si-OH)                │  z < 0
│                      (FIXED)                             │
└──────────────────────────────────────────────────────────┘

             Electric Field E applied in z-direction
                         ↓ ↓ ↓ ↓ ↓
```

### 2.2 Component Specifications

#### A. Glass Surface Model

**Option 1: Explicit Amorphous Silica (Recommended for accuracy)**

```
Generation procedure:

1. Start with β-cristobalite unit cell
   - a = b = c = 7.16 Å
   - Create 5×5×2 supercell → ~1000 atoms

2. Melt-quench to create amorphous structure:
   - Heat to 5000 K (10 ps)
   - Quench to 300 K (cooling rate ~10¹² K/s)
   - Anneal at 300 K (100 ps)

3. Create surface:
   - Cleave in z-direction
   - Identify undercoordinated Si atoms
   - Add -OH groups to satisfy valence

4. Deprotonate some Si-OH → Si-O⁻
   - ~10-20% deprotonation at pH 8
   - Add Na⁺ counterions
```

**LAMMPS input for silica generation:**
```bash
# Initial crystalline structure
lattice         diamond 7.16
region          box block 0 5 0 5 0 2
create_box      2 box
create_atoms    1 box basis 1 1 basis 2 2

# Atom types: 1=Si, 2=O
mass            1 28.085
mass            2 15.999

# Use ReaxFF for melt-quench
pair_style      reaxff NULL
pair_coeff      * * ffield.reax Si O

# Melt
velocity        all create 5000 12345
fix             1 all nvt temp 5000 5000 100
run             10000  # 10 ps

# Quench
fix             1 all nvt temp 5000 300 100
run             50000  # 50 ps

# Anneal
fix             1 all nvt temp 300 300 100
run             100000
```

**Option 2: Simplified Wall Model (Faster, less accurate)**

```
# Smooth wall with 9-3 Lennard-Jones potential
fix wall all wall/lj93 zlo 0.0 epsilon sigma cutoff
```

#### B. Surface Hydroxylation

After creating amorphous silica surface:

```python
# Python script to hydroxylate surface (pseudocode)

def hydroxylate_surface(silica_atoms, cutoff=3.0):
    """
    Find undercoordinated Si atoms and add OH groups
    """
    surface_Si = find_surface_atoms(silica_atoms, species='Si')

    for Si in surface_Si:
        coordination = count_neighbors(Si, cutoff=cutoff)
        if coordination < 4:
            # Add OH group
            # O at ~1.6 Å from Si
            # H at ~1.0 Å from O, angle ~110°
            add_OH_group(Si, bond_length_SiO=1.6,
                        bond_length_OH=1.0,
                        angle_SiOH=110)

    # Deprotonate ~15% for pH 8
    silanol_groups = find_SiOH_groups()
    to_deprotonate = random.sample(silanol_groups,
                                   int(0.15 * len(silanol_groups)))
    for SiOH in to_deprotonate:
        remove_H(SiOH)
        add_counterion('Na+', near=SiOH)
```

#### C. PVP Polymer Model

**All-Atom Model (OPLS-AA Force Field)**

```
# PVP monomer topology (partial charges from DFT)

[ atoms ]
;  nr  type  resnr  res  atom  cgnr    charge      mass
    1  CT      1    PVP   C1    1     -0.120    12.011  ; backbone CH2
    2  CT      1    PVP   C2    1      0.140    12.011  ; backbone CH
    3  C       1    PVP   C3    1      0.500    12.011  ; carbonyl C
    4  O       1    PVP   O1    1     -0.500    15.999  ; carbonyl O
    5  N       1    PVP   N1    1     -0.140    14.007  ; ring N
    6  CT      1    PVP   C4    1      0.000    12.011  ; ring CH2
    7  CT      1    PVP   C5    1      0.000    12.011  ; ring CH2
    8  CT      1    PVP   C6    1      0.120    12.011  ; ring CH2 (connected to N)

[ bonds ]
; ai  aj  func  b0      kb
   1   2   1    0.153   224262  ; C-C
   2   3   1    0.152   265266  ; C-C=O
   3   4   1    0.123   476976  ; C=O
   3   5   1    0.134   410032  ; C-N
   ...
```

**Building a 360 kDa PVP chain (~3240 monomers):**

For all-atom simulation, this is too large. Use **coarse-grained** approach:

```
# MARTINI coarse-graining for PVP

Each monomer (111 Da, ~12 heavy atoms) → 2-3 beads

Mapping scheme:
  All-atom              MARTINI
  ─────────             ───────
  Backbone CH2-CH   →   Bead A (C1 type)
  Pyrrolidone ring  →   Bead B (P1 type, polar)

For 360 kDa PVP:
  ~3240 monomers → ~6500-9700 beads

Much more tractable than ~40,000 atoms
```

**MARTINI PVP topology:**
```
[ moleculetype ]
PVP360    1

[ atoms ]
;  nr  type  resnr  res  atom  cgnr  charge  mass
    1   C1     1    PVP   BB    1    0.0    72.0
    2   P1     1    PVP   SC    1    0.0    72.0
    3   C1     2    PVP   BB    2    0.0    72.0
    4   P1     2    PVP   SC    2    0.0    72.0
    ...

[ bonds ]
; backbone bonds
1 3 1 0.35 5000
; sidechain bonds
1 2 1 0.30 7500
3 4 1 0.30 7500
...

[ angles ]
; backbone angles
1 3 5 2 130 50
...
```

#### D. Water and Ions (TBE Buffer Representation)

**Explicit water (all-atom):**
```
# Use TIP3P or SPC/E water model
# Add ions to achieve ~28 mM ionic strength

Number of ions for 10×10×20 nm³ box:
  Volume = 2000 nm³ = 2×10⁻²¹ L
  Moles = 0.028 M × 2×10⁻²¹ L = 5.6×10⁻²³ mol
  Ions = 5.6×10⁻²³ × 6.02×10²³ ≈ 34 ion pairs

Add: ~34 Na⁺ + extra for surface charges
     ~34 Cl⁻ (or equivalent anions)
```

**Coarse-grained water (MARTINI):**
```
# MARTINI water: 4 real waters → 1 W bead
# For 10×10×20 nm box:
#   ~67,000 real waters → ~16,750 W beads
# Add polarizable water (PW) near charged surface for accuracy
```

### 2.3 System Assembly

```python
# Pseudocode for system assembly

# 1. Create glass surface
glass = create_amorphous_silica(x=10, y=10, z=2)  # nm
glass = hydroxylate_surface(glass, deprotonation=0.15)
glass.fix_atoms()  # Freeze glass atoms

# 2. Create PVP polymer
pvp = create_PVP_chain(MW=360000)  # 360 kDa
pvp.minimize_in_vacuum()

# 3. Place PVP near surface
# Start with random coil above surface
pvp.translate(z=5.0)  # 5 nm above surface
pvp.random_rotation()

# 4. Create simulation box
box = Box(x=10, y=10, z=20)  # nm
box.add(glass, position='bottom')
box.add(pvp, position='center')

# 5. Solvate
box.solvate(water_model='tip3p')
box.add_ions(concentration=0.028, cation='Na', anion='Cl')
box.neutralize()  # Add counterions for surface charges

# 6. Energy minimize
box.minimize(steps=50000)
```

---

## Part 3: Simulation Protocol

### 3.1 Phase 1: Equilibrium Adsorption (No Electric Field)

**Goal:** Allow PVP to adsorb to glass surface and reach equilibrium topology.

```
┌─────────────────────────────────────────────────┐
│           PHASE 1: ADSORPTION                    │
│                                                  │
│  Step 1.1: Energy Minimization                  │
│  ───────────────────────────────                │
│  • Steepest descent, 50,000 steps               │
│  • Remove bad contacts                          │
│                                                  │
│  Step 1.2: NVT Equilibration                    │
│  ──────────────────────────                     │
│  • T = 300 K, V-rescale thermostat              │
│  • Duration: 1 ns                               │
│  • Position restraints on PVP (1000 kJ/mol/nm²) │
│                                                  │
│  Step 1.3: NPT Equilibration                    │
│  ──────────────────────────                     │
│  • T = 300 K, P = 1 bar (semi-isotropic)        │
│  • Duration: 5 ns                               │
│  • Release PVP restraints gradually             │
│                                                  │
│  Step 1.4: Production - Adsorption              │
│  ───────────────────────────────                │
│  • NPT ensemble                                  │
│  • Duration: 100-500 ns (until equilibrium)     │
│  • Save coordinates every 10 ps                 │
│  • Monitor: surface contacts, Rg, loop sizes    │
│                                                  │
└─────────────────────────────────────────────────┘
```

**GROMACS MDP file for adsorption:**
```ini
; adsorption.mdp

integrator          = md
dt                  = 0.002           ; 2 fs (all-atom) or 0.02 (CG)
nsteps              = 250000000       ; 500 ns

; Output
nstxout-compressed  = 5000            ; 10 ps
nstenergy           = 5000
nstlog              = 5000

; Neighbor searching
cutoff-scheme       = Verlet
nstlist             = 20
pbc                 = xyz

; Electrostatics
coulombtype         = PME
rcoulomb            = 1.2

; Van der Waals
vdwtype             = Cut-off
rvdw                = 1.2

; Temperature
tcoupl              = V-rescale
tc-grps             = System
tau-t               = 1.0
ref-t               = 300

; Pressure (semi-isotropic, z can fluctuate)
pcoupl              = Parrinello-Rahman
pcoupltype          = semiisotropic
tau-p               = 5.0
ref-p               = 1.0 1.0
compressibility     = 0 4.5e-5        ; Fixed x-y, flexible z

; No electric field yet
; electric-field-z  = 0 0 0 0

; Constraints
constraints         = h-bonds
```

### 3.2 Phase 2: Apply Electric Field

**Goal:** Observe how PVP topology changes under electric field.

```
┌─────────────────────────────────────────────────┐
│           PHASE 2: ELECTRIC FIELD               │
│                                                  │
│  Start from equilibrated adsorbed state         │
│                                                  │
│  Step 2.1: Apply field gradually                │
│  ─────────────────────────────                  │
│  • Ramp from 0 to target E over 1 ns            │
│  • Prevents shock to system                     │
│                                                  │
│  Step 2.2: Production with E-field              │
│  ───────────────────────────────                │
│  • Multiple field strengths:                    │
│    - 50 V/cm  (below threshold)                 │
│    - 100 V/cm (near threshold)                  │
│    - 200 V/cm (above threshold)                 │
│    - 400 V/cm (high field)                      │
│  • Duration: 50-100 ns each                     │
│  • Monitor: loop heights, chain extension       │
│                                                  │
│  Step 2.3: Compare to pressure-driven flow      │
│  ──────────────────────────────────────         │
│  • Apply equivalent shear stress                │
│  • No electric field                            │
│  • Compare PVP response                         │
│                                                  │
└─────────────────────────────────────────────────┘
```

**Applying electric field in GROMACS:**
```ini
; efield.mdp

; ... (same as above) ...

; Electric field in z-direction (perpendicular to surface)
; Format: E0 omega t0 sigma
; For constant field: E0 = amplitude, omega = 0, t0 = 0, sigma = 0
;
; E = 100 V/cm = 0.01 V/nm = 10 mV/nm
electric-field-z    = 0.01 0 0 0

; For ramping field (custom implementation needed):
; Use tabulated potential or multiple runs with increasing E
```

**Converting experimental E-field to simulation units:**
```
Experimental:     Simulation:
───────────────   ─────────────────
75 V/cm       =   0.0075 V/nm  =   7.5 mV/nm
185 V/cm      =   0.0185 V/nm  =   18.5 mV/nm
300 V/cm      =   0.030 V/nm   =   30 mV/nm
450 V/cm      =   0.045 V/nm   =   45 mV/nm

Note: 1 V/nm = 1 V/10⁻⁹ m = 10⁹ V/m = 10⁷ V/cm
      So 100 V/cm = 10⁴ V/m = 10⁻⁵ V/nm = 0.01 mV/nm

Wait, let me recalculate:
1 V/cm = 100 V/m
1 V/nm = 10⁹ V/m

So: 100 V/cm = 10⁴ V/m = 10⁴/10⁹ V/nm = 10⁻⁵ V/nm

Hmm, this seems very small. Let me verify:
E = 100 V/cm = 100 V / 0.01 m = 10,000 V/m
E = 10,000 V/m = 10,000 V / 10⁹ nm = 10⁻⁵ V/nm = 0.00001 V/nm

Yes, experimental fields are quite weak on molecular scales.
For GROMACS: electric-field-z = 0.00001  (for 100 V/cm)
```

**Correct conversion table:**
```
Experimental      GROMACS electric-field-z
────────────      ────────────────────────
75 V/cm           0.0000075 V/nm
185 V/cm          0.0000185 V/nm
300 V/cm          0.00003 V/nm
450 V/cm          0.000045 V/nm
```

### 3.3 Phase 3: Analysis Runs

**Goal:** Collect statistics on PVP topology.

```
For each condition (no field, low field, high field):
  • Run 5-10 independent replicas
  • Different starting PVP conformations
  • Collect ensemble statistics
  • Calculate error bars
```

---

## Part 4: Analysis Methods

### 4.1 Density Profile Analysis

Calculate how PVP density varies with distance from surface:

```python
import MDAnalysis as mda
import numpy as np

def calculate_density_profile(universe, surface_z=0, nbins=100, max_z=15):
    """
    Calculate PVP monomer density as function of height above surface.

    Parameters:
    -----------
    universe : MDAnalysis Universe
    surface_z : float, z-coordinate of surface (nm)
    nbins : int, number of bins
    max_z : float, maximum z to consider (nm)

    Returns:
    --------
    z_centers : array, bin centers
    density : array, number density (monomers/nm³)
    """

    pvp_atoms = universe.select_atoms("resname PVP")
    bin_edges = np.linspace(0, max_z, nbins + 1)
    bin_width = bin_edges[1] - bin_edges[0]
    bin_centers = (bin_edges[:-1] + bin_edges[1:]) / 2

    density = np.zeros(nbins)
    n_frames = 0

    for ts in universe.trajectory:
        z_coords = pvp_atoms.positions[:, 2] - surface_z
        hist, _ = np.histogram(z_coords, bins=bin_edges)
        density += hist
        n_frames += 1

    # Normalize by frames, bin volume, and box area
    box_area = universe.dimensions[0] * universe.dimensions[1]  # Å²
    bin_volume = box_area * bin_width * 10  # Å³ (convert nm to Å)
    density = density / n_frames / bin_volume  # atoms/Å³
    density = density * 1000  # atoms/nm³

    return bin_centers, density


def plot_density_profile(z, density, label=''):
    """Plot density profile with EDL indicator."""
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.plot(z, density, 'b-', linewidth=2, label=label)

    # Mark Debye length
    ax.axvline(x=2.0, color='r', linestyle='--', label='Debye length (~2 nm)')
    ax.axvspan(0, 2, alpha=0.2, color='red', label='EDL region')

    ax.set_xlabel('Distance from surface (nm)', fontsize=12)
    ax.set_ylabel('PVP density (monomers/nm³)', fontsize=12)
    ax.legend()
    ax.set_xlim(0, 15)

    return fig
```

### 4.2 Train/Loop/Tail Analysis

```python
def classify_segments(universe, surface_z=0, contact_cutoff=0.5):
    """
    Classify each polymer segment as train, loop, or tail.

    Parameters:
    -----------
    universe : MDAnalysis Universe
    surface_z : float, z-coordinate of surface (nm)
    contact_cutoff : float, distance to consider "in contact" (nm)

    Returns:
    --------
    segment_data : list of dicts with segment info
    """

    pvp = universe.select_atoms("resname PVP")
    n_monomers = len(pvp.residues)

    # Get z-coordinates (convert Å to nm)
    z = pvp.positions[:, 2] / 10 - surface_z  # nm

    # Determine contact with surface
    in_contact = z < contact_cutoff

    segments = []
    current_type = None
    start_idx = 0

    for i in range(n_monomers):
        if i == 0:
            # First monomer
            if in_contact[i]:
                current_type = 'train'
            else:
                current_type = 'tail'  # N-terminal tail
            start_idx = i

        elif in_contact[i] != in_contact[i-1]:
            # Transition occurred
            # Save previous segment
            segments.append({
                'type': current_type,
                'start': start_idx,
                'end': i - 1,
                'length': i - start_idx
            })

            # Start new segment
            start_idx = i
            if in_contact[i]:
                current_type = 'train'
            else:
                # Determine if loop or tail
                # It's a loop if there's another train after this
                remaining = in_contact[i:]
                if np.any(remaining):
                    current_type = 'loop'
                else:
                    current_type = 'tail'  # C-terminal tail

    # Save last segment
    segments.append({
        'type': current_type,
        'start': start_idx,
        'end': n_monomers - 1,
        'length': n_monomers - start_idx
    })

    return segments


def calculate_loop_statistics(universe, n_frames=100):
    """
    Calculate statistics of loop sizes and heights.
    """
    loop_lengths = []
    loop_max_heights = []

    for i, ts in enumerate(universe.trajectory):
        if i >= n_frames:
            break

        segments = classify_segments(universe)
        pvp = universe.select_atoms("resname PVP")
        z = pvp.positions[:, 2] / 10  # nm

        for seg in segments:
            if seg['type'] == 'loop':
                loop_lengths.append(seg['length'])
                loop_z = z[seg['start']:seg['end']+1]
                loop_max_heights.append(np.max(loop_z))

    return {
        'mean_length': np.mean(loop_lengths),
        'std_length': np.std(loop_lengths),
        'mean_max_height': np.mean(loop_max_heights),
        'std_max_height': np.std(loop_max_heights),
        'n_loops': len(loop_lengths) / n_frames  # Average loops per frame
    }
```

### 4.3 Electric Field Response Analysis

```python
def analyze_field_response(trajectories, field_strengths):
    """
    Compare PVP topology across different field strengths.

    Parameters:
    -----------
    trajectories : dict, {field_strength: trajectory_path}
    field_strengths : list of field values (V/cm)

    Returns:
    --------
    results : DataFrame with topology metrics vs field
    """
    import pandas as pd

    results = []

    for E in field_strengths:
        u = mda.Universe(trajectories[E])

        # Calculate metrics
        z, density = calculate_density_profile(u)
        loop_stats = calculate_loop_statistics(u)

        # Height where density drops to 10% of maximum
        max_density = np.max(density)
        extend_height = z[np.where(density > 0.1 * max_density)[0][-1]]

        results.append({
            'E_field_V_cm': E,
            'max_extension_nm': extend_height,
            'mean_loop_length': loop_stats['mean_length'],
            'mean_loop_height_nm': loop_stats['mean_max_height'],
            'n_loops_per_chain': loop_stats['n_loops'],
            'beyond_EDL_fraction': np.sum(density[z > 2]) / np.sum(density)
        })

    return pd.DataFrame(results)
```

### 4.4 Comparison with Pressure-Driven Flow

```python
def compare_field_vs_flow(e_field_traj, flow_traj):
    """
    Compare PVP response to electric field vs pressure-driven flow.
    """

    # Load trajectories
    u_efield = mda.Universe(e_field_traj)
    u_flow = mda.Universe(flow_traj)

    # Calculate same metrics for both
    z_e, density_e = calculate_density_profile(u_efield)
    z_f, density_f = calculate_density_profile(u_flow)

    loops_e = calculate_loop_statistics(u_efield)
    loops_f = calculate_loop_statistics(u_flow)

    # Compare
    comparison = {
        'metric': ['Max extension (nm)', 'Mean loop height (nm)',
                   'Fraction beyond EDL', 'Mean loop length'],
        'E-field': [
            z_e[np.where(density_e > 0.1*np.max(density_e))[0][-1]],
            loops_e['mean_max_height'],
            np.sum(density_e[z_e > 2]) / np.sum(density_e),
            loops_e['mean_length']
        ],
        'Flow': [
            z_f[np.where(density_f > 0.1*np.max(density_f))[0][-1]],
            loops_f['mean_max_height'],
            np.sum(density_f[z_f > 2]) / np.sum(density_f),
            loops_f['mean_length']
        ]
    }

    return pd.DataFrame(comparison)
```

---

## Part 5: Expected Results and Interpretation

### 5.1 Equilibrium Topology (No Field)

**Expected observations:**

```
High MW PVP (360+ kDa):
├── Train fraction: 20-40% of monomers
├── Loop fraction: 40-60% of monomers
├── Tail fraction: 10-20% of monomers
├── Mean loop size: 20-100 monomers (5-25 nm contour)
├── Max loop height: 5-15 nm (well beyond 2 nm EDL)
└── Tails can extend: 10-30 nm

Low MW PVP (10-58 kDa):
├── Train fraction: 40-60% (more surface contact)
├── Loop fraction: 20-40%
├── Tail fraction: 10-30%
├── Mean loop size: 5-20 monomers
├── Max loop height: 2-5 nm (near or within EDL)
└── Tails extend: 3-10 nm
```

**Key difference explaining DNA trapping:**
```
         Low MW PVP              High MW PVP
         ──────────              ───────────

                                    ╭───╮
                                    │   │ ← Can interact with DNA
         ╭╮                         │   │
─────────╯╰─────────        ───────╯   ╰──────
═══════════════════        ═══════════════════
         ↑                          ↑
    Loops within EDL           Loops extend beyond EDL
    DNA repelled               DNA can reach loops
```

### 5.2 Electric Field Effects

**Hypothesized changes under E-field:**

| E-field | Expected Effect on PVP |
|---------|----------------------|
| 0 (baseline) | Random coil loops, thermal fluctuations |
| 50 V/cm | Minimal change, slight polarization |
| 100-200 V/cm | Loops may extend slightly due to EOF coupling |
| 300-400 V/cm | Significant EOF; loops stretched parallel to surface? |

**Key questions to answer:**

1. **Does E-field extend loops further into solution?**
   - Could explain why E-field enhances DNA trapping

2. **Does E-field orient loops in a specific direction?**
   - Could create "hooks" that catch DNA

3. **Does E-field affect adsorption strength?**
   - Could affect scaffold stability

4. **How does this differ from pressure-driven flow?**
   - Flow creates shear; E-field creates body force
   - Different effects on polymer conformation

### 5.3 Connecting to Experimental Observations

```
Simulation Finding          →    Experimental Explanation
─────────────────────────────────────────────────────────

High MW loops extend          →  DNA can interact with PVP
beyond EDL (>2 nm)                beyond repulsive zone

Low MW stays within           →  No DNA trapping: DNA
EDL (<2 nm)                       repelled before reaching PVP

E-field extends/orients       →  E-field required for
PVP loops                         trapping (not just transport)

Flow doesn't affect           →  Pressure-driven flow
loop structure same way           doesn't cause trapping
```

---

## Part 6: Practical Workflow

### 6.1 Recommended Simulation Campaign

```
Week 1-2: Setup
├── Build glass surface model
├── Parameterize PVP (or obtain MARTINI params)
├── Test small system (~10 kDa PVP)
└── Validate: adsorption energy, water structure

Week 3-4: Equilibrium Adsorption
├── Run 360 kDa PVP adsorption (100+ ns)
├── Multiple replicas (5+)
├── Analyze train/loop/tail distributions
└── Compare to 58 kDa PVP (control)

Week 5-6: Electric Field Simulations
├── Apply E = 0, 100, 200, 400 V/cm
├── 50 ns each, 3 replicas per condition
├── Track loop dynamics
└── Analyze conformational changes

Week 7-8: Flow Comparison
├── Apply equivalent flow conditions
├── Compare to E-field results
├── Identify key differences
└── Write up findings

Week 9-10: Extended Analysis
├── Statistical analysis across replicas
├── Error estimation
├── Molecular visualizations
└── Manuscript preparation
```

### 6.2 Computational Resources

| Simulation Type | System Size | Time | GPU-hours |
|-----------------|-------------|------|-----------|
| All-atom 10 kDa test | ~50,000 atoms | 100 ns | ~100 |
| CG 360 kDa equilibration | ~20,000 beads | 500 ns | ~50 |
| CG 360 kDa + E-field | ~20,000 beads | 50 ns × 4 | ~40 |
| CG 360 kDa + flow | ~20,000 beads | 50 ns × 3 | ~30 |
| **Total (with replicas)** | | | **~500-1000** |

### 6.3 Software Stack

```
Recommended:
├── Simulation: GROMACS 2023+ (with MARTINI 3)
├── Analysis: MDAnalysis, NumPy, Pandas
├── Visualization: VMD, PyMOL, Matplotlib
├── Workflow: Python scripts + Bash

Alternative:
├── Simulation: LAMMPS (more flexible for custom potentials)
├── CG model: Custom or MARTINI
├── Electric field: Built-in efield fix
```

---

## Part 7: Troubleshooting

### Common Issues and Solutions

| Issue | Possible Cause | Solution |
|-------|---------------|----------|
| PVP desorbs from surface | Weak surface interaction | Increase surface-polymer LJ epsilon |
| System unstable with E-field | Field too strong | Ramp field gradually over 1 ns |
| PVP aggregates in solution | Bad initial placement | Start with extended chain, slow equilibration |
| Poor statistics | Not enough sampling | Run longer or more replicas |
| Loops don't extend beyond EDL | MW too low or wrong CG parameters | Check CG mapping, try higher MW |

### Validation Checks

```
□ Water structure at surface matches experiments
  - Density oscillations in first 1-2 nm
  - Correct contact angle

□ PVP adsorption energy reasonable
  - Compare to literature: ~kT per monomer contact
  - Should be favorable but reversible

□ Electric double layer correct
  - Ion distributions match Poisson-Boltzmann
  - Debye length ~2 nm

□ PVP chain dimensions reasonable
  - Rg in solution matches experiments
  - Scaling with MW correct (Rg ~ N^0.588)
```

---

## Summary

This guide provides a detailed roadmap for simulating PVP topology at a glass surface under electric field conditions. Key points:

1. **System setup** requires careful modeling of both the glass surface (hydroxylated, charged) and PVP polymer (high MW, neutral)

2. **Coarse-grained simulations** are recommended for 360+ kDa PVP due to computational cost

3. **Key observables** are loop sizes, maximum extension heights, and fraction extending beyond the 2 nm EDL

4. **Electric field effects** on PVP topology may explain why E-field is required for DNA trapping

5. **Comparison with flow** may reveal why pressure-driven flow doesn't enable trapping

The ultimate goal is to understand how high MW PVP creates a "scaffold" that extends beyond the electric double layer and can interact with approaching DNA molecules under electric field conditions.
