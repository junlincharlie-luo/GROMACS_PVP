"""
Build a PVP (polyvinylpyrrolidone) oligomer structure for GROMACS simulation.
Generates a 10-mer PVP chain, optimizes geometry, and outputs PDB file.
"""
import os
import sys
from rdkit import Chem
from rdkit.Chem import AllChem, Descriptors

# PVP monomer SMILES: N-vinylpyrrolidone
# A 10-mer PVP chain
n_monomers = 10

# Build PVP polymer SMILES
# Each monomer unit: -CH2-CH(N1-C(=O)-CH2-CH2-CH2-1)-
# Backbone: C-C repeating, with pyrrolidone ring pendant
monomer = "C(C)(N1CCCC1=O)"
polymer_smiles = "C" + monomer * n_monomers + "C"

print(f"Building PVP {n_monomers}-mer")
print(f"SMILES: {polymer_smiles[:80]}...")

mol = Chem.MolFromSmiles(polymer_smiles)
if mol is None:
    print("ERROR: Could not parse SMILES")
    sys.exit(1)

mol = Chem.AddHs(mol)
print(f"Atoms: {mol.GetNumAtoms()}, MW: {Descriptors.MolWt(mol):.1f} Da")

# Generate 3D coordinates
print("Generating 3D coordinates...")
AllChem.EmbedMolecule(mol, AllChem.ETKDGv3())

# Optimize with MMFF94
print("Optimizing geometry with MMFF94...")
result = AllChem.MMFFOptimizeMolecule(mol, maxIters=2000)
if result == 0:
    print("Optimization converged")
elif result == 1:
    print("Optimization did not converge (continuing anyway)")

# Write PDB
output_dir = "/home/darve/junlin25/GROMACS_PVP/simulation/structures"
pdb_path = os.path.join(output_dir, "pvp_10mer.pdb")
Chem.MolToPDBFile(mol, pdb_path)
print(f"Saved: {pdb_path}")

# Also write MOL2 for topology generation
mol2_path = os.path.join(output_dir, "pvp_10mer.mol2")
try:
    from rdkit.Chem import rdmolfiles
    Chem.MolToMolFile(mol, os.path.join(output_dir, "pvp_10mer.mol"))
    print(f"Saved MOL file: {output_dir}/pvp_10mer.mol")
except Exception as e:
    print(f"MOL file write: {e}")

# Print summary
print(f"\nPVP {n_monomers}-mer summary:")
print(f"  Formula: C{sum(1 for a in mol.GetAtoms() if a.GetSymbol()=='C')}"
      f"H{sum(1 for a in mol.GetAtoms() if a.GetSymbol()=='H')}"
      f"N{sum(1 for a in mol.GetAtoms() if a.GetSymbol()=='N')}"
      f"O{sum(1 for a in mol.GetAtoms() if a.GetSymbol()=='O')}")
print(f"  Total atoms: {mol.GetNumAtoms()}")
print(f"  Molecular weight: {Descriptors.MolWt(mol):.1f} Da")
