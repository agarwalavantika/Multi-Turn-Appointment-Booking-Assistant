import json
from state import ConversationState
from availability import check_availability, suggest_alternative

state = ConversationState()


def call_llm(user_input, state):
    """
    Simulated LLM layer.
    Handles:
    - Intent detection
    - Slot extraction
    - Conversation progression logic
    """

    user_input_lower = user_input.lower()

    # -------------------
    # Intent Detection
    # -------------------
    if "book" in user_input_lower:
        intent = "book_appointment"
    elif "cancel" in user_input_lower:
        intent = "cancel_appointment"
    elif "reschedule" in user_input_lower:
        intent = "reschedule_appointment"
    else:
        intent = state.intent or "unknown"

    updated_slots = {}

    # -------------------
    # Slot Extraction
    # -------------------

    # Service detection (basic fuzzy)
    if "hair" in user_input_lower:
        updated_slots["service"] = "haircut"

    # Date detection
    if "2026-" in user_input:
        updated_slots["date"] = user_input.strip()

    # Time detection
    if ":" in user_input:
        updated_slots["time"] = user_input.strip()

    # -------------------
    # Temporary slot merge for decision logic
    # -------------------
    temp_slots = state.slots.copy()
    for k, v in updated_slots.items():
        temp_slots[k] = v

    response = ""
    needs_clarification = True

    # -------------------
    # Booking Flow Logic
    # -------------------
    if intent == "book_appointment":

        if not temp_slots["service"]:
            response = "What service would you like to book?"

        elif not temp_slots["date"]:
            response = "What date would you prefer? (YYYY-MM-DD)"

        elif temp_slots["date"] not in ["2026-02-05", "2026-02-06"]:
            response = (
                "That date is unavailable. Available dates are "
                "2026-02-05 or 2026-02-06."
            )

        elif not temp_slots["time"]:
            response = "What time would you prefer?"

        elif not check_availability(temp_slots["date"], temp_slots["time"]):
            alternatives = suggest_alternative(temp_slots["date"])
            response = (
                f"That time is unavailable. Available times are: {alternatives}"
            )

        else:
            response = (
                f"Your appointment for {temp_slots['service']} on "
                f"{temp_slots['date']} at {temp_slots['time']} "
                f"has been successfully booked. Thank you!"
            )
            needs_clarification = False

    else:
        response = "Could you clarify your request?"

    return json.dumps({
        "intent": intent,
        "response": response,
        "updated_slots": updated_slots,
        "needs_clarification": needs_clarification
    })


# -------------------
# Main Conversation Loop
# -------------------
print("Appointment Booking Assistant Started. Type 'exit' to quit.\n")

while True:

    if state.booking_confirmed:
        print("Bot: The session has ended. Type 'exit' to quit.")
        continue

    user_input = input("User: ")

    if user_input.lower() in ["exit", "quit"]:
        print("Bot: Goodbye!")
        break

    raw_response = call_llm(user_input, state)

    try:
        parsed = json.loads(raw_response)
    except:
        print("Bot: Sorry, something went wrong.")
        continue

    # Update state
    state.intent = parsed.get("intent")
    state.update_slots(parsed.get("updated_slots", {}))

    bot_response = parsed.get("response", "")
    print("Bot:", bot_response)

    # Mark booking complete
    if "successfully booked" in bot_response.lower():
        state.booking_confirmed = True
