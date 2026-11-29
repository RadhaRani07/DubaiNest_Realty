# DubaiNest Realty 🏙️

### A Premium Real Estate Website Built with Python Flask

DubaiNest Realty is a modern, responsive real estate website designed to showcase premium property listings in Dubai. It includes property search, detailed property pages, customer enquiry management, and an admin dashboard.

## 🚀 Features

- **Property Listings:** Browse apartments, villas, and penthouses.
- **Smart Property Search:** Filter properties by location, property type, and budget.
- **Property Details:** View property descriptions, prices, images, and features.
- **Customer Enquiries:** Submit enquiries through an interactive contact form.
- **Admin Authentication:** Secure admin login using environment-based credentials.
- **Admin Dashboard:** View property statistics and customer enquiries.
- **Property Management:** Add, edit, and delete property listings.
- **Enquiry Management:** Search and manage customer enquiries.
- **Responsive Design:** User-friendly layout for desktop and mobile screens.
- **SQLite Database:** Store property listings and customer enquiries.

## 📸 Website Screenshots

The following screenshots showcase the DubaiNest Realty website and its admin interface.

### Homepage
![Homepage](screenshots/Screenshot%202026-11-28%20225441.png)

### Property Listings
![Properties](screenshots/Screenshot%202026-11-28%20225500.png)

### Property Details
![Property Details](screenshots/Screenshot%202026-11-28%20225519.png)

### Admin Login
![Admin Login](screenshots/Screenshot%202026-11-28%20225536.png)

### Admin Dashboard
![Admin Dashboard](screenshots/Screenshot%202026-11-28%20225556.png)

### Additional Website Screenshot
![Website Screenshot](screenshots/Screenshot%202026-11-28%20225611.png)

![Website Screenshot](screenshots/Screenshot%202026-11-28%20231024.png)

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| SQLite | Database |
| HTML5 | Website structure |
| CSS3 | Styling and responsive design |
| JavaScript | Interactive functionality |

## 📁 Project Structure

```text
DubaiNest_Realty/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── screenshots/
│   ├── Screenshot 2026-11-28 225441.png
│   ├── Screenshot 2026-11-28 225500.png
│   ├── Screenshot 2026-11-28 225519.png
│   ├── Screenshot 2026-11-28 225536.png
│   ├── Screenshot 2026-11-28 225556.png
│   ├── Screenshot 2026-11-28 225611.png
│   └── Screenshot 2026-11-28 231024.png
│
├── static/
│   ├── style.css
│   └── script.js
│
└── templates/
    ├── index.html
    ├── admin.html
    ├── login.html
    ├── properties.html
    ├── property_form.html
    └── property_details.html
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/RadhaRani07/DubaiNest_Realty.git
```

### 2. Navigate to the Project Folder

```bash
cd DubaiNest_Realty
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Set these environment variables before running the application:

```powershell
$env:FLASK_SECRET_KEY = "your-secret-key"
$env:ADMIN_USERNAME = "your-admin-username"
$env:ADMIN_PASSWORD = "your-admin-password"
```

Use your own secure values. Never publish actual passwords or secret keys.

### 7. Run the Application

```bash
python app.py
```

Open your browser:

```text
http://127.0.0.1:5000
```

## 🔐 Admin Dashboard

The admin dashboard provides:

- Property statistics
- Property listing management
- Add, edit, and delete property options
- Customer enquiry management
- Enquiry search functionality

Admin credentials are configured through environment variables.

## 🎯 Project Objective

The objective of DubaiNest Realty is to demonstrate full-stack web development skills by combining Python Flask, SQLite, HTML, CSS, and JavaScript to build a real estate management platform.

## ⚠️ Disclaimer

DubaiNest Realty is a portfolio and educational demonstration project. Property listings and related content are fictional sample data and do not represent verified real estate offers.

## 👩‍💻 Developer

**Radha Rani**

B.Tech CSE (Artificial Intelligence & Machine Learning) Student

- GitHub: [RadhaRani07](https://github.com/RadhaRani07)
- Project Repository: [DubaiNest Realty](https://github.com/RadhaRani07/DubaiNest_Realty)

---

⭐ If you find this project interesting, feel free to explore the repository!