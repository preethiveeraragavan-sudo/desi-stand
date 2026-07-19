from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="desi_stand"
)

cursor = db.cursor(dictionary=True)

print("Database Connected Successfully!")

@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email_mobile = request.form["email_mobile"]
        password = request.form["password"]

        sql = """
        SELECT * FROM desi_user
        WHERE (email=%s OR mobile=%s) AND password=%s
        """

        values = (email_mobile, email_mobile, password)

        cursor.execute(sql, values)

        user = cursor.fetchone()

        if user:
            return redirect("/home")
        else:
            return "Invalid Email/Mobile or Password"

    return render_template("login.html")



@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        fullname = request.form["fullname"]
        mobile = request.form["mobile"]
        email = request.form["email"]
        password = request.form["password"]
        confirm = request.form["confirm"]

        if password != confirm:
            return "Passwords do not match!"

        sql = """
INSERT INTO desi_user (fullname, mobile, email, password)
VALUES (%s, %s, %s, %s)
"""

        values = (fullname, mobile, email, password)

        cursor.execute(sql, values)
        db.commit()

        return redirect("/")

    return render_template("register.html")

@app.route('/home')
def home():
    cursor.execute("SELECT * FROM products_desi")
    products = cursor.fetchall()
    return render_template("index.html", products=products)


@app.route("/add_to_cart/<int:id>")
def add_to_cart(id):

    sql = "INSERT INTO cart(product_id) VALUES(%s)"
    cursor.execute(sql, (id,))
    db.commit()

    return redirect("/cart")

@app.route("/remove_from_cart/<int:cart_id>")
def remove_from_cart(cart_id):

    sql = "DELETE FROM cart WHERE id=%s"
    values = (cart_id,)

    cursor.execute(sql, values)
    db.commit()

    return redirect("/cart")

@app.route("/cart")
def cart():

    sql = """
    SELECT cart.id,
           products_desi.product_name,
           products_desi.price,
           products_desi.image,
           cart.quantity
    FROM cart
    JOIN products_desi
    ON cart.product_id = products_desi.id
    """

    cursor.execute(sql)
    cart_items = cursor.fetchall()

    return render_template("cart.html", cart_items=cart_items)

@app.route("/logout")
def logout():
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True) 