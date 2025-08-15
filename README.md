# Student Management System

A simple GUI-based Student Management System built with Python Tkinter and MySQL.

## Features

- User authentication (Login system)
- Add new students
- Search students
- Update student information
- Delete students
- Show all students
- Export student data
- MySQL database integration
- Modern themed UI

## Prerequisites

- Python 3.6 or higher
- MySQL Server
- pip (Python package installer)

## Installation

1. **Clone or download the project files**

2. **Install required Python packages:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up MySQL Database:**
   - Make sure MySQL server is running
   - The application will automatically create the database and table when you connect

## Usage

1. **Run the application:**
   ```bash
   python main.py
   ```

2. **Login:**
   - Username: `Saqib`
   - Password: `1234`

3. **Connect to Database:**
   - Click "Connect Database" button
   - Default settings:
     - Host: localhost
     - Username: root
     - Password: 1234
   - Click "CONNECT"

4. **Use the System:**
   - Add Student: Add new student records
   - Search Student: Find students by criteria
   - Update Student: Modify existing student information
   - Delete Student: Remove student records
   - Show Student: Display all students in a table
   - Export Student: Export data to external format

## Database Schema

The system creates a `student` table with the following fields:
- ID (Primary Key)
- Name
- Mobile Number
- Email
- Address
- Gender
- Date of Birth
- Added Date
- Added Time

## File Structure

- `main.py` - Login system and main entry point
- `sms.py` - Main application with student management functionality
- `requirements.txt` - Python dependencies
- `README.md` - This file
- Image files (bg.png, profile.png, student.png) - UI assets

## Troubleshooting

- **Database Connection Issues:** Ensure MySQL server is running and credentials are correct
- **Image Loading Errors:** The application will fall back to text if image files are missing
- **Import Errors:** Make sure all required packages are installed using `pip install -r requirements.txt`

## Customization

- Modify database credentials in `sms.py` if needed
- Change login credentials in `main.py`
- Add your own images for better UI
- Customize the theme by changing the ttkthemes theme in `sms.py`

## Security Notes

- This is a basic implementation for educational purposes
- In production, implement proper password hashing and security measures
- Use environment variables for database credentials
- Implement proper input validation and sanitization

## License

This project is open source and available under the MIT License.
