
import os
import sqlite3

from flask import (
    Flask,
    render_template,
    request,
    jsonify,
    session,
    redirect,
    url_for
)

# ==========================================
# FLASK CONFIGURATION
# ==========================================

app = Flask(__name__)

app.secret_key = os.environ.get("FLASK_SECRET_KEY")

DATABASE = "enquiries.db"


# ==========================================
# DATABASE CONNECTION
# ==========================================

def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


# ==========================================
# CREATE DATABASE TABLES
# ==========================================

def init_db():

    connection = get_db_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS enquiries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            message TEXT NOT NULL
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS properties (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            location TEXT NOT NULL,
            property_type TEXT NOT NULL,
            price INTEGER NOT NULL,
            bedrooms INTEGER NOT NULL,
            bathrooms INTEGER NOT NULL,
            description TEXT NOT NULL,
            image_url TEXT
        )
    """)

    connection.commit()
    connection.close()


# ==========================================
# HOMEPAGE
# ==========================================

@app.route("/")
def home():

    connection = get_db_connection()

    properties = connection.execute("""
        SELECT * FROM properties
        ORDER BY id DESC
    """).fetchall()

    connection.close()

    return render_template(
        "index.html",
        properties=properties
    )


# ==========================================
# PROPERTY DETAILS
# ==========================================

@app.route("/property/<int:property_id>")
def property_details(property_id):

    connection = get_db_connection()

    property_data = connection.execute("""
        SELECT * FROM properties
        WHERE id = ?
    """, (property_id,)).fetchone()

    connection.close()

    if property_data is None:
        return "Property not found", 404

    return render_template(
        "property_details.html",
        property=property_data
    )


# ==========================================
# CUSTOMER ENQUIRY SUBMISSION
# ==========================================

@app.route("/submit-enquiry", methods=["POST"])
def submit_enquiry():

    data = request.get_json(silent=True)

    if not data:
        return jsonify({
            "success": False,
            "message": "Invalid request."
        }), 400

    name = data.get("name", "").strip()
    email = data.get("email", "").strip()
    phone = data.get("phone", "").strip()
    message = data.get("message", "").strip()

    if not all([name, email, phone, message]):
        return jsonify({
            "success": False,
            "message": "Please fill in all fields."
        }), 400

    connection = get_db_connection()

    connection.execute("""
        INSERT INTO enquiries
        (customer_name, email, phone, message)
        VALUES (?, ?, ?, ?)
    """, (name, email, phone, message))

    connection.commit()
    connection.close()

    return jsonify({
        "success": True,
        "message": "Your enquiry has been submitted successfully!"
    })


# ==========================================
# ADMIN DASHBOARD
# ==========================================

@app.route("/admin")
def admin_dashboard():

    if not session.get("admin_logged_in"):
        return redirect(url_for("admin_login"))

    connection = get_db_connection()

    total_properties = connection.execute("""
        SELECT COUNT(*) FROM properties
    """).fetchone()[0]

    total_enquiries = connection.execute("""
        SELECT COUNT(*) FROM enquiries
    """).fetchone()[0]

    total_apartments = connection.execute("""
        SELECT COUNT(*) FROM properties
        WHERE LOWER(property_type) = 'apartment'
    """).fetchone()[0]

    total_villas = connection.execute("""
        SELECT COUNT(*) FROM properties
        WHERE LOWER(property_type) = 'villa'
    """).fetchone()[0]

    total_penthouses = connection.execute("""
        SELECT COUNT(*) FROM properties
        WHERE LOWER(property_type) = 'penthouse'
    """).fetchone()[0]

    enquiries = connection.execute("""
        SELECT * FROM enquiries
        ORDER BY id DESC
    """).fetchall()

    connection.close()

    return render_template(
        "admin.html",
        enquiries=enquiries,
        total_properties=total_properties,
        total_enquiries=total_enquiries,
        total_apartments=total_apartments,
        total_villas=total_villas,
        total_penthouses=total_penthouses
    )


# ==========================================
# DELETE CUSTOMER ENQUIRY
# ==========================================

@app.route(
    "/admin/enquiries/delete/<int:enquiry_id>",
    methods=["POST"]
)
def delete_enquiry(enquiry_id):

    if not session.get("admin_logged_in"):
        return redirect(url_for("admin_login"))

    connection = get_db_connection()

    connection.execute("""
        DELETE FROM enquiries
        WHERE id = ?
    """, (enquiry_id,))

    connection.commit()
    connection.close()

    return redirect(url_for("admin_dashboard"))


# ==========================================
# ADMIN LOGIN
# ==========================================

@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        # Read credentials when login is attempted
        admin_username = os.environ.get("ADMIN_USERNAME")
        admin_password = os.environ.get("ADMIN_PASSWORD")

        if not admin_username or not admin_password:
            return render_template(
                "login.html",
                error="Admin login configuration is missing."
            )

        if username == admin_username and password == admin_password:

            session.clear()
            session["admin_logged_in"] = True

            return redirect(url_for("admin_dashboard"))

        return render_template(
            "login.html",
            error="Invalid username or password"
        )

    return render_template("login.html")


# ==========================================
# ADMIN LOGOUT
# ==========================================

@app.route("/admin/logout")
def admin_logout():

    session.clear()

    return redirect(url_for("admin_login"))


# ==========================================
# MANAGE ALL PROPERTIES
# ==========================================

@app.route("/admin/properties")
def manage_properties():

    if not session.get("admin_logged_in"):
        return redirect(url_for("admin_login"))

    connection = get_db_connection()

    properties = connection.execute("""
        SELECT * FROM properties
        ORDER BY id DESC
    """).fetchall()

    connection.close()

    return render_template(
        "properties.html",
        properties=properties
    )


# ==========================================
# ADD PROPERTY
# ==========================================

@app.route("/admin/properties/add", methods=["GET", "POST"])
def add_property():

    if not session.get("admin_logged_in"):
        return redirect(url_for("admin_login"))

    if request.method == "POST":

        title = request.form.get("title", "").strip()
        location = request.form.get("location", "").strip()
        property_type = request.form.get("property_type", "").strip()
        price = request.form.get("price", "").strip()
        bedrooms = request.form.get("bedrooms", "").strip()
        bathrooms = request.form.get("bathrooms", "").strip()
        description = request.form.get("description", "").strip()
        image_url = request.form.get("image_url", "").strip()

        if not all([
            title,
            location,
            property_type,
            price,
            bedrooms,
            bathrooms,
            description
        ]):

            return render_template(
                "property_form.html",
                error="Please fill in all required fields."
            )

        try:

            price = int(price)
            bedrooms = int(bedrooms)
            bathrooms = int(bathrooms)

            if price <= 0 or bedrooms < 0 or bathrooms < 0:
                raise ValueError

        except ValueError:

            return render_template(
                "property_form.html",
                error="Please enter valid numeric values."
            )

        connection = get_db_connection()

        connection.execute("""
            INSERT INTO properties
            (
                title,
                location,
                property_type,
                price,
                bedrooms,
                bathrooms,
                description,
                image_url
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            title,
            location,
            property_type,
            price,
            bedrooms,
            bathrooms,
            description,
            image_url
        ))

        connection.commit()
        connection.close()

        return redirect(url_for("manage_properties"))

    return render_template("property_form.html")


# ==========================================
# EDIT PROPERTY
# ==========================================

@app.route(
    "/admin/properties/edit/<int:property_id>",
    methods=["GET", "POST"]
)
def edit_property(property_id):

    if not session.get("admin_logged_in"):
        return redirect(url_for("admin_login"))

    connection = get_db_connection()

    property_data = connection.execute("""
        SELECT * FROM properties
        WHERE id = ?
    """, (property_id,)).fetchone()

    if property_data is None:

        connection.close()

        return "Property not found", 404

    if request.method == "POST":

        title = request.form.get("title", "").strip()
        location = request.form.get("location", "").strip()
        property_type = request.form.get("property_type", "").strip()
        price = request.form.get("price", "").strip()
        bedrooms = request.form.get("bedrooms", "").strip()
        bathrooms = request.form.get("bathrooms", "").strip()
        description = request.form.get("description", "").strip()
        image_url = request.form.get("image_url", "").strip()

        if not all([
            title,
            location,
            property_type,
            price,
            bedrooms,
            bathrooms,
            description
        ]):

            connection.close()

            return render_template(
                "property_form.html",
                property=property_data,
                error="Please fill in all required fields."
            )

        try:

            price = int(price)
            bedrooms = int(bedrooms)
            bathrooms = int(bathrooms)

            if price <= 0 or bedrooms < 0 or bathrooms < 0:
                raise ValueError

        except ValueError:

            connection.close()

            return render_template(
                "property_form.html",
                property=property_data,
                error="Please enter valid numeric values."
            )

        connection.execute("""
            UPDATE properties
            SET
                title = ?,
                location = ?,
                property_type = ?,
                price = ?,
                bedrooms = ?,
                bathrooms = ?,
                description = ?,
                image_url = ?
            WHERE id = ?
        """, (
            title,
            location,
            property_type,
            price,
            bedrooms,
            bathrooms,
            description,
            image_url,
            property_id
        ))

        connection.commit()
        connection.close()

        return redirect(url_for("manage_properties"))

    connection.close()

    return render_template(
        "property_form.html",
        property=property_data
    )


# ==========================================
# DELETE PROPERTY
# ==========================================

@app.route(
    "/admin/properties/delete/<int:property_id>",
    methods=["POST"]
)
def delete_property(property_id):

    if not session.get("admin_logged_in"):
        return redirect(url_for("admin_login"))

    connection = get_db_connection()

    connection.execute("""
        DELETE FROM properties
        WHERE id = ?
    """, (property_id,))

    connection.commit()
    connection.close()

    return redirect(url_for("manage_properties"))


# ==========================================
# RUN APPLICATION
# ==========================================

if __name__ == "__main__":

    if not app.secret_key:
        raise RuntimeError(
            "FLASK_SECRET_KEY is missing. Set it before starting Flask."
        )

    if not os.environ.get("ADMIN_USERNAME"):
        raise RuntimeError(
            "ADMIN_USERNAME is missing. Set it before starting Flask."
        )

    if not os.environ.get("ADMIN_PASSWORD"):
        raise RuntimeError(
            "ADMIN_PASSWORD is missing. Set it before starting Flask."
        )

    init_db()

    app.run(debug=False)
