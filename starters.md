# Session notes

## Pendulum script

We looked at `pendulum.py`, which estimates the period of an ideal pendulum: a point mass on a massless string, with no friction or air resistance.

- It uses gravity `G = 9.81 m/s^2` and string length `LENGTH = 1.0 m`.
- `T_SMALL = 2 * pi * sqrt(LENGTH / G)` is the small-angle period, about 2.007 seconds for these settings.
- `period(degrees, dt=0.001)` converts the release angle to radians, starts from rest, and models angular acceleration as `-(G / LENGTH) * sin(theta)`.
- The motion is advanced with velocity Verlet. On the first crossing of vertical, the code interpolates between steps and multiplies the crossing time by four to estimate a full period.
- The command-line section prints the small-angle prediction and compares it with periods at several release angles. Larger angles take longer than the small-angle prediction. Very large angles may not cross vertical within the simulation window and can raise `RuntimeError`.

## Turning the workspace into a GitHub repo

For a new GitHub repository, the suggested route was to create an empty repo in the GitHub UI, then run these commands from the workspace:

```powershell
git init -b main
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO.git
git push -u origin main
```

Check `git status --short` before staging files, and configure Git's `user.name` and `user.email` if Git asks before committing.

## Matching an existing GitHub repo named `ghast`

The safest simple option discussed was to clone the existing repo into a new folder under `C:\source`, then open that folder in VS Code:

```powershell
cd C:\source
git clone https://github.com/YOUR-USERNAME/ghast.git
code .\ghast
```

This leaves the current `C:\source\code` folder, including `pendulum.py`, untouched. To make the current folder itself match the existing repo, first identify the exact GitHub URL and decide whether the current files should be kept or replaced; the commands depend on that choice.
