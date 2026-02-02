"""
Face Recognition Attendance System
A modern web application for automated attendance tracking using facial recognition
"""

from flask import Flask, render_template, request, jsonify, send_file
import sqlite3
import face_recognition
import numpy as np
import base64
import io
from PIL import Image
from datetime import datetime
import pytz
import csv
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here-change-in-production'

# Set your timezone - Change this to your timezone
TIMEZONE = pytz.timezone('Asia/Kolkata')  # For India
# Other examples:
# TIMEZONE = pytz.timezone('America/New_York')  # USA Eastern
# TIMEZONE = pytz.timezone('Europe/London')     # UK
# TIMEZONE = pytz.timezone('Asia/Dubai')        # Dubai

# Database initialization
def init_db():
    """Initialize SQLite database with required tables"""
    conn = sqlite3.connect('instance/attendance.db')
    cursor = conn.cursor()
    
    # Users table - stores registered users and their face encodings
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            roll_number TEXT UNIQUE NOT NULL,
            face_encoding BLOB NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Attendance table - stores attendance records
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            roll_number TEXT NOT NULL,
            type TEXT NOT NULL,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            date TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    conn.commit()
    conn.close()

# Initialize database on startup
init_db()

def encode_face(image_data):
    """
    Convert base64 image to face encoding
    Returns face encoding array or None if no face detected
    """
    try:
        # Remove data URL prefix if present
        if ',' in image_data:
            image_data = image_data.split(',')[1]
        
        # Decode base64 image
        image_bytes = base64.b64decode(image_data)
        image = Image.open(io.BytesIO(image_bytes))
        
        # Convert to RGB if needed
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Convert to numpy array
        image_array = np.array(image)
        
        # Get face encodings
        face_encodings = face_recognition.face_encodings(image_array)
        
        if len(face_encodings) > 0:
            return face_encodings[0]
        else:
            return None
    except Exception as e:
        print(f"Error encoding face: {str(e)}")
        return None

def compare_faces(known_encoding, unknown_encoding, tolerance=0.6):
    """Compare two face encodings and return match status"""
    if known_encoding is None or unknown_encoding is None:
        return False
    
    # Convert blob to numpy array if needed
    if isinstance(known_encoding, bytes):
        known_encoding = np.frombuffer(known_encoding, dtype=np.float64)
    
    # Calculate face distance
    distance = face_recognition.face_distance([known_encoding], unknown_encoding)
    return distance[0] <= tolerance

@app.route('/')
def index():
    """Landing page"""
    return render_template('index.html')

@app.route('/register')
def register():
    """User registration page"""
    return render_template('register.html')

@app.route('/api/register', methods=['POST'])
def api_register():
    """API endpoint to register a new user"""
    try:
        data = request.json
        name = data.get('name', '').strip()
        email = data.get('email', '').strip()
        roll_number = data.get('roll_number', '').strip()
        image_data = data.get('image', '')
        
        # Validation
        if not all([name, email, roll_number, image_data]):
            return jsonify({'success': False, 'message': 'All fields are required'}), 400
        
        # Encode face
        face_encoding = encode_face(image_data)
        
        if face_encoding is None:
            return jsonify({'success': False, 'message': 'No face detected in the image. Please try again.'}), 400
        
        # Check for duplicates
        conn = sqlite3.connect('instance/attendance.db')
        cursor = conn.cursor()
        
        # Check email
        cursor.execute('SELECT id FROM users WHERE email = ?', (email,))
        if cursor.fetchone():
            conn.close()
            return jsonify({'success': False, 'message': 'Email already registered'}), 400
        
        # Check roll number
        cursor.execute('SELECT id FROM users WHERE roll_number = ?', (roll_number,))
        if cursor.fetchone():
            conn.close()
            return jsonify({'success': False, 'message': 'Employee ID already registered'}), 400
        
        # Check for duplicate face
        cursor.execute('SELECT id, face_encoding FROM users')
        users = cursor.fetchall()
        
        for user_id, existing_encoding in users:
            if compare_faces(existing_encoding, face_encoding):
                conn.close()
                return jsonify({'success': False, 'message': 'Face already registered'}), 400
        
        # Insert new user
        encoding_blob = face_encoding.tobytes()
        cursor.execute('''
            INSERT INTO users (name, email, roll_number, face_encoding)
            VALUES (?, ?, ?, ?)
        ''', (name, email, roll_number, encoding_blob))
        
        conn.commit()
        conn.close()
        
        return jsonify({
            'success': True,
            'message': f'Welcome {name}! Your registration is complete.'
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'Error: {str(e)}'}), 500

@app.route('/attendance')
def attendance():
    """Attendance marking page"""
    return render_template('attendance.html')

@app.route('/api/mark-attendance', methods=['POST'])
def api_mark_attendance():
    """API endpoint to mark attendance"""
    try:
        data = request.json
        image_data = data.get('image', '')
        attendance_type = data.get('type', 'entry')
        
        if not image_data:
            return jsonify({'success': False, 'message': 'Image data is required'}), 400
        
        # Encode face from uploaded image
        face_encoding = encode_face(image_data)
        
        if face_encoding is None:
            return jsonify({'success': False, 'message': 'No face detected. Please try again.'}), 400
        
        # Find matching user
        conn = sqlite3.connect('instance/attendance.db')
        cursor = conn.cursor()
        
        cursor.execute('SELECT id, name, roll_number, face_encoding FROM users')
        users = cursor.fetchall()
        
        matched_user = None
        for user_id, name, roll_number, stored_encoding in users:
            if compare_faces(stored_encoding, face_encoding):
                matched_user = (user_id, name, roll_number)
                break
        
        if matched_user is None:
            conn.close()
            return jsonify({'success': False, 'message': 'Face not recognized. Please register first.'}), 404
        
        user_id, name, roll_number = matched_user
        
        # Get current date and time in the specified timezone
        now = datetime.now(TIMEZONE)
        today = now.strftime('%Y-%m-%d')
        current_timestamp = now.strftime('%Y-%m-%d %H:%M:%S')
        
        # Check for duplicate attendance
        cursor.execute('''
            SELECT id FROM attendance
            WHERE user_id = ? AND date = ? AND type = ?
        ''', (user_id, today, attendance_type))
        
        if cursor.fetchone():
            conn.close()
            return jsonify({
                'success': False,
                'message': f'{attendance_type.capitalize()} already marked for today!'
            }), 400
        
        # Mark attendance with current timestamp
        cursor.execute('''
            INSERT INTO attendance (user_id, name, roll_number, type, date, timestamp)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (user_id, name, roll_number, attendance_type, today, current_timestamp))
        
        conn.commit()
        conn.close()
        
        return jsonify({
            'success': True,
            'message': f'Attendance marked successfully!',
            'name': name,
            'roll_number': roll_number,
            'type': attendance_type
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'Error: {str(e)}'}), 500

@app.route('/admin')
def admin():
    """Admin dashboard page"""
    return render_template('admin.html')

@app.route('/api/attendance-records')
def api_attendance_records():
    """API endpoint to fetch attendance records"""
    try:
        search = request.args.get('search', '').lower()
        date_filter = request.args.get('date', '')
        
        conn = sqlite3.connect('instance/attendance.db')
        cursor = conn.cursor()
        
        query = 'SELECT id, name, roll_number, type, timestamp, date FROM attendance WHERE 1=1'
        params = []
        
        if search:
            query += ' AND (LOWER(name) LIKE ? OR LOWER(roll_number) LIKE ?)'
            params.extend([f'%{search}%', f'%{search}%'])
        
        if date_filter:
            query += ' AND date = ?'
            params.append(date_filter)
        
        query += ' ORDER BY timestamp DESC'
        
        cursor.execute(query, params)
        records = cursor.fetchall()
        
        conn.close()
        
        # Format records
        formatted_records = []
        for record in records:
            formatted_records.append({
                'id': record[0],
                'name': record[1],
                'roll_number': record[2],
                'type': record[3],
                'timestamp': record[4],
                'date': record[5]
            })
        
        return jsonify({'success': True, 'records': formatted_records})
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'Error: {str(e)}'}), 500

@app.route('/api/export-csv')
def api_export_csv():
    """Export attendance records to CSV"""
    try:
        conn = sqlite3.connect('instance/attendance.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT name, roll_number, type, date, timestamp
            FROM attendance
            ORDER BY timestamp DESC
        ''')
        records = cursor.fetchall()
        conn.close()
        
        # Create CSV in memory
        output = io.StringIO()
        writer = csv.writer(output)
        
        # Write header
        writer.writerow(['Name', 'Employee ID', 'Type', 'Date', 'Timestamp'])
        
        # Write data
        writer.writerows(records)
        
        # Create file-like object
        output.seek(0)
        return send_file(
            io.BytesIO(output.getvalue().encode('utf-8')),
            mimetype='text/csv',
            as_attachment=True,
            download_name=f'attendance_{datetime.now(TIMEZONE).strftime("%Y%m%d")}.csv'
        )
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'Error: {str(e)}'}), 500

@app.route('/api/stats')
def api_stats():
    """Get basic statistics"""
    try:
        conn = sqlite3.connect('instance/attendance.db')
        cursor = conn.cursor()
        
        # Total registered users
        cursor.execute('SELECT COUNT(*) FROM users')
        total_users = cursor.fetchone()[0]
        
        # Today's attendance
        today = datetime.now(TIMEZONE).strftime('%Y-%m-%d')
        cursor.execute('SELECT COUNT(*) FROM attendance WHERE date = ?', (today,))
        today_attendance = cursor.fetchone()[0]
        
        # Total records
        cursor.execute('SELECT COUNT(*) FROM attendance')
        total_records = cursor.fetchone()[0]
        
        conn.close()
        
        return jsonify({
            'success': True,
            'stats': {
                'total_users': total_users,
                'today_attendance': today_attendance,
                'total_records': total_records
            }
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'Error: {str(e)}'}), 500

if __name__ == '__main__':
    # Ensure instance directory exists
    os.makedirs('instance', exist_ok=True)
    app.run(debug=True, host='0.0.0.0', port=5000)