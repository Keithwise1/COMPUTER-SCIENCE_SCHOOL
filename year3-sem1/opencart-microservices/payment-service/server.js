require('dotenv').config();
const express = require('express');
const mongoose = require('mongoose');
const Payment = require('./models/payment');
const User = require('./models/user');     // equired for population
const Order = require('./models/order');   // ✅ 

const app = express();
app.use(express.json());

// Connect to MongoDB
mongoose.connect(process.env.MONGODB_URI)
  .then(() => console.log("✅ Connected to MongoDB (local)"))
  .catch((err) => console.error("❌ MongoDB connection error:", err));

// GET all payments
app.get('/payments', async (req, res) => {
  try {
    const payments = await Payment.find()
      .populate('userId')   // ✅ Populate user details
      .populate('orderId'); // ✅ Populate order details
    res.json(payments);
  } catch (err) {
    res.status(500).json({ error: err.message });
  }
});

// POST new payment
app.post('/payments', async (req, res) => {
  try {
    const payment = new Payment(req.body);
    payment.status = 'completed';
    payment.paidAt = new Date();
    await payment.save();
    res.status(201).json(payment);
  } catch (err) {
    res.status(400).json({ error: err.message });
  }
});

// Health check
app.get('/', (req, res) => {
  res.send('✅ Payment Service is alive (with DB)');
});

app.listen(3002, () => {
  console.log('✅ Payment Service running at http://localhost:3002');
});
