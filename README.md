# CommitSync 🚀

[![CI](https://github.com/harshith1432/Professional-Meeting-Assurance-System/actions/workflows/ci.yml/badge.svg)](https://github.com/harshith1432/Professional-Meeting-Assurance-System/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) ![Python](https://img.shields.io/badge/python-3.12-blue.svg)

**CommitSync** is a premium, Professional Meeting Assurance and Commitment Management System designed to eliminate wasted time due to missed or delayed meetings. Unlike traditional scheduling tools, CommitSync focuses on **Accountability**, **Verification**, and **Smart Rescheduling**.

![Dashboard Display](https://img.shields.io/badge/UI-Glassmorphism-blueviolet)
![Backend](https://img.shields.io/badge/Backend-Flask-green)
![Database](https://img.shields.io/badge/Database-PostgreSQL-blue)

## ✨ Core Features

*   **Premium Glassmorphic UI**: A modern, professional interface designed for high-end user experiences.
*   **Role-Based Access Control**: Secure login for Admins, Managers, and Employees.
*   **Smart Calendar**: Interactive visual scheduling with drag-and-drop support.
*   **Mutual Meeting Visibility**: Meetings are automatically linked between organizers and participants (via email).
*   **Automatic Rescheduling Engine**: Suggests new times and notifies all parties when someone becomes unavailable.
*   **Real-time Notifications**: In-app alerts and simulated communication logs (Email/SMS).
*   **Meeting History & Logs**: Complete accountability with automated status tracking.
*   **Admin Dashboard**: Global oversight of users and system settings.

## 🛠️ Technology Stack

*   **Frontend**: HTML5, CSS3 (Vanilla CSS), JavaScript (ES6+), FullCalendar API.
*   **Backend**: Python Flask, Flask-SQLAlchemy, Flask-Login, Flask-Bcrypt, Flask-Cors.
*   **Database**: PostgreSQL (Hosted on Neon).
*   **Security**: Password hashing with Bcrypt, CSRF protection, and session-based authentication.

## 🚀 Getting Started

### Prerequisites

*   Python 3.8+
*   PostgreSQL Database

### Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/harshith1432/Professional-Meeting-Assurance-System.git
    cd Professional-Meeting-Assurance-System
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure Environment Variables**:
    Create a `.env` file in the root directory and add:
    ```env
    SECRET_KEY=your_secret_key
    DATABASE_URL=your_postgresql_url
    ```

4.  **Initialize the Database**:
    ```bash
    python init_db.py
    ```

5.  **Run the application**:
    ```bash
    python run.py
    ```
    Access the app at `http://127.0.0.1:5000`.

## 📂 Project Structure

```text
├── app/
│   ├── models/          # SQLAlchemy Models
│   ├── routes/          # API Blueprints
│   ├── services/        # Business Logic (Notifications, Rescheduling)
│   ├── static/          # CSS, JS, Images
│   └── templates/       # HTML Components
├── run.py               # Entry Point
├── init_db.py           # Database Seeder
├── requirements.txt     # Dependencies
└── .env                 # Configuration (Ignored)
```

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---
Built with ❤️ by [CommitSync Team]
