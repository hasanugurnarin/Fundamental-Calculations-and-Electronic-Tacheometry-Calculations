import math

print("Linked Traverse Calculation")
print("Student Name & Surname : Hasan Uğur Narin \nStudent ID : 010240645")

# Getting the IDs and coordinates of known points
point_id_1_0645 = input("Enter Point ID of the first known point: ")
y_1_0645 = float(input(f"Enter Y coordinate of {point_id_1_0645} (meters): "))
x_1_0645 = float(input(f"Enter X coordinate of {point_id_1_0645} (meters): "))

point_id_2_0645 = input("Enter Point ID of the second known point: ")
y_2_0645 = float(input(f"Enter Y coordinate of {point_id_2_0645} (meters): "))
x_2_0645 = float(input(f"Enter X coordinate of {point_id_2_0645} (meters): "))

point_id_3_0645 = input("Enter Point ID of the third known point: ")
y_3_0645 = float(input(f"Enter Y coordinate of {point_id_3_0645} (meters): "))
x_3_0645 = float(input(f"Enter X coordinate of {point_id_3_0645} (meters): "))

point_id_4_0645 = input("Enter Point ID of the fourth known point: ")
y_4_0645 = float(input(f"Enter Y coordinate of {point_id_4_0645} (meters): "))
x_4_0645 = float(input(f"Enter X coordinate of {point_id_4_0645} (meters): "))

# Getting the number of unknown points
num_unknown_points_0645 = int(input("Enter the number of unknown traverse points: "))

# Angular convertion for calculations
def grads_to_radians_0645(grads_0645):
    return grads_0645 * math.pi / 200

def radians_to_grads_0645(radians_0645):
    return radians_0645 * 200 / math.pi

# Storing the datas
station_ids_0645 = [point_id_2_0645]
traverse_angles_input_0645 = []
traverse_lengths_input_0645 = []
unknown_point_ids_0645 = []

# Getting the unknown points IDs
for i in range(num_unknown_points_0645):
    unknown_id_0645 = input(f"Enter Point ID of unknown point {i+1}: ")
    unknown_point_ids_0645.append(unknown_id_0645)
    station_ids_0645.append(unknown_id_0645)
station_ids_0645.append(point_id_3_0645)

# Getting the traverse angles
traverse_angle_P2_0645 = float(input(f"Enter traverse angle at point {point_id_2_0645} (grad): "))
traverse_angles_input_0645.append(traverse_angle_P2_0645)

for i, uid_0645 in enumerate(unknown_point_ids_0645):
    angle_0645 = float(input(f"Enter traverse angle at point {uid_0645} (grad): "))
    traverse_angles_input_0645.append(angle_0645)

traverse_angle_P3_0645 = float(input(f"Enter traverse angle at point {point_id_3_0645} (grad): "))
traverse_angles_input_0645.append(traverse_angle_P3_0645)

# Getting the traverse lengths
if num_unknown_points_0645 > 0:
    dist_P2_U1_0645 = float(input(f"Enter the horizontal distance from {point_id_2_0645} to {unknown_point_ids_0645[0]} (meters): "))
    traverse_lengths_input_0645.append(dist_P2_U1_0645)
else:
    dist_P2_P3_0645 = float(input(f"Enter the horizontal distance from {point_id_2_0645} to {point_id_3_0645} (meters): "))
    traverse_lengths_input_0645.append(dist_P2_P3_0645)

for i in range(num_unknown_points_0645 - 1):
    dist_U_U_0645 = float(input(f"Enter the horizontal distance from {unknown_point_ids_0645[i]} to {unknown_point_ids_0645[i+1]} (meters): "))
    traverse_lengths_input_0645.append(dist_U_U_0645)

if num_unknown_points_0645 > 0:
    dist_ULast_P3_0645 = float(input(f"Enter the horizontal distance from {unknown_point_ids_0645[-1]} to {point_id_3_0645} (meters): "))
    traverse_lengths_input_0645.append(dist_ULast_P3_0645)

# Calculating ΔYs and ΔXs for azimuth calculations
delta_y_1_0645 = y_2_0645 - y_1_0645
delta_x_1_0645 = x_2_0645 - x_1_0645

delta_y_2_0645 = y_4_0645 - y_3_0645
delta_x_2_0645 = x_4_0645 - x_3_0645

# Calculation of the azimuth from the first known point to the second known point
t_prime_1_0645 = radians_to_grads_0645(math.atan(abs(delta_y_1_0645) / abs(delta_x_1_0645))) if abs(delta_x_1_0645) > 0 else (100 if delta_y_1_0645 > 0 else 300)

if delta_y_1_0645 >= 0 and delta_x_1_0645 >= 0: #First quad.
    t_1_0645 = t_prime_1_0645
elif delta_y_1_0645 >= 0 and delta_x_1_0645 < 0: #Second quad.
    t_1_0645 = 200 - t_prime_1_0645
elif delta_y_1_0645 < 0 and delta_x_1_0645 < 0: #Third quad.
    t_1_0645 = 200 + t_prime_1_0645
elif delta_y_1_0645 < 0 and delta_x_1_0645 >= 0: #Fourth quad.
    t_1_0645 = 400 - t_prime_1_0645

# Handling the case where deltaX_1_0645 is zero
if delta_x_1_0645 == 0:
    if delta_y_1_0645 > 0:
        t_1_0645 = 100 # North
    elif delta_y_1_0645 < 0:
        t_1_0645 = 300 # South
elif delta_y_1_0645 == 0:
    if delta_x_1_0645 > 0:
        t_1_0645 = 0 # East
    elif delta_x_1_0645 < 0:
        t_1_0645 = 200 # West

# Calculation of the azimuth from the third known point to the fourth known point
t_prime_2_0645 = radians_to_grads_0645(math.atan(abs(delta_y_2_0645) / abs(delta_x_2_0645))) if abs(delta_x_2_0645) > 0 else (100 if delta_y_2_0645 > 0 else 300)

if delta_y_2_0645 >= 0 and delta_x_2_0645 >= 0:
    t_2_0645 = t_prime_2_0645
elif delta_y_2_0645 >= 0 and delta_x_2_0645 < 0:
    t_2_0645 = 200 - t_prime_2_0645
elif delta_y_2_0645 < 0 and delta_x_2_0645 < 0:
    t_2_0645 = 200 + t_prime_2_0645
elif delta_y_2_0645 < 0 and delta_x_2_0645 >= 0:
    t_2_0645 = 400 - t_prime_2_0645

if delta_x_2_0645 == 0:
    if delta_y_2_0645 > 0:
        t_2_0645 = 100 # North
    elif delta_y_2_0645 < 0:
        t_2_0645 = 300 # South
elif delta_y_2_0645 == 0:
    if delta_x_2_0645 > 0:
        t_2_0645 = 0 # East
    elif delta_x_2_0645 < 0:
        t_2_0645 = 200 # West

# Calculating the azimuths of unknown points
azimuths_unadjusted_0645 = [t_1_0645]
n_values_0645 = []

current_azimuth_0645 = t_1_0645
for i, angle_0645 in enumerate(traverse_angles_input_0645):
    calc_val_0645 = current_azimuth_0645 + angle_0645
    n_0645 = 0

    if calc_val_0645 < 200:
        n_0645 = 1
    elif 200 < calc_val_0645 < 600:
        n_0645 = -1
    elif calc_val_0645 > 600:
        n_0645 = -3
    
    current_azimuth_0645 = calc_val_0645 + n_0645 * 200
    azimuths_unadjusted_0645.append(current_azimuth_0645)
    n_values_0645.append(n_0645)

# Getting the sum of the traverse angles to use in the check of angular misclosure
sum_traverse_angles_0645 = sum(traverse_angles_input_0645)

# Getting the sum of n values with their signs to use in the check of angular misclosure
sum_n_values_0645 = sum(n_values_0645)

# Angular misclosure computation
expected_t2_from_traverse_0645 = t_1_0645 + sum_traverse_angles_0645 + sum_n_values_0645 * 200

fbeta_0645 = expected_t2_from_traverse_0645 - t_2_0645

Fbeta_0645 = 0.01 * 1.5 * math.sqrt(len(traverse_angles_input_0645))

angular_misclosure_accepted_0645 = abs(fbeta_0645) < abs(Fbeta_0645)
if angular_misclosure_accepted_0645:
    print("Angular misclosure is ACCEPTED. Proceeding to balance angles.")
else:
    print("Angular misclosure is NOT ACCEPTED. Re-measurement might be required.")
    exit()

# Computation of correction for traverse angles    
V_i_0645 = -fbeta_0645 / len(traverse_angles_input_0645)

adjusted_traverse_angles_0645 = [angle_0645 + V_i_0645 for angle_0645 in traverse_angles_input_0645]

adjusted_azimuths_0645 = [t_1_0645]    
k_values_0645 = [] # k values to store 1, -1, -3 for azimuth adjustments

current_adjusted_azimuth_0645 = t_1_0645
for i, adjusted_angle_0645 in enumerate(adjusted_traverse_angles_0645):
    calc_val_adj_0645 = current_adjusted_azimuth_0645 + adjusted_angle_0645
    k_0645 = 0

# Determine k based on the calculated azimuth
    if calc_val_adj_0645 < 200:
        k_0645 = 1
    elif 200 <= calc_val_adj_0645 < 600: 
        k_0645 = -1
    elif calc_val_adj_0645 >= 600: 
        k_0645 = -3
    
# Corrected azimuth calculation
    current_adjusted_azimuth_0645 = calc_val_adj_0645 + k_0645 * 200
    
# Ensure azimuth is within 0-400 grads
    current_adjusted_azimuth_0645 = current_adjusted_azimuth_0645 % 400
    if current_adjusted_azimuth_0645 < 0:
        current_adjusted_azimuth_0645 += 400

    adjusted_azimuths_0645.append(current_adjusted_azimuth_0645)
    k_values_0645.append(k_0645)

# Calculating the ΔYs and the ΔXs for coordinate calculations
delta_y_sides_0645 = []
delta_x_sides_0645 = []

for i in range(len(traverse_lengths_input_0645)):
    azimuth_radians_0645 = grads_to_radians_0645(adjusted_azimuths_0645[i+1])    
    length_0645 = traverse_lengths_input_0645[i]

    delta_y_0645 = length_0645 * math.sin(azimuth_radians_0645)
    delta_x_0645 = length_0645 * math.cos(azimuth_radians_0645)
    
    delta_y_sides_0645.append(delta_y_0645)
    delta_x_sides_0645.append(delta_x_0645)

sum_delta_y_sides_0645 = sum(delta_y_sides_0645)
sum_delta_x_sides_0645 = sum(delta_x_sides_0645)

expected_sum_delta_y_0645 = y_3_0645 - y_2_0645    
expected_sum_delta_x_0645 = x_3_0645 - x_2_0645

# Angular misclosure calculations
fy_0645 = sum_delta_y_sides_0645 - expected_sum_delta_y_0645 #Departure Error
fx_0645 = sum_delta_x_sides_0645 - expected_sum_delta_x_0645 #Latitude Error

total_traverse_length_km_0645 = sum(traverse_lengths_input_0645) / 1000

#Limits of angular misclosures calculations
Fq_0645 = 0.05 + 0.15 * math.sqrt(total_traverse_length_km_0645)    
Fl_0645 = 0.05 + 0.04 * math.sqrt(len(traverse_lengths_input_0645)) 

coordinate_misclosure_accepted_0645 = abs(fy_0645) < abs(Fl_0645) and abs(fx_0645) < abs(Fq_0645)
if coordinate_misclosure_accepted_0645:
    print("Coordinate misclosure is ACCEPTED. Proceeding to adjust departures and latitudes.")
else:
    print("Coordinate misclosure is NOT ACCEPTED. Re-measurement or re-calculation might be required.")
    exit()

# Calculation of the corrections for ΔYs and the ΔXs
vy_corrections_0645 = []
vx_corrections_0645 = []

for length_0645 in traverse_lengths_input_0645:
    vy_0645 = -(fy_0645 / sum(traverse_lengths_input_0645)) * length_0645
    vx_0645 = -(fx_0645 / sum(traverse_lengths_input_0645)) * length_0645
    vy_corrections_0645.append(vy_0645)
    vx_corrections_0645.append(vx_0645)

adjusted_delta_y_sides_0645 = []
adjusted_delta_x_sides_0645 = []

# Appyling the correction to the ΔYs and the ΔXs
for i in range(len(delta_y_sides_0645)):
    adj_dy_0645 = delta_y_sides_0645[i] + vy_corrections_0645[i]
    adj_dx_0645 = delta_x_sides_0645[i] + vx_corrections_0645[i]
    adjusted_delta_y_sides_0645.append(adj_dy_0645)
    adjusted_delta_x_sides_0645.append(adj_dx_0645)

#Calculating the coordinates of the unknown points with the corrected ΔY and ΔX values
sum_adjusted_delta_y_0645 = sum(adjusted_delta_y_sides_0645)
sum_adjusted_delta_x_0645 = sum(adjusted_delta_x_sides_0645)

current_y_0645 = y_2_0645
current_x_0645 = x_2_0645

calculated_y_coords_0645 = [y_1_0645, y_2_0645]
calculated_x_coords_0645 = [x_1_0645, x_2_0645]

for i in range(len(adjusted_delta_y_sides_0645)):
    current_y_0645 += adjusted_delta_y_sides_0645[i]
    current_x_0645 += adjusted_delta_x_sides_0645[i]
    calculated_y_coords_0645.append(current_y_0645)
    calculated_x_coords_0645.append(current_x_0645)

# --- Construct data for table ---
table_rows_0645 = []

# Row for Point ID 1
table_rows_0645.append({
    'Station ID': point_id_1_0645,
    'Beta': '',
    'd Beta': '',
    't': f"{t_1_0645:.4f}", # Initial azimuth P1->P2
    'S': '',
    'dY': '',
    'dX': '',
    'dY_corr': '',
    'dX_corr': '',
    'Y': f"{y_1_0645:.4f}",
    'X': f"{x_1_0645:.4f}"
})


table_rows_0645.append({
    'Station ID': point_id_2_0645,
    'Beta': f"{traverse_angles_input_0645[0]:.4f}", # Angle at P2
    'd Beta': f"{V_i_0645:.4f}",
    't': f"{adjusted_azimuths_0645[1]:.4f}", # Azimuth P2 to next point
    'S': f"{traverse_lengths_input_0645[0]:.4f}",
    'dY': f"{delta_y_sides_0645[0]:.4f}",
    'dX': f"{delta_x_sides_0645[0]:.4f}",
    'dY_corr': f"{vy_corrections_0645[0]:.4f}",
    'dX_corr': f"{vx_corrections_0645[0]:.4f}",
    'Y': f"{y_2_0645:.4f}",
    'X': f"{x_2_0645:.4f}"
})

# Rows for unknown points (U1, U2, ..., Un)
for i in range(num_unknown_points_0645):
    # current_station_id will be unknown_point_ids_0645[i]
    # The angle at this station is traverse_angles_input_0645[i+1] (since index 0 is P2 angle)
    # The azimuth from this station to the next is adjusted_azimuths_0645[i+2]
    # The length from this station to the next is traverse_lengths_input_0645[i+1]
    # The deltas from this station to the next are delta_y_sides_0645[i+1] etc.
    # The coordinates Y/X for this station are calculated_y/x_coords_0645[i+2] (P1, P2, U1, U2...)

    current_station_id_0645 = unknown_point_ids_0645[i]
    beta_angle_0645 = f"{traverse_angles_input_0645[i+1]:.4f}"
    azimuth_next_0645 = f"{adjusted_azimuths_0645[i+2]:.4f}"
    length_next_0645 = f"{traverse_lengths_input_0645[i+1]:.4f}"
    dY_next_0645 = f"{delta_y_sides_0645[i+1]:.4f}"
    dX_next_0645 = f"{delta_x_sides_0645[i+1]:.4f}"
    dY_corr_next_0645 = f"{vy_corrections_0645[i+1]:.4f}"
    dX_corr_next_0645 = f"{vx_corrections_0645[i+1]:.4f}"
    calculated_Y_0645 = f"{calculated_y_coords_0645[i+2]:.4f}"
    calculated_X_0645 = f"{calculated_x_coords_0645[i+2]:.4f}"

    table_rows_0645.append({
        'Station ID': current_station_id_0645,
        'Beta': beta_angle_0645,
        'd Beta': f"{V_i_0645:.4f}",
        't': azimuth_next_0645,
        'S': length_next_0645,
        'dY': dY_next_0645,
        'dX': dX_next_0645,
        'dY_corr': dY_corr_next_0645,
        'dX_corr': dX_corr_next_0645,
        'Y': calculated_Y_0645,
        'X': calculated_X_0645
    })

# P3 row. P3 is the last traverse angle, but the azimuth from P3 to P4 is t_2_0645
# The last traverse length is for the segment from the last unknown point to P3.
# The angle at P3 is traverse_angles_input_0645[-1]
# The azimuth t3_4 (final) is t_2_0645, as calculated initially.
table_rows_0645.append({
    'Station ID': point_id_3_0645,
    'Beta': f"{traverse_angles_input_0645[-1]:.4f}", # Angle at P3
    'd Beta': f"{V_i_0645:.4f}",
    't': f"{t_2_0645:.4f}", # Final azimuth P3 to P4
    'S': '', 
    'dY': '',
    'dX': '',
    'dY_corr': '',
    'dX_corr': '',
    'Y': f"{y_3_0645:.4f}",
    'X': f"{x_3_0645:.4f}"
})

# Row for Point ID 4 (Final known point, only coordinates)
table_rows_0645.append({
    'Station ID': point_id_4_0645,
    'Beta': '',
    'd Beta': '',
    't': '',
    'S': '',
    'dY': '',
    'dX': '',
    'dY_corr': '',
    'dX_corr': '',
    'Y': f"{y_4_0645:.4f}",
    'X': f"{x_4_0645:.4f}"
})


# Calculate sums for the last row
sum_beta_0645 = sum(traverse_angles_input_0645)
sum_d_beta_0645 = V_i_0645 * len(traverse_angles_input_0645)
sum_length_0645 = sum(traverse_lengths_input_0645)
sum_dY_0645 = sum(delta_y_sides_0645)
sum_dX_0645 = sum(delta_x_sides_0645)
sum_dY_corr_0645 = sum(vy_corrections_0645)
sum_dX_corr_0645 = sum(vx_corrections_0645)

# --- Print the table ---
print("\n" + "="*150)
print("{:^150}".format("Link Traverse Computation Table"))
print("="*150)

# Header Row
print(
    f"{'Station ID':<12} | "
    f"{'β (grad)':<10} | "
    f"{'δβ (grad)':<9} | "
    f"{'t (grad)':<12} | "
    f"{'S (m)':<10} | "
    f"{'ΔY (m)':<12} | "
    f"{'ΔX (m)':<12} | "
    f"{'δΔY(m)':<10} | "
    f"{'δΔX(m)':<10} | "
    f"{'Y (m)':<12} | "
    f"{'X (m)':<12} |"
)
print('-'*150)

# Data Rows
for row_data_0645 in table_rows_0645:
    print(
        f"{row_data_0645['Station ID']:<12} | "
        f"{row_data_0645['Beta']:<10} | "
        f"{row_data_0645['d Beta']:<9} | "
        f"{row_data_0645['t']:<12} | "
        f"{row_data_0645['S']:<10} | "
        f"{row_data_0645['dY']:<12} | "
        f"{row_data_0645['dX']:<12} | "
        f"{row_data_0645['dY_corr']:<10} | "
        f"{row_data_0645['dX_corr']:<10} | "
        f"{row_data_0645['Y']:<12} | "
        f"{row_data_0645['X']:<12} |"
    )

print("="*150)

# Summation Row
# Some values are sums, others are misclosures (errors).
# The image shows ΣΔY and ΣΔX as the misclosures, not the sum of deltas.
print(
    f"{'Σ=':<12} | "
    f"{sum_beta_0645:<10.4f} | "
    f"{sum_d_beta_0645:<9.4f} | "
    f"{'':<12} | "
    f"{sum_length_0645:<10.4f} | "
    f"{sum_dY_0645:<12.4f} | "
    f"{sum_dX_0645:<12.4f} | "
    f"{sum_dY_corr_0645:<10.4f} | "
    f"{sum_dX_corr_0645:<10.4f} | "
    f"{'ΔY=':<5}{fy_0645:<7.4f} | " # Display misclosure
    f"{'ΔX=':<5}{fx_0645:<7.4f} |"  # Display misclosure
)
print("="*150)


# Show errors and error limits
print("\n--- Summary of Errors and Limits ---")
print(f"Angular Misclosure (fβ): {fbeta_0645:.4f} grads")
print(f"Maximum Angular Misclosure (Fβ): {Fbeta_0645:.4f} grads")
print(f"Angular Misclosure Accepted: {'YES' if angular_misclosure_accepted_0645 else 'NO'}")

print(f"\nDeparture Error (fy): {fy_0645:.4f} m")
print(f"Limit of Departure Error (Fl): {Fl_0645:.4f} m")
print(f"Latitude Error (fx): {fx_0645:.4f} m")
print(f"Limit of Latitude Error (Fq): {Fq_0645:.4f} m")
print(f"Coordinate Misclosure Accepted: {'YES' if coordinate_misclosure_accepted_0645 else 'NO'}")

print("\n--- Final Check of Adjusted Totals ---")
print(f"Sum of Adjusted Delta Y: {sum_adjusted_delta_y_0645:.4f} m (Target: {expected_sum_delta_y_0645:.4f} m)")
print(f"Sum of Adjusted Delta X: {sum_adjusted_delta_x_0645:.4f} m (Target: {expected_sum_delta_x_0645:.4f} m)")

print(f"\nCalculated Y coordinate of {point_id_3_0645} (after adjustment): {calculated_y_coords_0645[-2]:.4f} m") # Last unknown or P3
print(f"Actual Y coordinate of {point_id_3_0645}: {y_3_0645:.4f} m")

print(f"Calculated X coordinate of {point_id_3_0645} (after adjustment): {calculated_x_coords_0645[-2]:.4f} m")
print(f"Actual X coordinate of {point_id_3_0645}: {x_3_0645:.4f} m")

# Verification for P4 coordinates (using calculated coordinates up to P3 and the t3_4 azimuth)
print(f"\nCalculated Y coordinate of {point_id_4_0645} (using actual {point_id_3_0645} and T3-T4): {y_3_0645 + delta_y_2_0645:.4f} m")
print(f"Actual Y coordinate of {point_id_4_0645}: {y_4_0645:.4f} m")

print(f"Calculated X coordinate of {point_id_4_0645} (using actual {point_id_3_0645} and T3-T4): {x_3_0645 + delta_x_2_0645:.4f} m")
print(f"Actual X coordinate of {point_id_4_0645}: {x_4_0645:.4f} m")
