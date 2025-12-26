from flask import Flask, render_template, url_for, redirect, request 
import os
from dotenv import load_dotenv
import stripe

load_dotenv()
app = Flask(__name__)
stripe.api_key = os.getenv("STRIPE_SECRET_KEY")

@app.route('/', methods = ['GET', 'POST'])
def home():
    if request.method == "POST":
        price_id = os.getenv('PRODUCT_PRICE_ID')
        price_obj = stripe.Price.retrieve(price_id)
        checkout_session = stripe.checkout.Session.create(
            line_items = [
                {
                'price': price_id,
                'quantity': 1
            }
            ],
            mode = 'payment',
            success_url = url_for('success', _external=True) +"?session_id={CHECKOUT_SESSION_ID}",
            cancel_url = url_for('cancel', _external=True),
        )
        return redirect(checkout_session.url, code=303)
    return render_template('index.html')

@app.route('/success')
def success():
    session_id = request.args.get('session_id')
    session = stripe.checkout.Session.retrieve(session_id)

    if session.payment_status == "paid":
        return render_template("success.html")
    else:
        return redirect(url_for('cancel', _external=True))

@app.route('/cancel')
def cancel():
    return render_template("cancel.html")

if __name__ == "__main__":
    app.run(debug=True) 