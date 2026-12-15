# Initial room state
occupied_status = False
presence_count = 0
seconds_without_confirmed_presence = 0
vacancy_delay = 20
light_on = False

# Each pair is one check: (PIR reading, mmWave reading)
sensor_checks = [
    (False, False),
    (True, False),
    (True, True),
    (True, True),
]

# Process each sensor check
for pir_detected, mmwave_detected in sensor_checks:
    presence_detected = pir_detected or mmwave_detected

    if presence_detected:
        presence_count += 1
    else:
        presence_count = 0

    if presence_count >= 3:
        occupied_status = True
        seconds_without_confirmed_presence = 0
    elif occupied_status and not presence_detected and presence_count == 0:
        seconds_without_confirmed_presence += 1

    if (
        occupied_status
        and seconds_without_confirmed_presence >= vacancy_delay
    ):
        occupied_status = False
        light_on = False