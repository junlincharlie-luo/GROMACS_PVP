# Simulation Parameters for PVP Topology Study

## Extracted from Ma et al. (2025) - Small

This document provides all simulation parameters extracted from the paper, with justifications for each choice.

---

## 1. PVP Polymer Properties

| Parameter | Value | Source | Reasoning |
|-----------|-------|--------|-----------|
| **Molecular Weight** | 360 kDa or 1300 kDa | Paper Page 3-4 | These are the two MWs that showed DNA trapping. 360 kDa is the threshold MW; 1300 kDa shows the strongest effect. Simulate both to understand MW dependence. |
| **Supplier** | ThermoScientific | Experimental Section, Page 10 | Commercial PVP with known specifications |
| **Concentration** | 2% w/w | Page 3, 10 | This is the standard concentration used in all main experiments |
| **Alternative concentrations** | 0.2% w/w | Page 9 | Lower concentration still shows pinning but "much less prominent" - useful for comparison |
| **Low MW controls** | 10 kDa, 58 kDa | Page 4 | These showed NO trapping - important controls to simulate |
| **Polydispersity** | Not specified | - | Commercial PVP typically has PDI ~1.5-2.0. Use literature values. |
| **Number of chains** | 1 (primary) | - | Start with single chain to understand topology; can add more later |

### Reasoning for MW Choice:
```
Why simulate 360 kDa and 1300 kDa?

360 kDa:
- Threshold MW for trapping
- Requires higher E-field (185 V/cm)
- Represents minimum scaffold structure needed

1300 kDa:
- Best trapping performance
- Lower threshold E-field (75 V/cm)
- Larger loops expected → more accessible to DNA

Comparison will reveal what structural features enable trapping.
```

### PVP Chain Dimensions (Calculated):

| MW | # Monomers | Contour Length | Estimated Rg |
|----|------------|----------------|--------------|
| 360 kDa | ~3,240 | ~810 nm | ~20 nm |
| 1300 kDa | ~11,700 | ~2,925 nm | ~38 nm |

---

## 2. Glass/Surface Properties

| Parameter | Value | Source | Reasoning |
|-----------|-------|--------|-----------|
| **Bottom surface** | Thermal silicon oxide (SiO₂) | Page 2, 10 | 300 nm thick thermal oxide grown on silicon wafer |
| **Top surface** | Borosilicate glass (No. 1 thickness) | Page 10 | Standard borosilicate 3.3 glass cover slip |
| **Glass supplier** | Kemtech America Inc. | Experimental Section | Commercial glass |
| **Surface preparation** | Piranha cleaning, then anodic bonding | Page 10 | Creates clean, hydroxylated surface |

### Surface Chemistry Details:

| Property | Thermal SiO₂ | Borosilicate Glass | Reasoning |
|----------|--------------|-------------------|-----------|
| **Composition** | Pure SiO₂ | 81% SiO₂, 13% B₂O₃, 4% Na₂O, 2% Al₂O₃ | Both present silanol groups for PVP adsorption |
| **Silanol density** | 4-5 OH/nm² | 4-5 OH/nm² | Literature values for hydroxylated silica |
| **Surface charge** | Negative (Si-O⁻) | Negative (Si-O⁻) | At pH 8.3, silanol groups partially deprotonated |
| **Zeta potential** | ~ -40 to -80 mV | ~ -40 to -80 mV | Typical for silica in TBE buffer (estimate) |

### Reasoning for Surface Choice:
```
Why focus on thermal SiO₂?

1. Paper states: "The bottom surface is silicone oxide thermally
   grown on a silicon wafer" (Figure 2 caption)

2. DNA trapping occurs on BOTH surfaces, but thermal oxide is
   better characterized

3. 300 nm thick - sufficient to be treated as bulk silica

4. Piranha cleaning ensures consistent surface chemistry

For simulation: Model as amorphous SiO₂ with hydroxylated surface
```

---

## 3. Buffer/Solution Conditions

| Parameter | Value | Source | Reasoning |
|-----------|-------|--------|-----------|
| **Buffer** | 1× TBE | Page 10 | Standard electrophoresis buffer |
| **Tris concentration** | 89 mM (from 1.0 M in 10×) | Page 10 | Provides buffering capacity |
| **Boric acid** | 89 mM (from 0.9 M in 10×) | Page 10 | Part of TBE buffer |
| **EDTA** | 2 mM (from 0.01 M in 10×) | Page 10 | Chelates divalent cations |
| **β-mercaptoethanol** | 4% v/v | Page 10 | Oxygen scavenger for fluorescence imaging |
| **pH** | ~8.3 | Standard TBE | Determines surface charge state |
| **Conductivity** | 1480 µS/cm | Page 11 | Measured value |
| **Ionic strength** | ~28 mM | Page 10 | Stated in paper: "ionic strength of ≈28 mM" |
| **Debye length** | ~2 nm | Page 10 | Calculated from ionic strength, confirmed in paper |
| **Temperature** | 20 ± 1 °C | Page 11 | Room temperature |

### Ionic Strength Calculation:
```
From 1× TBE:
- Tris: 89 mM (pKa ~8.1, partially protonated at pH 8.3)
- Boric acid: 89 mM (weak acid, mostly undissociated)
- EDTA: 2 mM (contributes ~8 mM ionic strength as EDTA⁴⁻ + Na⁺)

Paper states: "ionic strength of ≈28 mM"

Debye length: λD = √(ε₀εᵣkT / 2NAe²I)
With I = 28 mM, εᵣ = 80, T = 293 K:
λD ≈ 1.8-2.0 nm ✓ (matches paper's "2 nm")
```

### Reasoning for Buffer Choice:
```
Why use exact TBE conditions?

1. Directly matches experimental conditions
2. Ionic strength determines Debye length (critical for EDL modeling)
3. pH determines surface charge (affects PVP adsorption)
4. Conductivity relates to EOF magnitude

For simulation:
- Add Na⁺ and Cl⁻ to achieve ~28 mM ionic strength
- β-mercaptoethanol can be omitted (for imaging only)
```

---

## 4. Electric Field Parameters

| Parameter | Value | Source | Reasoning |
|-----------|-------|--------|-----------|
| **Field direction** | Axial (parallel to channel/surface) | Page 1, 2 | "applied axial electric field" |
| **Field range tested** | 12 to 455 V/cm | Page 3 | "electric fields ranging from 12 to 455 V/cm" |
| **Threshold (1300 kDa)** | 75 V/cm | Page 4 | Below this, no trapping observed |
| **Threshold (360 kDa)** | 185 V/cm | Page 4 | Higher MW needs lower field |
| **Maximum field** | 363-455 V/cm | Page 4, SI | Highest fields tested |
| **Low field (clearing)** | 11-12 V/cm | Page 7 | Used to clear DNA after release |
| **Field type** | DC (constant) | Experimental | No mention of AC fields |

### Electric Field Values for Simulation:

| E-field (V/cm) | E-field (V/nm) | Purpose |
|----------------|----------------|---------|
| 0 | 0 | Baseline - equilibrium topology |
| 50 | 5 × 10⁻⁶ | Below threshold |
| 75 | 7.5 × 10⁻⁶ | Threshold for 1300 kDa |
| 100 | 1 × 10⁻⁵ | Low field |
| 185 | 1.85 × 10⁻⁵ | Threshold for 360 kDa |
| 300 | 3 × 10⁻⁵ | High trapping rate |
| 450 | 4.5 × 10⁻⁵ | Maximum experimental |

### Reasoning for E-field Choice:
```
Why these specific field values?

1. 0 V/cm: Establishes equilibrium PVP topology without field

2. 75 V/cm: Threshold for 1300 kDa - what changes at this point?

3. 185 V/cm: Threshold for 360 kDa - compare to 1300 kDa response

4. 300-450 V/cm: High fields where trapping is robust

Key question: Does E-field change PVP topology in a way that
enables DNA trapping? Compare PVP structure above/below threshold.
```

### Field Direction Clarification:
```
                    z ↑
                      │
    ┌─────────────────┴─────────────────┐
    │                                    │
    │  ←←←← E-field (x-direction) ←←←←  │  Channel
    │                                    │
    └────────────────────────────────────┘
    ════════════════════════════════════
              Glass Surface (z = 0)

E-field is PARALLEL to surface (x-direction)
This creates:
- Electroosmotic flow (EOF) along x
- Shear stress on adsorbed PVP
- No direct field perpendicular to surface

But surface charge creates local field perpendicular to wall
within EDL (~2 nm from surface)
```

---

## 5. Channel Geometry

| Parameter | Value | Source | Reasoning |
|-----------|-------|--------|-----------|
| **Channel depth** | 0.9 µm (measured) | Page 2, 10 | Actual depth after fabrication (target was 1 µm) |
| **Channel width** | ~20 µm | Page 2 | "nominal spanwise width of 20 µm" |
| **Alternate depths** | 3 µm, 37 µm | SI Page 7, 8 | Other channels tested |
| **Thermal oxide thickness** | 300 nm | Page 10 | Grown on silicon wafer |
| **Glass cover thickness** | 170 µm (No. 1) | Page 10 | Standard cover slip thickness |

### Reasoning for Geometry:
```
For simulation, we focus on the surface region:

┌────────────────────────────────────────┐
│                                        │
│         Bulk solution                  │  z > 20 nm
│                                        │
│─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ │
│     PVP topology region                │  z = 2-20 nm
│─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ │
│     Electric double layer              │  z = 0-2 nm
════════════════════════════════════════
         Glass surface                     z = 0

Simulation box: ~10 × 10 × 20 nm
- Sufficient to capture PVP loops extending beyond EDL
- Periodic boundaries in x, y
- Fixed surface at z = 0
```

---

## 6. Pressure-Driven Flow Comparison

| Parameter | Value | Source | Reasoning |
|-----------|-------|--------|-----------|
| **Maximum pressure gradient** | 4.8 kPa/mm | Page 9 | "pressure gradients in excess of ≈4.8 kPa/mm" |
| **Result** | NO trapping | Page 9 | "observed no DNA trapping" |

### Reasoning:
```
Why simulate pressure-driven flow?

Paper states: "pressure-driven flow alone is insufficient to
induce the DNA vertex pinning we observe"

This is KEY evidence that E-field does something special.

Simulation goal: Compare PVP topology under:
1. Electric field (causes trapping)
2. Equivalent shear from pressure flow (no trapping)

If PVP topology differs, this may explain why E-field is required.
```

---

## 7. Additional Experimental Observations

| Observation | Value | Source | Simulation Relevance |
|-------------|-------|--------|---------------------|
| **PVP surface features (AFM)** | 100-200 nm height | Page 10 | Target for simulated loop heights |
| **PVP horizontal features** | 20-200 nm | Page 10 | Lateral structure scale |
| **Trapping persists after rinse** | Yes (reduced) | Page 9 | PVP remains adsorbed |
| **Multi-vertex pinning** | <2% of DNA | Page 3 | Most DNA pins at single point |

### Key Quote on PVP Surface Structure:
```
From Page 10:

"several experimental studies have used AFM to observe PVP
chemically bonded and polymerized onto silicon wafers. These
studies reported surface height variations of the bonded PVP
layer of 100 to 200 nm, with horizontal feature length scales
ranging from 20 to 200 nm."

"These dimensions are significantly larger than the 2 nm Debye
length of our solution"

Implication: PVP loops extend WELL beyond the EDL
Simulation should reproduce this: loops > 2 nm, ideally 10-100 nm
```

---

## 8. Simulation Choices (Recommended)

| Choice | Recommendation | Reasoning |
|--------|----------------|-----------|
| **Method** | Coarse-grained (MARTINI 3) | 360 kDa = 3240 monomers, too large for all-atom |
| **Force field** | MARTINI 3 + polarizable water | Better electrostatics near charged surface |
| **Surface model** | Explicit amorphous SiO₂ | Captures hydroxylation and charge |
| **Water model** | MARTINI PW (polarizable) | Important for EDL structure |
| **Box size** | 15 × 15 × 25 nm | Accommodate large loops |
| **PVP chains** | 1 chain initially | Understand single-chain behavior first |
| **Equilibration time** | 500 ns minimum | Allow complete adsorption |
| **E-field production** | 100 ns per field | Observe conformational response |
| **Replicas** | 5 per condition | Statistical significance |

---

## 9. Summary Parameter Table

### Primary Simulation Parameters:

```
┌─────────────────────────────────────────────────────────────┐
│                   SIMULATION PARAMETERS                      │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  PVP POLYMER                                                 │
│  ───────────                                                 │
│  MW:              360 kDa (primary), 1300 kDa (comparison)  │
│  Monomers:        3,240 (360 kDa) or 11,700 (1300 kDa)     │
│  Concentration:   Equivalent to 2% w/w bulk                 │
│  Initial state:   Random coil, placed 5 nm above surface    │
│                                                              │
│  SURFACE                                                     │
│  ───────                                                     │
│  Material:        Amorphous SiO₂ (thermal oxide)            │
│  Hydroxylation:   4-5 Si-OH per nm²                         │
│  Deprotonation:   ~15% Si-O⁻ at pH 8.3                      │
│  Charge:          Add Na⁺ counterions                        │
│                                                              │
│  SOLUTION                                                    │
│  ────────                                                    │
│  Ionic strength:  28 mM                                      │
│  pH:              8.3                                        │
│  Temperature:     293 K (20°C)                               │
│  Debye length:    ~2 nm                                      │
│                                                              │
│  ELECTRIC FIELD                                              │
│  ──────────────                                              │
│  Direction:       Parallel to surface (x)                    │
│  Values:          0, 75, 185, 300, 450 V/cm                 │
│  Type:            DC (constant)                              │
│                                                              │
│  SIMULATION BOX                                              │
│  ──────────────                                              │
│  Dimensions:      15 × 15 × 25 nm                           │
│  Boundary:        Periodic in x, y; wall at z=0             │
│                                                              │
│  TIMESCALES                                                  │
│  ──────────                                                  │
│  Equilibration:   500 ns (no field)                          │
│  Production:      100 ns per E-field value                   │
│  Total:           ~1 µs per condition                        │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

## 10. Validation Targets

From the paper, simulations should reproduce or be consistent with:

| Target | Expected Value | Source |
|--------|---------------|--------|
| PVP loop height | 100-200 nm (chemically bonded) | Page 10 |
| PVP extends beyond EDL | Yes, >> 2 nm | Page 10 |
| Adsorption is stable | PVP remains after rinse | Page 9 |
| E-field affects structure | Different from flow | Page 9 |
| Higher MW = larger structures | More/bigger loops | Hypothesis |

---

## 11. Questions the Simulation Should Answer

1. **What is the equilibrium topology of 360 kDa vs 1300 kDa PVP on silica?**
   - Train/loop/tail fractions
   - Loop size distributions
   - Maximum extension from surface

2. **Do PVP loops extend beyond the 2 nm Debye length?**
   - Critical for DNA accessibility
   - Compare low vs high MW

3. **How does E-field affect PVP topology?**
   - Loop extension or compression?
   - Orientation changes?
   - Different above/below threshold?

4. **Why doesn't pressure-driven flow enable trapping?**
   - Compare PVP structure under E-field vs flow
   - Different conformational responses?

5. **What MW-dependent structural feature enables trapping?**
   - Why 360 kDa works but 58 kDa doesn't
   - Critical loop size or extension?
