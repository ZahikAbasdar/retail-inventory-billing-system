from flask import Flask, render_template, request, redirect, url_for, session, flash
from models import db, User, Product, BillItem, Invoice
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'supersecretkey'

db.init_app(app)

with app.app_context():
    db.create_all()

# -------------------- AUTH ROUTES --------------------
@app.route('/', methods=['GET', 'POST'])
@app.route('/login', methods=['GET','POST'])
def login():
    if request.method=='POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            session['user_id'] = user.id
            flash("Login successful! 🎉", "success")
            return redirect(url_for('dashboard'))
        return render_template('login.html', error="Invalid credentials!")
    return render_template('login.html')

@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password_raw = request.form['password']
        confirm_password = request.form['confirm_password']

        if password_raw != confirm_password:
            return render_template('register.html', error="Passwords do not match!")

        if User.query.filter_by(username=username).first():
            return render_template('register.html', error="Username already exists!")

        if User.query.filter_by(email=email).first():
            return render_template('register.html', error="Email already exists!")

        password_hashed = generate_password_hash(password_raw)
        new_user = User(username=username,email=email,password=password_hashed)
        db.session.add(new_user)
        db.session.commit()
        flash("Registration successful! 🎉 You can login now.", "success")
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.pop('user_id', None)
    return redirect(url_for('login'))

# -------------------- DASHBOARD --------------------
@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    total_products = Product.query.count()
    total_orders = Invoice.query.count()
    total_sales = sum(invoice.total for invoice in Invoice.query.all())
    return render_template('dashboard.html', total_products=total_products,
                           total_orders=total_orders,total_sales=total_sales)

# -------------------- PRODUCTS --------------------
@app.route('/products', methods=['GET','POST'])
def products():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    if request.method=='POST':
        name = request.form['name']
        price = float(request.form['price'])
        quantity = int(request.form['quantity'])
        new_product = Product(name=name,price=price,quantity=quantity)
        db.session.add(new_product)
        db.session.commit()
        flash(f"Product '{name}' added successfully!", "success")
        return redirect(url_for('products'))
    products = Product.query.all()
    return render_template('products.html', products=products)

@app.route('/products/edit/<int:id>', methods=['GET','POST'])
def edit_product(id):
    product = Product.query.get_or_404(id)
    if request.method=='POST':
        product.name = request.form['name']
        product.price = float(request.form['price'])
        product.quantity = int(request.form['quantity'])
        db.session.commit()
        flash(f"Product '{product.name}' updated successfully!", "success")
        return redirect(url_for('products'))
    return render_template('products.html', products=[product])

@app.route('/products/delete/<int:id>')
def delete_product(id):
    product = Product.query.get_or_404(id)
    db.session.delete(product)
    db.session.commit()
    flash(f"Product '{product.name}' deleted successfully!", "success")
    return redirect(url_for('products'))

# -------------------- BILLING --------------------
@app.route('/billing', methods=['GET','POST'])
def billing():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    bill_items = BillItem.query.all()
    total_amount = sum(item.total for item in bill_items)
    if request.method=='POST':
        if total_amount > 0:
            new_invoice = Invoice(total=total_amount)
            db.session.add(new_invoice)
            db.session.commit()
            for item in bill_items:
                db.session.delete(item)
            db.session.commit()
            flash("Bill finalized! 🎉", "success")
        else:
            flash("No items in the bill to finalize!", "error")
        return redirect(url_for('billing'))
    return render_template('billing.html', bill_items=bill_items, total_amount=total_amount)

# -------------------- INVOICES --------------------
@app.route('/invoices')
def invoices():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    invoices = Invoice.query.order_by(Invoice.date.desc()).all()
    return render_template('invoices.html', invoices=invoices)

@app.route('/invoices/view/<int:id>')
def view_invoice(id):
    invoice = Invoice.query.get_or_404(id)
    return f"Invoice #{invoice.id} - Total: {invoice.total}"

# -------------------- SAMPLE DATA HELPER --------------------
@app.route('/populate-sample')
def populate_sample():
    if Product.query.count() == 0:
        sample_products = [
            Product(name='Laptop', price=1200.0, quantity=10),
            Product(name='Mouse', price=25.0, quantity=50),
            Product(name='Keyboard', price=45.0, quantity=30),
            Product(name='Monitor', price=250.0, quantity=20)
        ]
        db.session.bulk_save_objects(sample_products)
        db.session.commit()
    if Invoice.query.count() == 0:
        sample_invoice = Invoice(total=1200+25*2+45)
        db.session.add(sample_invoice)
        db.session.commit()
    return "Sample data added ✅"

# -------------------- RUN APP --------------------
if __name__ == '__main__':
    app.run(debug=True)
