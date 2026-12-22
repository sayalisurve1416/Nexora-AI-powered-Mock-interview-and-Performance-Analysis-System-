# 🚀 Nexora
### AI-Powered Mock Interview & Performance Analysis System

**Your Next Level Starts Here.**

Nexora is a web-based interview preparation platform designed to help students prepare for placement opportunities through mock interviews, aptitude practice, and an organized interview question bank.

The platform provides a structured environment where users can practice interview questions, improve problem-solving skills, and review their practice results.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 🔐 User Authentication | Secure user registration, login and logout |
| 📊 Interactive Dashboard | Centralized access to project features |
| 💼 Interview Question Bank | Questions organized by company, topic and difficulty |
| 🎤 Mock Interview | Practice interview questions and submit answers |
| 🧠 Aptitude Practice | Solve aptitude and reasoning-based MCQs |
| 📈 Result Evaluation | View practice scores and submitted answers |
| 🛠️ Admin Panel | Add, edit and delete interview questions |
| 🌙 Dark/Light Mode | Switch between different visual themes |

## 🛠️ Tech Stack

**Frontend**
- HTML5
- CSS3
- JavaScript

**Backend**
- Python
- Flask
- Flask Sessions
- MySQL Connector

**Database**
- MySQL

**Development Tools**
- Visual Studio Code
- Python Virtual Environment
- python-dotenv

## 🏗️ System Architecture

```text
             NEXORA
                |
        Frontend Interface
       HTML | CSS | JavaScript
                |
          Flask Backend
                |
        Application Logic
                |
         MySQL Connector
                |
          MySQL Database
```

## 📂 Project Structure

```text
Nexora/
│
├── app.py
├── requirements.txt
├── schema.sql
├── .env
├── .gitignore
│
├── templates/
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── aptitude_practice.html
│   ├── aptitude_result.html
│   └── ...
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
└── README.md
```

*The structure is an overview. Refer to the repository for the complete project files.*

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Nexora.git
```

### 2. Navigate to the Project Directory

```bash
cd Nexora
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the root directory:

```env
DB_HOST=localhost
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=nexora
SECRET_KEY=your_secret_key
```

Replace the sample values with your local MySQL configuration.

### 7. Configure the Database

1. Start your MySQL server.
2. Create a database named `nexora`.
3. Execute the provided `schema.sql` file.
4. Verify your database credentials in `.env`.

### 8. Run the Application

```bash
python app.py
```

Open your browser:

```text
http://127.0.0.1:5000/
```

## 🎯 Project Objectives

- Provide an accessible interview preparation platform.
- Help students practice technical and HR interview questions.
- Improve aptitude and logical reasoning skills.
- Organize company-wise interview preparation.
- Allow users to review their practice performance.

## 🔮 Future Scope

- AI-powered answer evaluation and personalized feedback.
- Voice-based mock interview functionality.
- Speech recognition and response analysis.
- Advanced performance analytics.
- Personalized learning recommendations.

## 🔒 Security

- Sensitive configuration values are stored in environment variables.
- Database credentials should not be exposed publicly.
- User sessions are managed through Flask Sessions.

## 👩‍💻 About the Project

Nexora is an academic project developed to support students in their interview and placement preparation journey.

**Project Name:** Nexora  
**Tagline:** Your Next Level Starts Here.  
**Domain:** Web Development | Interview Preparation

> **Note:** Company-wise questions are intended for practice and preparation. They are not guaranteed to be the exact questions asked in actual recruitment interviews.

---

<p align="center">
  <b>🚀 NEXORA — Prepare. Practice. Progress.</b>
</p>
