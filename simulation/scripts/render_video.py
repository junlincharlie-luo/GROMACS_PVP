"""
Render PVP 10-mer MD trajectory as an MP4 video.
Shows PVP polymer in 3D with rotation, plus energy and Rg time series.
"""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.animation import FuncAnimation, FFMpegWriter
import MDAnalysis as mda

WORK = "/home/darve/junlin25/GROMACS_PVP/simulation/topologies"

# Load trajectory
u = mda.Universe(f"{WORK}/md_prod.tpr", f"{WORK}/md_prod.xtc")
polymer = u.select_atoms("not resname SOL NA CL")
all_heavy = polymer.select_atoms("not name H*")

print(f"Loaded: {len(u.trajectory)} frames, {len(polymer)} polymer atoms, {len(all_heavy)} heavy atoms")

# Pre-compute data
n_frames = len(u.trajectory)
heavy_positions = []
rg_values = []
pe_values = []
times = []

for ts in u.trajectory:
    pos = all_heavy.positions.copy()
    com = pos.mean(axis=0)
    pos_centered = pos - com
    heavy_positions.append(pos_centered)
    rg = polymer.radius_of_gyration() / 10.0  # A to nm
    rg_values.append(rg)
    times.append(ts.time / 1000.0)  # ps to ns

print(f"Frames: {n_frames}, Rg range: {min(rg_values):.2f}-{max(rg_values):.2f} nm")

# Identify atom types for coloring
atom_colors = []
for atom in all_heavy:
    name = atom.name[0]  # first char of atom name
    if name == 'C':
        atom_colors.append('#404040')
    elif name == 'N':
        atom_colors.append('#3050F8')
    elif name == 'O':
        atom_colors.append('#FF2010')
    else:
        atom_colors.append('#808080')

atom_sizes = []
for atom in all_heavy:
    name = atom.name[0]
    if name == 'C':
        atom_sizes.append(40)
    elif name == 'N':
        atom_sizes.append(60)
    elif name == 'O':
        atom_sizes.append(55)
    else:
        atom_sizes.append(30)

# Determine axis limits
all_pos = np.concatenate(heavy_positions)
max_range = np.max(np.abs(all_pos)) * 1.2

# Build bond list for heavy atoms (atoms within 1.8 A)
ref_pos = heavy_positions[0]
n_heavy = len(all_heavy)
bonds = []
for i in range(n_heavy):
    for j in range(i+1, n_heavy):
        d = np.linalg.norm(ref_pos[i] - ref_pos[j])
        if d < 1.8:
            bonds.append((i, j))
print(f"Bonds: {len(bonds)}")

# Set up figure
fig = plt.figure(figsize=(16, 6), dpi=100, facecolor='white')
ax3d = fig.add_axes([0.02, 0.05, 0.50, 0.85], projection='3d')
ax_rg = fig.add_axes([0.58, 0.55, 0.38, 0.35])
ax_legend = fig.add_axes([0.58, 0.10, 0.38, 0.35])

# Sample every 10th frame for smoother but faster rendering
sample = list(range(0, n_frames, max(1, n_frames // 200)))
if sample[-1] != n_frames - 1:
    sample.append(n_frames - 1)

print(f"Rendering {len(sample)} frames...")

def update(idx):
    frame_idx = sample[idx]
    pos = heavy_positions[frame_idx]

    ax3d.cla()
    azim = -60 + idx * (360.0 / len(sample))
    ax3d.view_init(elev=15, azim=azim)

    # Draw bonds
    for i, j in bonds:
        ax3d.plot([pos[i, 0], pos[j, 0]],
                  [pos[i, 1], pos[j, 1]],
                  [pos[i, 2], pos[j, 2]],
                  color='#A0A0A0', linewidth=0.8, alpha=0.6)

    # Draw atoms
    ax3d.scatter(pos[:, 0], pos[:, 1], pos[:, 2],
                 c=atom_colors, s=atom_sizes, edgecolors='none',
                 alpha=0.9, depthshade=True)

    ax3d.set_xlim(-max_range, max_range)
    ax3d.set_ylim(-max_range, max_range)
    ax3d.set_zlim(-max_range, max_range)
    ax3d.set_title(f'PVP 10-mer in TBE buffer — t = {times[frame_idx]:.2f} ns',
                   fontsize=11, fontweight='bold')
    ax3d.set_xlabel('X (A)', fontsize=8)
    ax3d.set_ylabel('Y (A)', fontsize=8)
    ax3d.set_zlabel('Z (A)', fontsize=8)
    ax3d.set_facecolor('white')

    # Rg plot
    ax_rg.cla()
    t_slice = times[:frame_idx+1]
    rg_slice = rg_values[:frame_idx+1]
    ax_rg.plot(t_slice, rg_slice, color='#4CAF50', linewidth=1.5)
    ax_rg.scatter(times[frame_idx], rg_values[frame_idx],
                  color='#F44336', s=50, zorder=5)
    ax_rg.set_xlim(0, max(times))
    ax_rg.set_ylim(min(rg_values) * 0.9, max(rg_values) * 1.1)
    ax_rg.set_xlabel('Time (ns)', fontsize=10)
    ax_rg.set_ylabel('Rg (nm)', fontsize=10)
    ax_rg.set_title('Radius of Gyration', fontsize=11, fontweight='bold')
    ax_rg.grid(True, alpha=0.3)

    # Legend / info panel
    ax_legend.cla()
    ax_legend.axis('off')
    info = [
        "System: PVP 10-mer (C62H96N10O10)",
        "Force field: GAFF2 + TIP3P",
        f"Atoms: {len(polymer)} polymer + ~11,000 water",
        "Buffer: 28 mM NaCl (TBE)",
        "T = 293 K, P = 1 bar",
        "",
        "Atom colors:",
        "  Carbon (gray)  Nitrogen (blue)  Oxygen (red)",
        "",
        f"Current Rg: {rg_values[frame_idx]:.3f} nm",
        f"GPU: NVIDIA A100 (1133 ns/day)"
    ]
    for i, line in enumerate(info):
        ax_legend.text(0.05, 0.95 - i * 0.085, line,
                      transform=ax_legend.transAxes,
                      fontsize=9, fontfamily='monospace',
                      verticalalignment='top')

    return []

anim = FuncAnimation(fig, update, frames=len(sample), blit=False)
writer = FFMpegWriter(fps=15, metadata={'title': 'PVP MD Simulation'}, bitrate=3000)

outpath = f"{WORK}/../pvp_simulation.mp4"
anim.save(outpath, writer=writer)
print(f"Saved: {outpath}")
plt.close()
