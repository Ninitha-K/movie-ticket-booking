from flask import Flask, render_template, request, redirect
from flask_mysqldb import MySQL

app = Flask(__name__)

# MySQL config
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'movie_booking'

mysql = MySQL(app)

# ---------------- HOME ----------------
@app.route("/")
def home():
    return render_template("index.html")


# ---------------- MOVIES ----------------
@app.route("/add", methods=["POST"])
def add_movie():
    name = request.form.get("movie")
    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO movies(name) VALUES(%s)", [name])
    mysql.connection.commit()
    cur.close()
    return redirect("/")


@app.route("/movies")
def view_movies():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM movies")
    data = cur.fetchall()
    cur.close()
    return render_template("movies.html", movies=data)


# ---------------- SHOWS ----------------
@app.route("/add_show", methods=["POST"])
def add_show():
    show = request.form.get("show")
    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO shows(show_info) VALUES(%s)", [show])
    mysql.connection.commit()
    cur.close()
    return redirect("/")


@app.route("/shows")
def view_shows():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM shows")
    data = cur.fetchall()
    cur.close()
    return render_template("shows.html", shows=data)


# ---------------- CUSTOMERS ----------------
@app.route("/add_customer", methods=["POST"])
def add_customer():
    name = request.form.get("name")
    phone = request.form.get("phone")
    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO customers(name, phone) VALUES(%s,%s)", [name, phone])
    mysql.connection.commit()
    cur.close()
    return redirect("/")


@app.route("/customers")
def view_customers():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM customers")
    data = cur.fetchall()
    cur.close()
    return render_template("customers.html", customers=data)


# ---------------- BOOKINGS ----------------
@app.route("/book", methods=["POST"])
def book():
    customer = request.form.get("customer")
    movie = request.form.get("movie")
    seat = request.form.get("seat")

    cur = mysql.connection.cursor()
    cur.execute(
        "INSERT INTO bookings(customer_name, movie_name, seat_no) VALUES(%s,%s,%s)",
        [customer, movie, seat]
    )
    mysql.connection.commit()
    cur.close()
    return redirect("/")


@app.route("/bookings")
def view_bookings():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM bookings")
    data = cur.fetchall()
    cur.close()
    return render_template("bookings.html", bookings=data)


if __name__ == "__main__":
    app.run(debug=True)