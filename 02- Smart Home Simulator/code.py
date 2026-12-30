import time

# Room settings (vacancy delays in seconds)
rooms = {
    "Study": {
        "vacancy_delay": 20,
        "light_power_w": 12,
        "fan_power_w": 60
    },
    "Hallway": {
        "vacancy_delay": 5,
        "light_power_w": 12,
        "fan_power_w": 60
    },
    "Bedroom": {
        "vacancy_delay": 30,
        "light_power_w": 12,
        "fan_power_w": 60
    }
}

# Each room gets its own state
room_states = {}

for room_name in rooms:
    room_states[room_name] = {
        "occupied_status": False,
        "presence_count": 0,
        "seconds_without_confirmed_presence": 0,
        "light_on": False,
        "fan_on": False
    }

# Each reading contains PIR, mmWave, and room_is_bright
# Each room starts with the same number of checks
sensor_checks = {
    "Study": [
        (False, False, False),
        (False, False, True),
        (True, False, False),
        (True, True, False),
        (True, True, True)
    ],
    "Hallway": [
        (False, False, True),
        (False, False, True),
        (True, False, False),
        (False, True, False),
        (False, True, False)
    ],
    "Bedroom": [
        (False, False, False),
        (False, False, False),
        (False, False, False),
        (False, False, False),
        (False, False, False)
    ]
}

temperature_readings = {
    "Study": [25, 29, 27, 26],
    "Hallway": [24, 28, 27, 25],
    "Bedroom": [26, 30, 27, 25]
}

# Add enough no-presence checks for the longest vacancy delay
longest_delay = max(settings["vacancy_delay"] for settings in rooms.values())

for room_name in rooms:
    sensor_checks[room_name] += [(False, False, False)] * longest_delay



# Process all rooms once per simulated second
for check_number in range(len(sensor_checks["Study"])):
    for current_room in rooms:
        room_state = room_states[current_room]
        vacancy_delay = rooms[current_room]["vacancy_delay"]

        pir_detected, mmwave_detected, room_is_bright = (
            sensor_checks[current_room][check_number]
        )
        presence_detected = pir_detected or mmwave_detected
         
        #Readtemperature reading
        if check_number < len(temperature_readings[current_room]):
            temperature = temperature_readings[current_room][check_number]
        else:
            temperature = temperature_readings[current_room][-1]

        if presence_detected:
            room_state["presence_count"] += 1
        else:
            room_state["presence_count"] = 0

        if room_state["presence_count"] >= 3:
            room_state["occupied_status"] = True
            room_state["seconds_without_confirmed_presence"] = 0
        elif room_state["occupied_status"] and not presence_detected:
            room_state["seconds_without_confirmed_presence"] += 1

        if (
            room_state["occupied_status"]
            and room_state["presence_count"] == 0
            and room_state["seconds_without_confirmed_presence"] >= vacancy_delay
        ):
            room_state["occupied_status"] = False

        if room_is_bright:
            room_state["light_on"] = False
        elif presence_detected or room_state["occupied_status"]:
            room_state["light_on"] = True
        else:
            room_state["light_on"] = False


        # Control the fan
        if temperature >= 28:
            room_state["fan_on"] = True
        elif temperature <= 26:
            room_state["fan_on"] = False

        light_power = rooms[current_room]["light_power_w"]
        fan_power = rooms[current_room]["fan_power_w"]
        current_power = 0

        if room_state["light_on"]:
            current_power += light_power

        if room_state["fan_on"]:
            current_power += fan_power



        print(
            current_room,
            "| PIR:", pir_detected,
            "| mmWave:", mmwave_detected,
            "| Bright:", room_is_bright,
            "| Presence count:", room_state["presence_count"],
            "| Occupied:", room_state["occupied_status"],
            "| Vacancy timer:", room_state["seconds_without_confirmed_presence"],
            "| Light on:", room_state["light_on"],
            "| Temperature (C):", temperature,
            "| Fan on:", room_state["fan_on"],
            "| Light Power (W):", light_power,
            "| Fan Power (W):",fan_power, 
            "| Current Power (W):", current_power, 
        )

    time.sleep(1)