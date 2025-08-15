# Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Start MySQL Server
- Make sure MySQL server is running on your system
- Default credentials in the app: `root` / `1234`
- You can change these in `sms.py` if needed

### Step 3: Run the Application
```bash
python main.py
```

## 🔑 Login Credentials
- **Username:** `Saqib`
- **Password:** `1234`

## 📊 Database Connection
1. Click "Connect Database" button
2. Use default settings (localhost, root, 1234)
3. Click "CONNECT"

## 🆘 Troubleshooting

### If you get import errors:
```bash
pip install Pillow ttkthemes pymysql
```

### If MySQL connection fails:
- Check if MySQL server is running
- Verify credentials in `sms.py`
- Run `setup_database.sql` manually in MySQL

### If images don't load:
- The app will fall back to text labels
- Add your own images: `bg.png`, `profile.png`, `student.png`

## 🧪 Test the System
Run the test script to verify everything works:
```bash
python test_app.py
```

## 📁 Project Structure
```
StudentManagementSystem/
├── main.py              # Login system
├── sms.py               # Main application
├── requirements.txt     # Dependencies
├── setup_database.sql  # Database setup
├── test_app.py         # Test script
├── README.md           # Full documentation
└── QUICK_START.md      # This file
```

## 🎯 Next Steps
- Add more student management features
- Implement search functionality
- Add data export capabilities
- Customize the UI theme
