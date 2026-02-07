# 🤖 AI Restaurant Chatbot

A smart, full-stack chatbot application designed for restaurant management. It handles table reservations, takes food orders with a dynamic menu, and calculates bills—all wrapped in a modern GUI.

## 🌟 Key Features

* **🧠 Neural Network Brain:** Uses TensorFlow/Keras to understand natural language intents (not just keywords).
* **💾 Persistent Memory:** Saves bookings to a JSON database so they survive restarts.
* **🍔 Dynamic Menu:** Reads items and prices from an external file (`menu.json`), allowing easy updates.
* **🛒 Order Management:** Tracks a user's session, takes multiple orders, and generates a final bill.
* **🛡️ Input Validation:** "The Bouncer" logic ensures valid data (e.g., party size must be a number).
* **🎨 Modern GUI:** Built with `CustomTkinter` for a sleek, dark-mode desktop experience.

## 📂 Project Structure

This project follows a modular industry-standard architecture:

```text
chat_bot/
├── data/                 # JSON databases (menu, bookings, intents)
├── models/               # Trained AI models (.h5)
├── src/                  # Source code (Logic & Brain)
│   ├── brain.py          # AI prediction engine
│   ├── logic.py          # Business logic (bookings, orders)
│   └── utils.py          # NLP helper functions
├── app.py                # Main GUI Application (Run this!)
└── main.py               # CLI Version (Terminal mode)
