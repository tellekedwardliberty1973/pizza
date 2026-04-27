from flask import Flask, request, jsonify, render_template, redirect, url_for

app = Flask(__name__)

# In-memory order storage
orders = {}
order_id_counter = 1

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/order', methods=['POST'])
def create_order():
    global order_id_counter
    data = request.json
    pizza_type = data.get('pizza_type')
    toppings = data.get('toppings', [])
    if not pizza_type or len(toppings) < 2:
        return jsonify({'error': 'Pizza type and at least two toppings required.'}), 400
    order = {
        'id': order_id_counter,
        'pizza_type': pizza_type,
        'toppings': toppings,
        'status': 'pending'
    }
    orders[order_id_counter] = order
    order_id_counter += 1
    return jsonify(order), 201

@app.route('/order/<int:order_id>', methods=['DELETE'])
def delete_order(order_id):
    if order_id in orders:
        del orders[order_id]
        return jsonify({'message': 'Order deleted.'}), 200
    return jsonify({'error': 'Order not found.'}), 404

@app.route('/checkout/<int:order_id>', methods=['POST'])
def checkout_order(order_id):
    order = orders.get(order_id)
    if not order:
        return jsonify({'error': 'Order not found.'}), 404
    order['status'] = 'checked_out'
    return redirect(url_for('success'))

@app.route('/success')
def success():
    return render_template('success.html')

if __name__ == '__main__':
    app.run(debug=True)
