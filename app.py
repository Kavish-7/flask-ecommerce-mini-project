from flask import Flask, render_template, request
from config import cursor, db

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        fullname = request.form["fullname"]
        email = request.form["email"]
        password = request.form["password"]

        sql = """
        INSERT INTO users(fullname, email, password)
        VALUES (%s, %s, %s)
        """

        values = (fullname, email, password)

        cursor.execute(sql, values)
        db.commit()

        return "<h2>Registration Successful!</h2>"

    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        sql = """
        SELECT * FROM users
        WHERE email=%s AND password=%s
        """

        values = (email, password)

        cursor.execute(sql, values)

        user = cursor.fetchone()

        if user:
            return render_template("dashboard.html")
        else:
            return "<h2>Invalid Email or Password</h2>"

    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/catalogue")
def catalogue():

    sql = "SELECT * FROM products"

    cursor.execute(sql)

    products = cursor.fetchall()

    return render_template("catalogue.html", products=products)

@app.route("/add_to_cart/<int:id>")
def add_to_cart(id):

    sql = """
    INSERT INTO cart(product_id)
    VALUES (%s)
    """

    cursor.execute(sql, (id,))
    db.commit()

    return "Product Added Successfully!"

@app.route("/cart")
def cart():

    sql = """
    SELECT
        cart.id,
        products.name,
        products.price,
        products.image,
        cart.quantity
    FROM cart
    INNER JOIN products
    ON cart.product_id = products.id
    """

    cursor.execute(sql)

    cart_items = cursor.fetchall()

    return render_template("cart.html", cart_items=cart_items)


@app.route("/checkout")
def checkout():

    sql = """
    SELECT
        products.name,
        products.price,
        cart.quantity
    FROM cart
    INNER JOIN products
    ON cart.product_id = products.id
    """

    cursor.execute(sql)

    items = cursor.fetchall()

    total = 0

    for item in items:

        total += item[1] * item[2]

    return render_template(
        "checkout.html",
        items=items,
        total=total
    )

@app.route("/place_order")
def place_order():

    cursor.execute("DELETE FROM cart")

    db.commit()

    return """
    <h1>
    🎉 Order Placed Successfully!
    </h1>
    """
if __name__ == "__main__":
    app.run(debug=True)

