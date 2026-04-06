from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/shop")
def shop():
    return render_template("shop.html")

@app.route("/shop-right-sidebar")
def shop_right_sidebar():
    return render_template("shop-right-sidebar.html")

@app.route("/shop-left-full-wide")
def shop_left_full_wide():
    return render_template("shop-left-full-wide.html")

@app.route("/shop-full-wide")
def shop_full_wide():
    return render_template("shop-full-wide.html")

@app.route("/single-product")
def single_product():
    return render_template("single-product.html")

@app.route("/single-product-normal")
def single_product_normal():
    return render_template("single-product-normal.html")

@app.route("/single-product-external")
def single_product_external():
    return render_template("single-product-external.html")

@app.route("/single-product-group")
def single_product_group():
    return render_template("single-product-group.html")

@app.route("/cart")
def cart():
    return render_template("cart.html")

@app.route("/checkout")
def checkout():
    return render_template("checkout.html")

@app.route("/compare")
def compare():
    return render_template("compare.html")

@app.route("/wishlist")
def wishlist():
    return render_template("wishlist.html")

@app.route("/login-register")
def login_register():
    return render_template("login-register.html")

@app.route("/my-account")
def my_account():
    return render_template("my-account.html")

@app.route("/blog")
def blog():
    return render_template("blog.html")

@app.route("/blog-left-sidebar")
def blog_left_sidebar():
    return render_template("blog-left-sidebar.html")

@app.route("/blog-grid")
def blog_grid():
    return render_template("blog-grid.html")

@app.route("/single-blog")
def single_blog():
    return render_template("single-blog.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/404")
def error_404():
    return render_template("404.html")

@app.route("/index2")
def index2():
    return render_template("index2.html")

@app.route("/index3")
def index3():
    return render_template("index3.html")

@app.route("/index4")
def index4():
    return render_template("index4.html")

@app.route("/index5")
def index5():
    return render_template("index5.html")

@app.route("/index6")
def index6():
    return render_template("index6.html")

@app.route("/shop-right-full-wide")
def shop_right_full_wide():
    return render_template("shop-right-full-wide.html")

if __name__ == '__main__':
    app.run(debug=True)