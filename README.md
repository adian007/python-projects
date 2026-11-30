# Python Projects

## Projectile Motion

Use [Projectile Motion](Projectile-motion/) to calculate projectile trajectories from the command line or plot them in a desktop GUI.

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

### Compare launch angles

Click **Launch** or press **Enter** to animate Angle 1. Then click **Compare Angles** to plot both angles at the same launch speed, starting height, and gravity. The comparison legend shows each launch's range, peak height, and flight time. Both launches are added to the CSV history, and you can save or export the comparison graph.

Try 30° and 60° with a speed of 20 m/s, gravity of 9.81 m/s², and a starting height of zero.

Predict which projectile goes higher, which stays in the air longer, and where each lands. With no air resistance, the 60° launch goes higher and stays in the air longer, while both travel the same horizontal distance. Then raise the starting height for both launches and compare the results again.
