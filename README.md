# Python Projects

This repository contains two Python projects for exploring classical mechanics.

| Project | Description |
| --- | --- |
| [Projectile-motion](Projectile-motion/) | Calculate projectile trajectories from the command line or plot them in a desktop GUI. |
| [orbit-sim](orbit-sim/) | Early scaffold for an N-body orbital simulator intended to compare Euler, RK4, and velocity Verlet integration. |

## Projectile Motion

Enter the launch speed, angle, starting height, and gravitational acceleration. The simulator calculates flight time, maximum height, horizontal range, and impact speed.

### Command line

From the repository root, run the following command. This mode uses only the Python standard library and prints a table of trajectory points.

```powershell
cd Projectile-motion
python main.py
```

### Desktop GUI

From the repository root, run the following commands with a Python installation that includes Tkinter.

```powershell
cd Projectile-motion
python -m pip install matplotlib fpdf2
python gui.py
```

The GUI plots trajectories, records launches in `launch.csv`, and lets you save the graph or export a PDF report.

## Orbit Simulator

The project includes a body model, a dependency list, and placeholders for the simulator and its tests. The command-line entry point is currently empty. See the [orbit-sim README](orbit-sim/README.md) for the intended usage.
