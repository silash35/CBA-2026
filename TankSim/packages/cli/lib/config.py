# def get_config(t: float) -> dict:
#     if t < 250:
#         sp = 10.3644
#     elif t < 2800:
#         sp = 24.0
#     else:
#         sp = 11.0

#     if t < 2600:
#         switches = [True, True]
#     else:
#         switches = [False, False]

#     return {
#         "sp": sp,
#         "noise_intensity": 0.5,
#         "switches": switches,
#         "alfas": [0.56, 0.3],
#     }

# simulation_time = 1.5 * 60 * 60  # seconds


def get_config(t: float) -> dict:
    sp = 12.0

    if t < 0.5 * 60 * 60:
        switches = [True, True]
    elif t < 1.25 * 60 * 60:
        switches = [False, False]
    else:
        switches = [True, True]

    return {
        "sp": sp,
        "noise_intensity": 0.0,
        "switches": switches,
        "alfas": [0.50, 0.40],
    }


simulation_time = 1.75 * 60 * 60  # seconds
