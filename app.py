from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Login Page
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':

        username = request.form.get('username')
        password = request.form.get('password')

        conn = sqlite3.connect('equipment.db')
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        )

        user = cursor.fetchone()

        if user:

            cursor.execute("SELECT COUNT(*) FROM equipment")
            total = cursor.fetchone()[0]

            cursor.execute("SELECT COUNT(*) FROM equipment WHERE status='Working'")
            working = cursor.fetchone()[0]

            cursor.execute("SELECT COUNT(*) FROM equipment WHERE status='Maintenance'")
            maintenance = cursor.fetchone()[0]

            cursor.execute("SELECT COUNT(*) FROM equipment WHERE status='Faulty'")
            faulty = cursor.fetchone()[0]

            conn.close()

            return render_template(
                'dashboard.html',
                total=total,
                working=working,
                maintenance=maintenance,
                faulty=faulty
            )

        conn.close()
        return "<h1>Invalid Username or Password</h1>"

    return render_template('login.html')


# Add Equipment
@app.route('/add_equipment', methods=['GET', 'POST'])
def add_equipment():
    if request.method == 'POST':

        equipment_name = request.form['equipment_name']
        equipment_id = request.form['equipment_id']
        department = request.form['department']
        status = request.form['status']

        conn = sqlite3.connect('equipment.db')
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO equipment (equipment_name, equipment_id, department, status) VALUES (?, ?, ?, ?)",
            (equipment_name, equipment_id, department, status)
        )

        conn.commit()
        conn.close()

        return "<h1>Equipment Saved Successfully</h1><a href='/view_equipment'>View Equipment</a>"

    return render_template('add_equipment.html')


# View Equipment
@app.route('/view_equipment')
def view_equipment():
    conn = sqlite3.connect('equipment.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM equipment")
    equipment = cursor.fetchall()

    conn.close()

    return render_template('view_equipment.html', equipment=equipment)


# Delete Equipment
@app.route('/delete_equipment/<int:id>')
def delete_equipment(id):
    conn = sqlite3.connect('equipment.db')
    cursor = conn.cursor()

    cursor.execute("DELETE FROM equipment WHERE id=?", (id,))

    conn.commit()
    conn.close()

    return """
    <h1>Equipment Deleted Successfully</h1>
    <a href='/view_equipment'>Back to Equipment List</a>
    """


# Edit Equipment
@app.route('/edit_equipment/<int:id>', methods=['GET', 'POST'])
def edit_equipment(id):
    conn = sqlite3.connect('equipment.db')
    cursor = conn.cursor()

    if request.method == 'POST':

        equipment_name = request.form['equipment_name']
        equipment_id = request.form['equipment_id']
        department = request.form['department']
        status = request.form['status']

        cursor.execute("""
            UPDATE equipment
            SET equipment_name=?,
                equipment_id=?,
                department=?,
                status=?
            WHERE id=?
        """, (equipment_name, equipment_id, department, status, id))

        conn.commit()
        conn.close()

        return "<h1>Equipment Updated Successfully</h1><a href='/view_equipment'>Back</a>"

    cursor.execute("SELECT * FROM equipment WHERE id=?", (id,))
    equipment = cursor.fetchone()

    conn.close()

    return render_template('edit_equipment.html', equipment=equipment)


# Search Equipment
@app.route('/search_equipment', methods=['GET', 'POST'])
def search_equipment():
    equipment = None

    if request.method == 'POST':

        equipment_id = request.form['equipment_id']

        conn = sqlite3.connect('equipment.db')
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM equipment WHERE equipment_id=?", (equipment_id,))
        equipment = cursor.fetchone()

        conn.close()

    return render_template('search_equipment.html', equipment=equipment)


# Maintenance Module
@app.route('/maintenance', methods=['GET', 'POST'])
def maintenance():
    if request.method == 'POST':

        equipment_id = request.form['equipment_id']
        maintenance_date = request.form['maintenance_date']
        technician = request.form['technician']
        remarks = request.form['remarks']

        conn = sqlite3.connect('equipment.db')
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO maintenance
            (equipment_id, maintenance_date, technician, remarks)
            VALUES (?, ?, ?, ?)
        """, (equipment_id, maintenance_date, technician, remarks))

        conn.commit()
        conn.close()

        return "<h1>Maintenance Record Saved</h1><a href='/maintenance'>Add Another</a>"

    return render_template('maintenance.html')


# View Maintenance Records
@app.route('/view_maintenance')
def view_maintenance():
    conn = sqlite3.connect('equipment.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM maintenance")
    records = cursor.fetchall()

    conn.close()

    return render_template('view_maintenance.html', records=records)


# MAIN FIX
if __name__ == '__main__':
    app.run(debug=True)