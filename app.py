from flask import Flask, render_template, request, redirect
from database import get_connection

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/products")
def products():
    search = request.args.get("search", "")

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    if search:
        cursor.execute(
            """
            SELECT * FROM products
            WHERE name LIKE %s OR category LIKE %s OR status LIKE %s
            """,
            (f"%{search}%", f"%{search}%", f"%{search}%")
        )
    else:
        cursor.execute("SELECT * FROM products")

    products_data = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("products.html", products=products_data, search=search)


@app.route("/add-product", methods=["GET", "POST"])
def add_product():
    if request.method == "POST":
        name = request.form["name"]
        category = request.form["category"]
        price = request.form["price"]
        stock = request.form["stock"]

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "INSERT INTO products (name, category, price, stock) VALUES (%s, %s, %s, %s)",
            (name, category, price, stock)
        )

        connection.commit()
        cursor.close()
        connection.close()

        return redirect("/products")

    return render_template("add_product.html")

@app.route("/delete-product/<int:product_id>")
def delete_product(product_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM products WHERE product_id = %s",
        (product_id,)
    )

    connection.commit()
    cursor.close()
    connection.close()

    return redirect("/products")

@app.route("/edit-product/<int:product_id>", methods=["GET", "POST"])
def edit_product(product_id):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    if request.method == "POST":
        name = request.form["name"]
        category = request.form["category"]
        price = request.form["price"]
        stock = request.form["stock"]
        status = request.form["status"]

        cursor.execute(
            """
            UPDATE products
            SET name=%s, category=%s, price=%s, stock=%s, status=%s
            WHERE product_id=%s
            """,
            (name, category, price, stock, status, product_id)
        )

        connection.commit()
        cursor.close()
        connection.close()

        return redirect("/products")

    cursor.execute(
        "SELECT * FROM products WHERE product_id = %s",
        (product_id,)
    )

    product = cursor.fetchone()

    cursor.close()
    connection.close()

    return render_template("edit_product.html", product=product)


if __name__ == "__main__":
    app.run(debug=True)