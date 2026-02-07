import os
from src.brain import Brain
from src.logic import LogicHandler, Session

# 1. Configuration (Paths)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')
MODEL_PATH = os.path.join(BASE_DIR, 'models', 'chatbot_model.h5')

# 2. Initialize Components
print("Initializing Brain... 🧠")
brain = Brain(
    model_path=MODEL_PATH,
    data_path=os.path.join(DATA_DIR, 'training_data.pkl'),
    intents_path=os.path.join(DATA_DIR, 'intents.json')
)

print("Initializing Logic... ⚙️")
logic = LogicHandler(
    menu_path=os.path.join(DATA_DIR, 'menu.json'),
    bookings_path=os.path.join(DATA_DIR, 'bookings.json')
)

# 3. Create a User Session
session = Session()

print("--- System Online. Type 'quit' to exit ---")

while True:
    message = input("You: ")
    if message.lower() == "quit":
        break

    # --- PIPELINE START ---

    # 1. Check for Cancel
    response = logic.handle_cancel(message, session)
    if response:
        print(f"Bot: {response}")
        continue

    # 2. Check for Booking Logic
    response = logic.handle_booking(message, session)
    if response:
        print(f"Bot: {response}")
        continue

    # 3. Check for Menu Logic
    response = logic.handle_menu(message, session)
    if response:
        print(f"Bot: {response}")
        continue
        
    # 4. Check for Bill
    response = logic.handle_bill(message, session)
    if response:
        print(f"Bot: {response}")
        continue

    # 5. AI Brain (Fallback)
    ints = brain.predict(message)
    
    # Check if AI triggered a "reservations" intent
    if ints and ints[0]['intent'] == 'reservations':
        session.context = "waiting_for_name"
        print("Bot: Sure, I can help with that! First, what is your Name?")
    else:
        # Standard AI response
        response = brain.get_response(ints)
        print(f"Bot: {response}")