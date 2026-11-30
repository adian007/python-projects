import dataclasses
import math

@dataclasses.dataclass
class Projectile:
    initial_velocity: float
    angle: float
    y_initial: float
    gravity: float 

def velocity_components(projectile: Projectile):
    angle_rad = math.radians(projectile.angle)
    vx_initial = projectile.initial_velocity * math.cos(angle_rad)
    vy_initial = projectile.initial_velocity * math.sin(angle_rad)
    return vx_initial, vy_initial

def calculate_projectile_motion(projectile: Projectile):
     vx_initial, vy_initial = velocity_components(projectile)
     flight_time = (vy_initial + math.sqrt(vy_initial**2+2*(projectile.gravity* projectile.y_initial)))/ projectile.gravity
     max_height = projectile.y_initial + (vy_initial**2) / (2 * projectile.gravity)
     horizontal_range = vx_initial * flight_time
     return flight_time, max_height, horizontal_range

def generate_trajectory(projectile: Projectile, dt: float = 0.1):
    vx_initial, vy_initial = velocity_components(projectile)
    flight_time, _, _ = calculate_projectile_motion(projectile)

    t = 0.0
    while t <= flight_time:
        x = vx_initial * t
        y = projectile.y_initial + vy_initial * t - 0.5 * projectile.gravity * (t**2)
        yield t, x, y
        t += dt

def velocity_at_time(projectile: Projectile, t: float):
    vx_initial, vy_initial = velocity_components(projectile)
    vx = vx_initial
    vy = vy_initial - projectile.gravity * t
    speed = math.sqrt(vx**2 + vy**2)
    return vx, vy, speed

def compare_launches(*projectiles):
    if not projectiles:
        return None
    farthest = projectiles[0]
    for p in projectiles[1:]:
        if calculate_projectile_motion(p)[2] > calculate_projectile_motion(farthest)[2]:
            farthest = p
    return farthest

def simulate(proj, **options):
    bounciness = options.get("bounciness", 0.0)
    max_bounces = options.get("max_bounces", 0)
    drag = options.get("drag", 0.0)
    print(f"bounciness: {bounciness}, max_bounces: {max_bounces}, drag: {drag}")

