#!/bin/bash
#SBATCH --job-name=pvp-prod
#SBATCH --partition=gpu-ampere
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --gres=gpu:1
#SBATCH --mem=8G
#SBATCH --time=02:00:00
#SBATCH --output=pvp_prod_%j.out
#SBATCH --error=pvp_prod_%j.err

module load gnu12/12.3.0
module load cuda/12.5

# Use the from-source GROMACS with CUDA support
source /home/darve/junlin25/gromacs_gpu/bin/GMXRC

WORK=/home/darve/junlin25/GROMACS_PVP/simulation/topologies
MDP=/home/darve/junlin25/GROMACS_PVP/simulation/mdp
cd ${WORK}

echo "=== PVP 10-mer Production MD (10 ns, GPU) ==="
echo "Node: $(hostname)"
nvidia-smi -L | head -1
echo "Start: $(date)"
echo ""

# Generate production tpr
gmx grompp -f ${MDP}/md_gpu.mdp -c npt.gro -t npt.cpt -p topol.top -o md_prod.tpr -maxwarn 2

# Time the run
START_TIME=$(date +%s)

gmx mdrun -deffnm md_prod \
    -nb gpu -pme gpu -bonded gpu -update gpu \
    -ntmpi 1 -ntomp 4 \
    -pin on \
    -nstlist 150

END_TIME=$(date +%s)
ELAPSED=$((END_TIME - START_TIME))

echo ""
echo "============================================"
echo "  PVP SIMULATION TIMING SUMMARY"
echo "============================================"
echo "System: PVP 10-mer in TBE buffer (~11,400 atoms)"
echo "Simulation: 10 ns production MD"
echo "Wall time: ${ELAPSED} seconds ($(echo "scale=2; $ELAPSED/60" | bc) minutes)"
echo ""
grep -A2 "Performance" md_prod.log
echo ""
echo "End: $(date)"
echo "============================================"
