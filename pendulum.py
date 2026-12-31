"""Ideal pendulum released from rest. Angles inside the solver are radians."""
from math import pi, radians, sin, sqrt

G = 9.81  # meters per second squared
LENGTH = 1.0  # meters
T_SMALL = 2 * pi * sqrt(LENGTH / G)


def period(degrees, dt=0.001):
    """Use velocity Verlet and interpolate the first crossing of vertical."""
    if not (0 < degrees < 180 and 0 < dt < T_SMALL / 20):
        raise ValueError("Check release angle and time step")
    theta = radians(degrees)
    omega = 0.0
    acceleration = -G / LENGTH * sin(theta)
    for step in range(int(10 * T_SMALL / dt)):
        previous = theta
        omega += acceleration * dt / 2
        theta += omega * dt
        acceleration = -G / LENGTH * sin(theta)
        omega += acceleration * dt / 2
        if theta <= 0:
            fraction = previous / (previous - theta)
            return 4 * (step + fraction) * dt
    raise RuntimeError("No crossing within simulation window")


if __name__ == "__main__":
    print(f"Small-angle prediction {T_SMALL:.6f} s")
    print("Degrees   Period (s)   Increase over prediction")
    for angle in (1, 5, 15, 30, 45, 60, 90, 120):
        measured = period(angle)
        print(f"{angle:7}   {measured:10.6f}   {measured / T_SMALL - 1:9.3%}")
