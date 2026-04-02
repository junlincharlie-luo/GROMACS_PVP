#!/bin/bash
# Prepare PVP-in-water system for GROMACS simulation
# Solvates PVP 10-mer in water with ions mimicking TBE buffer conditions

set -e

source /home/darve/junlin25/miniconda3/etc/profile.d/conda.sh
conda activate base

WORK=/home/darve/junlin25/GROMACS_PVP/simulation/topologies
MDP=/home/darve/junlin25/GROMACS_PVP/simulation/mdp
cd ${WORK}

echo "=== Step 1: Define simulation box ==="
gmx editconf -f pvp_10mer.gro -o boxed.gro -c -d 1.5 -bt cubic

echo ""
echo "=== Step 2: Solvate with water ==="
gmx solvate -cp boxed.gro -cs spc216.gro -o solvated.gro -p topol.top

echo ""
echo "=== Step 3: Prepare for ion addition ==="
gmx grompp -f ${MDP}/em.mdp -c solvated.gro -p topol.top -o ions.tpr -maxwarn 2

echo ""
echo "=== Step 4: Add ions (~28 mM, TBE buffer) ==="
echo "SOL" | gmx genion -s ions.tpr -o solvated_ions.gro -p topol.top \
    -pname NA -nname CL -conc 0.028 -neutral

echo ""
echo "=== Step 5: Energy minimization ==="
gmx grompp -f ${MDP}/em.mdp -c solvated_ions.gro -p topol.top -o em.tpr -maxwarn 2
gmx mdrun -v -deffnm em

echo ""
echo "=== Step 6: NVT equilibration (100 ps) ==="
gmx grompp -f ${MDP}/nvt.mdp -c em.gro -r em.gro -p topol.top -o nvt.tpr -maxwarn 2
gmx mdrun -deffnm nvt

echo ""
echo "=== Step 7: NPT equilibration (200 ps) ==="
gmx grompp -f ${MDP}/npt.mdp -c nvt.gro -r nvt.gro -t nvt.cpt -p topol.top -o npt.tpr -maxwarn 2
gmx mdrun -deffnm npt

echo ""
echo "=== System preparation complete ==="
ls -lh npt.gro npt.cpt topol.top
echo "Ready for GPU production run."
