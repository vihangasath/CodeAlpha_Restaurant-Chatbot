import customtkinter as ctk
import os
import threading
from src.brain import Brain
from src.logic import LogicHandler, Session

# --- CONFIGURATION ---
ctk.set_appearance_mode("Dark")  # Modes: "System" (standard), "Dark", "Light"
ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"

class ChatApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # 1. Setup Window
        self.title("Restaurant Bot 🤖")
        self.geometry("500x700")

        # 2. Initialize Backend (The Brain & Logic)
        self.initialize_backend()

        # 3. Create GUI Layout
        self.create_widgets()
        
        # 4. Start Session
        self.session = Session()
        self.display_message("Bot", "Hello! I can help with Reservations and Orders. How can I help you?")

    def initialize_backend(self):
        """Load the AI and Logic handlers."""
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        DATA_DIR = os.path.join(BASE_DIR, 'data')
        MODEL_PATH = os.path.join(BASE_DIR, 'models', 'chatbot_model.h5')

        self.brain = Brain(
            model_path=MODEL_PATH,
            data_path=os.path.join(DATA_DIR, 'training_data.pkl'),
            intents_path=os.path.join(DATA_DIR, 'intents.json')
        )

        self.logic = LogicHandler(
            menu_path=os.path.join(DATA_DIR, 'menu.json'),
            bookings_path=os.path.join(DATA_DIR, 'bookings.json')
        )

    def create_widgets(self):
        # Chat Display Area (Scrollable)
        self.chat_display = ctk.CTkTextbox(self, width=460, height=550, corner_radius=10)
        self.chat_display.grid(row=0, column=0, columnspan=2, padx=20, pady=20, sticky="nsew")
        self.chat_display.configure(state="disabled") # Read-only for user

        # Input Field
        self.entry_msg = ctk.CTkEntry(self, placeholder_text="Type your message...", width=350, height=40, corner_radius=20)
        self.entry_msg.grid(row=1, column=0, padx=20, pady=10, sticky="w")
        self.entry_msg.bind("<Return>", self.send_message) # Allow hitting 'Enter' key

        # Send Button
        self.btn_send = ctk.CTkButton(self, text="Send ➤", command=self.send_message, width=80, height=40, corner_radius=20)
        self.btn_send.grid(row=1, column=1, padx=10, pady=10, sticky="e")

        # Grid configuration
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

    def display_message(self, sender, message):
        """Helper to print messages to the chat window."""
        self.chat_display.configure(state="normal") # Unlock to write
        
        if sender == "You":
            self.chat_display.insert("end", f"\nYou: {message}\n")
        else:
            self.chat_display.insert("end", f"\n🤖 Bot: {message}\n")
            
        self.chat_display.see("end") # Auto-scroll to bottom
        self.chat_display.configure(state="disabled") # Lock again

    def send_message(self, event=None):
        msg = self.entry_msg.get()
        if not msg:
            return

        # 1. Show User Message
        self.display_message("You", msg)
        self.entry_msg.delete(0, "end")

        # 2. Process Response (The Pipeline)
        # We use a slight delay or thread usually, but direct call is fine for simple bots
        response = self.process_input(msg)
        
        # 3. Show Bot Response
        if response:
            self.display_message("Bot", response)

    def process_input(self, message):
        """The exact same logic pipeline from main.py"""
        
        # A. Check for Cancel
        resp = self.logic.handle_cancel(message, self.session)
        if resp: return resp

        # B. Check for Booking
        resp = self.logic.handle_booking(message, self.session)
        if resp: return resp

        # C. Check for Menu
        resp = self.logic.handle_menu(message, self.session)
        if resp: return resp

        # D. Check for Bill
        resp = self.logic.handle_bill(message, self.session)
        if resp: return resp

        # E. AI Brain
        ints = self.brain.predict(message)
        
        # Trigger Reservation Intent
        if ints and ints[0]['intent'] == 'reservations':
            self.session.context = "waiting_for_name"
            return "Sure, I can help with that! First, what is your Name?"
        
        # Default AI Response
        return self.brain.get_response(ints)

if __name__ == "__main__":
    app = ChatApp()
    app.mainloop()