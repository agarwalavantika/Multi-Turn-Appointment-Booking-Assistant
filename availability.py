AVAILABLE_SLOTS = {
    "2026-02-05": ["10:00", "14:00"],
    "2026-02-06": ["11:00", "15:00"]
}

def check_availability(date, time):
    return time in AVAILABLE_SLOTS.get(date, [])

def suggest_alternative(date):
    return AVAILABLE_SLOTS.get(date, [])
