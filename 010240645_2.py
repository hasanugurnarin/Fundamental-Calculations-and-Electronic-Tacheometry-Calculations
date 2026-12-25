import math

print("Electronic Tacheometry Calculation \nStudent Name : Hasan Uğur Narin \nStudent ID : 010240645")

# Getting the stationary traverse ID from the user
stationary_traverse_ID_0645 = input("Enter the stationary traverse ID: ")

# Getting the referenced traverse ID from the user
referenced_traverse_ID_0645 = input("Enter the referenced traverse ID: ")

# Getting the Y coordinate of stationary traverse point (in meters)
Y_stn_0645 = float(input("Enter the Y coordinate of " + stationary_traverse_ID_0645 + " (m): "))

# Getting the X coordinate of stationary traverse point (in meters)
X_stn_0645 = float(input("Enter the X coordinate of " + stationary_traverse_ID_0645 + " (m): "))

# Getting the Y coordinate of referenced traverse point (in meters)
Y_rfc_0645 = float(input("Enter the Y coordinate of " + referenced_traverse_ID_0645 + " (m): "))

# Getting the X coordinate of referenced traverse point (in meters)
X_rfc_0645 = float(input("Enter the X coordinate of " + referenced_traverse_ID_0645 + " (m): "))

# Getting the height of the stationary point (in meters)
height_stn_0645 = float(input("Enter the height of " + stationary_traverse_ID_0645 + " (m): "))

# Getting the point ID of the detail point
detail_point_ID_0645 = input("Enter the point ID of detail point: ")

# Getting the horizontal direction of the detail point (in grads)
hd_dp_0645 = float(input("Enter the horizontal direction of point " + detail_point_ID_0645 + " (grad): "))

# Getting the vertical angle of the detail point (Z) (in grads)
va_dp_0645 = float(input("Enter the vertical angle of point " + detail_point_ID_0645 + " (grad): "))

# Getting the slope distance between the stationary traverse point and the detail point (in meters)
s_prime_0645 = float(input("Enter the slope distance between " + stationary_traverse_ID_0645 + " and " + detail_point_ID_0645 + " (m): "))

# Getting the height of the instrument (in meters)
hi_0645 = float(input("Enter the height of instrument (m): "))

# Getting the height of the reflector (in meters)
hr_0645 = float(input("Enter the height of reflector (m): "))

# Converting grads to radians for trigonometric functions
def grads_to_radians_0645(angle_grads):
    return angle_grads * (math.pi / 200)

# Calculating ΔH
delta_h_0645 = (s_prime_0645 * math.cos(grads_to_radians_0645(va_dp_0645))) + hr_0645 - hi_0645

# Finding the elevation of the first detail point 
h_detail_point_1_0645 = height_stn_0645 + delta_h_0645

# Calculating the horizontal distance between traverse station and detail point
s_0645 = s_prime_0645 * math.sin(grads_to_radians_0645(va_dp_0645))

# Calculating the ΔY and ΔX values for azimuth calculation
deltaY_1_0645 = Y_rfc_0645 - Y_stn_0645

deltaX_1_0645 = X_rfc_0645 - X_stn_0645

# Calculating the projected azimuth from traverse station to the detail point (in grads)
# Handling the case where deltaX_1_0645 is zero
if deltaX_1_0645 == 0:
    if deltaY_1_0645 > 0:
        t_prime_1_0645 = 100.0 # North 
    elif deltaY_1_0645 < 0:
        t_prime_1_0645 = 300.0 # South 
    else:
        t_prime_1_0645 = 0.0 # Same point, technically undefined azimuth, or 0.
        
else:
    t_prime_1_0645 = math.degrees(math.atan(abs(deltaY_1_0645) / abs(deltaX_1_0645))) * (200 / 180) 

# Calculating the azimuth from traverse station to the detail point
if deltaY_1_0645 >= 0 and deltaX_1_0645 >= 0:
    t_1_0645 = t_prime_1_0645
elif deltaY_1_0645 >= 0 and deltaX_1_0645 < 0:
    t_1_0645 = 200.0 - t_prime_1_0645
elif deltaY_1_0645 < 0 and deltaX_1_0645 < 0:
    t_1_0645 = 200.0 + t_prime_1_0645
elif deltaY_1_0645 < 0 and deltaX_1_0645 >= 0:
    t_1_0645 = 400.0 - t_prime_1_0645

# Calculating the azimuth from stationary point to the detail point    
temp_azimuth_sum_0645 = t_1_0645 + hd_dp_0645 # Using hd_dp_0645 for va_dp_0645 in this context

n_0645 = 0

if temp_azimuth_sum_0645 < 200:
    n_0645 = 1
elif 200 <= temp_azimuth_sum_0645 < 600:
    n_0645 = -1
elif temp_azimuth_sum_0645 >= 600:
    n_0645 = -3

t_2_0645 = temp_azimuth_sum_0645 + n_0645 * 200

t_2_0645 = t_2_0645 % 400 # Normalize to be between 0 and 400 grads

# Calculating the coordinates of the detail point
x_coordinate_of_detail_point_0645 = X_stn_0645 + s_0645 * math.cos(grads_to_radians_0645(t_2_0645))

y_coordinate_of_detail_point_0645 = Y_stn_0645 + s_0645 * math.sin(grads_to_radians_0645(t_2_0645))

# Table of the results
headers_0645 = [
    "Station ID",
    "Target ID",
    "Horizontal Distance(m)",
    "ΔH(m)",
    "Elevation(m)",
    "Y(m)",
    "X(m)"
]

# Incorprating the data to the table
data_0645 = [
    stationary_traverse_ID_0645,
    detail_point_ID_0645,
    f"{s_0645:.2f}",
    f"{delta_h_0645:.3f}",
    f"{h_detail_point_1_0645:.3f}",
    f"{y_coordinate_of_detail_point_0645:.3f}",
    f"{x_coordinate_of_detail_point_0645:.3f}"
]

# Making the table more readable
column_widths_0645 = [max(len(h_0645), len(d_0645)) for h_0645, d_0645 in zip(headers_0645, data_0645)]

total_width_0645 = sum(column_widths_0645) + (len(headers_0645) - 1) * 3 + 4

print("\n" + "=" * total_width_0645)
print("{:^{}}".format("Electronic Tacheometry Calculation Table", total_width_0645))
print("=" * total_width_0645)

header_line_0645 = " | ".join([f"{h:<{w}}" for h, w in zip(headers_0645, column_widths_0645)])
print(f"| {header_line_0645} |")

separator_line_0645 = "-+-".join(["-" * w for w in column_widths_0645])
print(f"|{separator_line_0645}|")

data_line_0645 = " | ".join([f"{d:<{w}}" for d, w in zip(data_0645, column_widths_0645)])
print(f"| {data_line_0645} |")

print("=" * total_width_0645)

