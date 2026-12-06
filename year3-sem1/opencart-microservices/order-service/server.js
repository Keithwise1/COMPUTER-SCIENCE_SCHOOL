require('dotenv').config();
const express = require('express');
const mongoose = require('mongoose');
const Order = require('./models/Order'); // Make sure the path is correct

const app = express();
app.use(express.json());

// Connect to MongoDB
mongoose.connect(process.env.MONGODB_URI)
  .then(() => console.log("✅ Connected to MongoDB"))
  .catch((err) => console.error("❌ MongoDB connection error:", err));

// Route to check if service is alive
app.get('/', (req, res) => {
  res.send('✅ Order Service is alive (with DB)');
});

// Get all orders
app.get('/orders', async (req, res) => {
  try {
    const orders = await Order.find()
      .populate('userId', 'firstName lastName email') // optional: limit fields
      .populate('items.productId', 'name price');
    res.json(orders);
  } catch (err) {
    res.status(500).json({ error: '❌ Failed to fetch orders' });
  }
});

// Create a new order
app.post('/orders', async (req, res) => {
  try {
    const order = new Order(req.body);
    await order.save();
    res.status(201).json(order);
  } catch (err) {
    res.status(400).json({
      error: '❌ Failed to create order',
      details: err.message
    });
  }
});

app.listen(3001, () => {
  console.log('✅ Order Service running at http://localhost:3001');
});
