import tkinter as tk
from tkinter import filedialog, messagebox
from report_generator import generate_report
from matplotlib.backends._backend_tk import NavigationToolbar2Tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure


import physics
import csv_logger


def get_trajectory_points(proj: physics.Projectile, steps: int = 120):
    flight_time, _, horizontal_range = physics.calculate_projectile_motion(proj)
    if flight_time <= 0:
        return [0.0], [0.0], [proj.y_initial]

    dt = flight_time / steps
    ts = []
    xs = []
    ys = []

    for t, x, y in physics.generate_trajectory(proj, dt=dt):
        ts.append(t)
        xs.append(x)
        ys.append(max(y, 0.0))

    if not xs or xs[-1] < horizontal_range:
        ts.append(flight_time)
        xs.append(horizontal_range)
        ys.append(0.0)

    return ts, xs, ys


def setup_empty_axes(ax):
    ax.clear()
    ax.axhline(0, color="black", linewidth=1)
    ax.set_title("Projectile Trajectory")
    ax.set_xlabel("Horizontal Distance X (m)")
    ax.set_ylabel("Height Y (m)")
    ax.set_xlim(0, 50)
    ax.set_ylim(0, 25)
    ax.grid(True, linestyle="--", alpha=0.5)


def create_gui():
    window = tk.Tk()
    window.title("Projectile Motion Simulator")
    window.geometry("950x750")

    after_id = None

    title_label = tk.Label(
        window,
        text="Projectile Motion Simulator",
        font=("Arial", 18, "bold"),
    )
    title_label.pack(pady=(12, 4))

    stats_label = tk.Label(
        window,
        text="Enter launch parameters below and click Launch.",
        font=("Consolas", 11),
        fg="#1f2937",
    )
    stats_label.pack(pady=(0, 8))

    # Embed Matplotlib Figure inside Tkinter
    fig = Figure(figsize=(8.5, 5.0), dpi=100)
    ax = fig.add_subplot(111)
    setup_empty_axes(ax)

    canvas = FigureCanvasTkAgg(fig, master=window)
    canvas.get_tk_widget().pack(fill="both", expand=True, padx=20)

    toolbar = NavigationToolbar2Tk(canvas, window)
    toolbar.update()

    # Bottom user input bar
    bottom_frame = tk.Frame(window)
    bottom_frame.pack(side="bottom", fill="x", padx=20, pady=15)

    field_names = [
        "Velocity (m/s):",
        "Angle (deg):",
        "Height (m):",
        "Gravity (m/s²):",
    ]
    entries = {}

    for label_text in field_names:
        lbl = tk.Label(bottom_frame, text=label_text, font=("Arial", 10))
        lbl.pack(side="left", padx=(8, 2))

        ent = tk.Entry(bottom_frame, width=8, font=("Arial", 10))
        ent.pack(side="left", padx=(0, 8))
        entries[label_text] = ent

    def cancel_animation():
        nonlocal after_id
        if after_id is not None:
            window.after_cancel(after_id)
            after_id = None

    def run_simulation():
        nonlocal after_id
        cancel_animation()

        try:
            for name in field_names:
                if not entries[name].get().strip():
                    raise ValueError("Please fill in all four input fields.")

            v = float(entries["Velocity (m/s):"].get())
            angle = float(entries["Angle (deg):"].get())
            y0 = float(entries["Height (m):"].get())
            g = float(entries["Gravity (m/s²):"].get())

            if g <= 0:
                raise ValueError("Gravity must be greater than 0.")
            if v < 0:
                raise ValueError("Initial velocity cannot be negative.")
            if y0 < 0:
                raise ValueError("Initial height cannot be negative.")
        except ValueError as err:
            messagebox.showerror("Invalid Input", f"Please check your inputs:\n{err}")
            return

        proj = physics.Projectile(
            initial_velocity=v,
            angle=angle,
            y_initial=y0,
            gravity=g,
        )

        csv_logger.log_launch(proj)

        flight_time, max_height, horizontal_range = physics.calculate_projectile_motion(proj)
        _, _, impact_speed = physics.velocity_at_time(proj, flight_time)
        vx0, vy0 = physics.velocity_components(proj)
        x_peak = vx0 * max(vy0 / g, 0.0)

        ts, xs, ys = get_trajectory_points(proj)

        # Lock axis bounds before animation starts so the chart stays steady
        ax.clear()
        ax.axhline(0, color="black", linewidth=1)
        ax.set_title(f"Trajectory (v₀ = {v} m/s, θ = {angle}°, y₀ = {y0} m, g = {g} m/s²)")
        ax.set_xlabel("Horizontal Distance X (m)")
        ax.set_ylabel("Height Y (m)")
        ax.set_xlim(0, max(horizontal_range * 1.1, 1.0))
        ax.set_ylim(0, max(max_height * 1.15, 1.0))
        ax.grid(True, linestyle="--", alpha=0.5)

        (trail_line,) = ax.plot([], [], linewidth=2.5, color="#1f77b4", label="Path")
        (ball_marker,) = ax.plot([], [], "o", color="#ef4444", markersize=9, label="Projectile")
        ax.plot([x_peak], [max_height], "^", color="#10b981", markersize=8, label=f"Peak ({max_height:.2f} m)")
        ax.legend(loc="upper right")

        def animate_frame(idx: int):
            nonlocal after_id
            trail_line.set_data(xs[: idx + 1], ys[: idx + 1])
            ball_marker.set_data([xs[idx]], [ys[idx]])
            canvas.draw_idle()

            if idx < len(xs) - 1:
                stats_label.config(
                    text=(
                        f"In Flight   |   t = {ts[idx]:.2f} s   |   "
                        f"x = {xs[idx]:.2f} m   |   y = {ys[idx]:.2f} m"
                    )
                )
                after_id = window.after(16, animate_frame, idx + 1)
            else:
                after_id = None
                stats_label.config(
                    text=(
                        f"Flight Time: {flight_time:.2f} s   |   "
                        f"Max Height: {max_height:.2f} m   |   "
                        f"Range: {horizontal_range:.2f} m   |   "
                        f"Impact Speed: {impact_speed:.2f} m/s"
                    )
                )

        animate_frame(0)

    def reset_simulator():
        cancel_animation()
        for name in field_names:
            entries[name].delete(0, tk.END)
        setup_empty_axes(ax)
        canvas.draw_idle()
        stats_label.config(text="Enter launch parameters below and click Launch.")
        entries[field_names[0]].focus_set()

    reset_button = tk.Button(
        bottom_frame,
        text="Reset",
        font=("Arial", 10),
        command=reset_simulator,
        padx=10,
    )
    reset_button.pack(side="right", padx=(6, 0))

    launch_button = tk.Button(
        bottom_frame,
        text="Launch",
        font=("Arial", 10, "bold"),
        bg="#1f77b4",
        fg="white",
        command=run_simulation,
        padx=14,
    )
    launch_button.pack(side="right")

    def save_graph():
        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG files", "*.png")],
        )
        if file_path:
            fig.savefig(file_path, dpi=150)
            messagebox.showinfo("Saved", f"Graph saved to:\n{file_path}")

    save_graphbutton = tk.Button(
        bottom_frame,
        text="Save Graph",
        font=("Arial", 10),
        command=save_graph,
        padx=18,
    )
    save_graphbutton.pack(side="right")

    def export_pdf():
        file_path = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf")],
        )
        if not file_path:
            return

        try:
            temp_image = "trajectory.png"
            fig.savefig(temp_image, dpi=150)
            generate_report(
                csv_file="launch.csv",
                image_path=temp_image,
                output_pdf=file_path,
            )
            messagebox.showinfo("Exported", f"Lab report saved to:\n{file_path}")
        except FileNotFoundError:
            messagebox.showerror("Error", "No launch data found yet. Run a simulation first.")
        except Exception as e:
            messagebox.showerror("Error", f"Could not generate report:\n{e}")

    export_pdf_button = tk.Button(
        bottom_frame,
        text="Export PDF",
        font=("Arial", 10),
        command=export_pdf,
        padx=18,
    )
    export_pdf_button.pack(side="right", padx=(0, 8))

    window.bind("<Return>", lambda _event: run_simulation())
    entries[field_names[0]].focus_set()
    window.mainloop()


if __name__ == "__main__":
    create_gui()