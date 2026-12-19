import time
room_settings = rooms = {
    "Study": {
        "vacancy_delay": 20
    },
    "Hallway": {
        "vacancy_delay": 5
    },
    "Bedroom": {
        "vacancy_delay": 30
    }
}
# Initial room state
occupied_status = False
presence_count = 0
seconds_without_confirmed_presence = 0
vacancy_delay = room_settings["vacancy_delay"]
light_on = False

# Each pair is one check: (PIR reading, mmWave reading)
sensor_checks = [
    (False, False, False),
    (False, False, True),
    (True, False, False),
    (True, True, False),
    (True, True, True),
]
sensor_checks += [(False, False, False)] * vacancy_delay

# Process each sensor check
for pir_detected, mmwave_detected, room_is_bright in sensor_checks:
    presence_detected = pir_detected or mmwave_detected

    # Make the lighting decision
    if room_is_bright:
        light_on = False
    elif presence_detected:
        light_on = True

    # Count consecutive presence readings
    if presence_detected:
        presence_count += 1
    else:
        presence_count = 0

    # Confirm occupancy after 3 consecutive presence readings
    if presence_count >= 3:
        occupied_status = True
        seconds_without_confirmed_presence = 0
    elif occupied_status and not presence_detected and presence_count == 0:
        seconds_without_confirmed_presence += 1

    # Make the room vacant when its delay expires
    if (
        occupied_status
        and seconds_without_confirmed_presence >= vacancy_delay
    ):
        occupied_status = False
        light_on = False

    print(
    "PIR:", pir_detected,
    "| mmWave:", mmwave_detected,
    "| Bright:", room_is_bright,
    "| Occupied:", occupied_status,
    "| Vacancy timer:", seconds_without_confirmed_presence,
    "| Light on:", light_on
    )

    time.sleep(1)