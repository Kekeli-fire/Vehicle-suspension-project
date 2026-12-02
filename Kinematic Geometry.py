import matplotlib.pyplot as plt
import numpy as np

# ======================
# Given values from problem
# ======================
# Geometry lengths in mm
AE = 300
ED = 300
CD = 315
WD = 143.9

# Velocity values from velocity diagram (mm/s)
Vd = 400        # Velocity at D
Vw_vert = 366   # Wheel vertical velocity
Vw_hor = 114    # Wheel horizontal velocity
Ve_f = 168      # Damper velocity

# ======================
# Calculations
# ======================
scrub_to_bump = Vw_hor / Vw_vert
damper_to_bump = Ve_f / Vw_vert
suspension_ratio = Vw_vert / Ve_f
wheel_velocity_magnitude = np.sqrt(Vw_vert**2 + Vw_hor**2)
scrub_angle = np.degrees(np.arctan(Vw_hor / Vw_vert))
print("Velocity at D             =", Vd, "mm/s")
print("Scrub-to-bump derivative  =", round(scrub_to_bump, 3))
print("Damper rate to bump rate  =", round(damper_to_bump, 3))
print("Suspension ratio          =", round(suspension_ratio, 3))

if scrub_to_bump < 0.2:
    scrub_rating = "EXCELLENT (low tire wear)"
elif scrub_to_bump < 0.4:
    scrub_rating = "GOOD (moderate tire wear)"
else:
    scrub_rating = "POOR (high tire wear)"

if suspension_ratio > 2.0:
    damper_rating = "HIGH motion ratio (soft feeling)"
elif suspension_ratio > 1.5:
    damper_rating = "MODERATE motion ratio (balanced)"
else:
    damper_rating = "LOW motion ratio (firm feeling)"

print(f"Scrub performance         = {scrub_rating}")
print(f"Damper motion ratio       = {damper_rating}")

# ======================
# Geometry diagram coordinates (scaled for illustration)
# ======================
D = (0, 0)
C = (0, CD)
B = (480, CD)
A = (610, -AE)
E = (300, -AE/2)
F = (400, CD + 100)
W = (-100, -400)

# ======================
# Velocity diagram coordinates
# ======================
O_v = (0, 0)        # Pole
V_D = (0, Vd)       # Velocity at D
V_W = (Vw_hor, Vw_vert)  # Wheel velocities
V_E = (0, Ve_f)     # Damper velocity

# ======================
# Plotting
# ======================
fig, ax = plt.subplots(1, 2, figsize=(12, 6))

# ---- Geometry diagram ----
ax[0].plot([C[0], B[0]], [C[1], B[1]], 'b-', label='Upper arm CB')
ax[0].plot([A[0], D[0]], [A[1], D[1]], 'g-', label='Lower arm AD')
ax[0].plot([E[0], F[0]], [E[1], F[1]], 'r-', label='Damper EF')

# Points
for pt, name in zip([A, B, C, D, E, F, W], ['A', 'B', 'C', 'D', 'E', 'F', 'W']):
    ax[0].plot(pt[0], pt[1], 'ko')
    ax[0].text(pt[0] + 10, pt[1] + 10, name)

ax[0].set_title("Double Wishbone Geometry")
ax[0].set_aspect('equal')
ax[0].grid(True)
ax[0].legend()

# ---- Velocity diagram ----
ax[1].plot([O_v[0], V_D[0]], [O_v[1], V_D[1]], 'm-', label='vD')
ax[1].plot([O_v[0], V_W[0]], [O_v[1], V_W[1]], 'b-', label='vW')
ax[1].plot([O_v[0], V_E[0]], [O_v[1], V_E[1]], 'r-', label='vE (damper)')

# Points
ax[1].plot(O_v[0], O_v[1], 'ko')
ax[1].text(O_v[0] - 20, O_v[1] - 10, "Ov")
ax[1].plot(V_W[0], V_W[1], 'bo')
ax[1].text(V_W[0] + 10, V_W[1], "vW")
ax[1].plot(V_E[0], V_E[1], 'ro')
ax[1].text(V_E[0] + 10, V_E[1], "vE")
ax[1].plot(V_D[0], V_D[1], 'mo')
ax[1].text(V_D[0] + 10, V_D[1], "vD")

ax[1].set_title("Velocity Diagram")
ax[1].set_aspect('equal')
ax[1].grid(True)
ax[1].legend()

plt.tight_layout()
plt.show()

print("\nSUMMARY TABLE:")
print("="*60)
print(f"{'Parameter':<25} {'Value':<15} {'Unit':<10} {'Rating'}")
print("-"*60)
print(f"{'Scrub-to-bump ratio':<25} {scrub_to_bump:<15.3f} {'mm/mm':<10} {scrub_rating}")
print(f"{'Damper-to-bump ratio':<25} {damper_to_bump:<15.3f} {'mm/mm':<10} {damper_rating}")
print(f"{'Suspension ratio':<25} {suspension_ratio:<15.3f} {'':<10} {damper_rating}")
print(f"{'Wheel scrub angle':<25} {scrub_angle:<15.1f} {'degrees':<10}")
print(f"{'Wheel velocity mag':<25} {wheel_velocity_magnitude:<15.1f} {'mm/s':<10}")

print("\n" + "="*60)
print("DESIGN RECOMMENDATIONS:")
print("="*60)

if scrub_to_bump > 0.4:
    print("⚠️  HIGH SCRUB: Consider reducing scrub radius or adjusting geometry")
if suspension_ratio > 2.5:
    print("⚠️  HIGH MOTION RATIO: Damper may feel too soft")
if suspension_ratio < 1.2:
    print("⚠️  LOW MOTION RATIO: Damper may feel too firm")
if scrub_to_bump < 0.2 and 1.5 < suspension_ratio < 2.2:
    print("✅ GOOD KINEMATIC DESIGN: Low scrub with balanced motion ratio")
