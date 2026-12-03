
# Keystroke Level Model (KLM) Analysis

# Operator times in seconds
K = 0.28       # Keyboard press
P = 1.10       # Pointing with mouse
B = 0.10       # Mouse button click
H = 0.40       # Homing (hand movement)

# Method 1: Double click on desktop icon
mouse_m1 = P + B + B

# Method 2: Click Start, search and open application
mouse_m2 = P + B + K + K + K + B

# Trackball analysis
trackball_m1 = 0.90 + B + B
trackball_m2 = 0.90 + B + K + K + K + B

print("MOUSE ANALYSIS")
print("Method 1 (Double Click):", round(mouse_m1, 2), "seconds")
print("Method 2 (Start Menu):", round(mouse_m2, 2), "seconds")

print("\nTRACKBALL ANALYSIS")
print("Method 1 (Double Click):", round(trackball_m1, 2), "seconds")
print("Method 2 (Start Menu):", round(trackball_m2, 2), "seconds")

print("\nCOMPARISON")
if mouse_m1 < mouse_m2:
    print("Mouse: Double Click is faster")

if trackball_m1 < trackball_m2:
    print("Trackball: Double Click is faster")
