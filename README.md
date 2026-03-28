# 🌦️ Weather-Aware Order Processing System

## 🚀 Overview
This project is a backend system that processes customer orders and checks real-time weather conditions to predict potential delivery delays.

It demonstrates real-world backend engineering concepts like:
- Asynchronous programming
- API integration
- Error handling
- Batch processing systems

---

## 🧠 Problem Statement
Deliveries can be affected by adverse weather conditions. This system automates the process of detecting such conditions and updating order statuses accordingly.

---

## ⚙️ How It Works

1. Reads order data from `orders.json`
2. Fetches live weather data for each city using an API
3. Processes requests concurrently using `asyncio`
4. Applies business logic to detect delays
5. Updates order status:
   - ✅ On Time
   - ⚠️ Delayed
6. Generates a personalized customer message if delayed
7. Saves results in `updated_orders.json`

---

## ⚡ Key Features

- 🔄 Parallel API calls using `asyncio` + `aiohttp`
- 🌍 Real-time weather data integration
- 🧠 Intelligent delay detection logic
- 🤖 AI-style personalized apology messages
- 🛡️ Robust error handling (invalid city / API failure)
- 📊 Summary report generation

---

## 📂 Project Structure

weather-order-checker/ │ ├── orders.json              # Input data ├── updated_orders.json      # Output data ├── script.py                # Main logic ├── requirements.txt         # Dependencies └── README.md


---

## 🧪 Sample Output

📊 Summary Report: successfully 
 On Time: 3
 ⚠️ Delayed: 1
 ❌ Errors: 0

---

## 🧠 Business Logic

Orders are marked as **Delayed** if weather includes:
- Rain
- Snow
- Storm
- Extreme conditions
- Fog / Smoke / Mist

---

## 🤖 Example Message
Hi Bob, your order to Mumbai is delayed due to smoke. We appreciate your patience!



