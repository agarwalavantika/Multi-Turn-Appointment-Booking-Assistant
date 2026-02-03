class ConversationState:
    def __init__(self):
        self.intent = None
        self.slots = {
            "service": None,
            "date": None,
            "time": None,
            "name": None,
            "contact": None
        }
        self.failure_count = 0
        self.booking_confirmed = False

    def update_slots(self, updated_slots):
        for key, value in updated_slots.items():
            if key in self.slots and value:
                self.slots[key] = value
