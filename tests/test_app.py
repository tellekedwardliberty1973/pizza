import unittest
import json
from app.app import app, orders

class PizzaOrderTestCase(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()
        orders.clear()
        app.config['TESTING'] = True

    def test_create_order_success(self):
        response = self.client.post('/order', json={
            'pizza_type': 'Margherita',
            'toppings': ['cheese', 'tomato']
        })
        self.assertEqual(response.status_code, 201)
        data = response.get_json()
        self.assertEqual(data['pizza_type'], 'Margherita')
        self.assertEqual(len(data['toppings']), 2)

    def test_create_order_fail_too_few_toppings(self):
        response = self.client.post('/order', json={
            'pizza_type': 'Pepperoni',
            'toppings': ['pepperoni']
        })
        self.assertEqual(response.status_code, 400)

    def test_delete_order(self):
        # Create order first
        response = self.client.post('/order', json={
            'pizza_type': 'Veggie',
            'toppings': ['onion', 'pepper']
        })
        order_id = response.get_json()['id']
        # Delete order
        del_response = self.client.delete(f'/order/{order_id}')
        self.assertEqual(del_response.status_code, 200)

    def test_checkout_order(self):
        # Create order first
        response = self.client.post('/order', json={
            'pizza_type': 'BBQ',
            'toppings': ['bbq sauce', 'chicken']
        })
        order_id = response.get_json()['id']
        # Checkout order
        checkout_response = self.client.post(f'/checkout/{order_id}')
        self.assertEqual(checkout_response.status_code, 302)  # Redirect to success

    def test_success_page(self):
        response = self.client.get('/success')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Order Successful', response.data)

if __name__ == '__main__':
    unittest.main()
