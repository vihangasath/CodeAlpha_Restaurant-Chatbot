import json
import os

class Session:
    def __init__(self):
        self.context = ""
        self.temp_booking = {}
        self.current_order = []
        self.current_item = ""

    def reset(self):
        self.context = ""
        self.temp_booking = {}
        # We might want to keep the order even if we reset context, 
        # but for 'cancel' we usually wipe everything.
        
class LogicHandler:
    def __init__(self, menu_path, bookings_path):
        self.bookings_path = bookings_path
        with open(menu_path, 'r') as file:
            self.menu = json.load(file)

    def save_booking(self, booking_data):
        if os.path.exists(self.bookings_path):
            with open(self.bookings_path, 'r') as file:
                data = json.load(file)
        else:
            data = {"bookings": []}

        data['bookings'].append(booking_data)

        with open(self.bookings_path, 'w') as file:
            json.dump(data, file, indent=4)

    def handle_cancel(self, sentence, session):
        if sentence.lower() in ["cancel", "stop", "reset", "never mind"]:
            session.reset()
            return "Okay, I've cancelled that. What would you like to do now?"
        return None

    def handle_booking(self, sentence, session):
        if session.context == "waiting_for_name":
            session.temp_booking['name'] = sentence
            session.context = "waiting_for_time"
            return "Thanks! And what time should I book the table for?"

        elif session.context == "waiting_for_time":
            session.temp_booking['time'] = sentence
            session.context = "waiting_for_people" 
            return "Got it. Finally, for how many people?"

        elif session.context == "waiting_for_people":
            if sentence.isdigit():
                session.temp_booking['people'] = sentence
                self.save_booking(session.temp_booking)
                session.context = ""
                return "Perfect! I have booked that for you."
            else:
                return "Please enter a number (like '4') for the party size."
        return None

    def handle_menu(self, sentence, session):
        s = sentence.lower()

        # 1. Waiting for confirmation
        if session.context == "waiting_for_order_confirm":
            if "yes" in s or "sure" in s:
                session.current_order.append(session.current_item)
                session.context = "" 
                return f"Great! Added {session.current_item} to your order. Anything else?"
            else:
                session.context = "" 
                return "No problem. Let me know if you want something else."

        # 2. Check for menu items
        for item in self.menu:
            if item in s:
                session.current_item = item 
                price = self.menu[item]["price"]
                desc = self.menu[item]["desc"]
                session.context = "waiting_for_order_confirm"
                return f"The {item} is {desc} (${price}). Would you like to add it to your order?"
        return None
        
    def handle_bill(self, sentence, session):
        if "bill" in sentence.lower() or "check" in sentence.lower():
            if not session.current_order:
                 return "You haven't ordered anything yet!"
            
            bill_text = "--- Your Bill ---\n"
            total = 0
            for item in session.current_order:
                price = float(self.menu[item]["price"])
                total += price
                bill_text += f"{item}: ${price}\n"
            
            bill_text += f"Total: ${total:.2f}"
            session.current_order = [] 
            return bill_text
        return None