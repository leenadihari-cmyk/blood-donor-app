# Blood Donor Finder Application 💉🏥

A real-time blood donor matching application that connects donors with patients in need. Features AI-powered matching, instant notifications, and dual interfaces for donors and hospitals.

![Blood Connect](https://img.shields.io/badge/Blood-Donor--App-red?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge)
![Flask](https://img.shields.io/badge/Flask-3.0-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-success?style=for-the-badge)

---

## ✨ Features

### For Donors 👤
- 📱 **Easy Registration** - Quick sign-up with blood group & location
- 🎯 **Trust Score System** - Earn badges and increase trust score
- 🔔 **Real-time Alerts** - Get instant notifications for emergency requests
- 📊 **Personal Dashboard** - Track donations, badges, and requests
- ⚡ **Availability Toggle** - Set your availability status instantly

### For Hospitals 🏥
- 🏥 **Hospital Portal** - Separate login and dashboard
- 📋 **Request Management** - Create and track blood requests
- 🔍 **Donor Search** - Find verified donors by blood group & location
- 📈 **Analytics Dashboard** - View request statistics

### Technical Features 🚀
- 🤖 **AI-Powered Matching** - Smart algorithm prioritizes best matches
- 🔒 **Secure Authentication** - Password hashing with SHA-256
- 💾 **SQLite Database** - Lightweight and production-ready
- 🌐 **RESTful API** - Clean API architecture
- 📱 **Responsive Design** - Works on mobile and desktop
- ✨ **Smooth Animations** - Beautiful UI with animations

---

## 🛠️ Tech Stack
Category                            Technology

Backend                             Python, Flask

Database                            SQLite,SQLAlchemy

Frontend                            HTML5, CSS3, JavaScript

Authentication                      Session-based

API                                 RESTful JSON API

## Installation

Prerequisites
Python 3.8 or higher
Git

Step 1: Clone the Repository
git clone https://github.com/YOUR_USERNAME/blood-donor-app.git
cd blood-donor-app

Step 2: Create Virtual Environment
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python -m venv venv
source venv/bin/activate

Step 3: Install Dependencies
pip install -r requirements.txt

Step 4: Run the Application
python app.py

Step 5: Open in Browser
http://localhost:8000



📂 Project Structure

blood-donor-app/
├── 📄 app.py                 # Main Flask application
├── 📄 database.py            # Database models
├── 📄 requirements.txt      # Python dependencies
├── 📄 README.md             # This file
└── 📁 static/               # Frontend files
    ├── 📄 index.html         # Home & registration page
    ├── 📄 login.html         # Donor login page
    ├── 📄 hospital.html      # Hospital login/register
    ├── 📄 donor-dashboard.html    # Donor dashboard
    ├── 📄 hospital-dashboard.html # Hospital dashboard
    ├── 📄 style.css          # Styling
    └── 📄 app.js            # Frontend JavaScript