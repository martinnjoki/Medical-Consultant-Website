from flask import Flask, render_template
from psycopg2.extras import RealDictCursor
import psycopg2

app = Flask(__name__)

# Secret Key
app.secret_key = "medical_consultant_portfolio"

# PostgreSQL Connection
def get_db_connection():
    conn = psycopg2.connect(
        host="localhost",
        database="medical_consultant_portfolio",
        user="postgres",
        password="1234",
        cursor_factory=RealDictCursor
    )
    return conn



# HOME PAGE

@app.route("/")
def index():

    conn = get_db_connection()
    cur = conn.cursor()

    # Doctor Profile
    cur.execute("""
        SELECT *
        FROM doctor_profile
        LIMIT 1
    """)
    doctor = cur.fetchone()

    # Services
    cur.execute("""
        SELECT *
        FROM services
        ORDER BY service_name
    """)
    services = cur.fetchall()

    cur.close()
    conn.close()

    return render_template(
        "index.html",
        doctor=doctor,
        services=services
    )

# ABOUT PAGE

@app.route('/about')
def about():
    return render_template('about.html')



# SERVICES PAGE

@app.route('/services')
def services():
    return render_template('services.html')



# CONDITIONS PAGE

@app.route('/conditions')
def conditions():
    return render_template('conditions.html')



# GALLERY PAGE

@app.route('/gallery')
def gallery():
    return render_template('gallery.html')



# BLOG PAGE

@app.route('/blog')
def blog():
    return render_template('blog.html')



# TESTIMONIALS PAGE

@app.route('/testimonials')
def testimonials():
    return render_template('testimonials.html')



# APPOINTMENT PAGE

@app.route('/appointment')
def appointment():
    return render_template('appointment.html')



# CONTACT PAGE

@app.route('/contact')
def contact():
    return render_template('contact.html')


# ADMIN LOGIN

@app.route('/login')
def login():
    return render_template('login.html')



# ADMIN DASHBOARD

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')


if __name__ == "__main__":
    app.run(debug=True)