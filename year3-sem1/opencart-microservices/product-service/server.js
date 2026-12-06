require('dotenv').config();
const express = require('express');
const mongoose = require('mongoose');
const Product = require('./models/product');
require('./models/category'); // ✅ Ensure Mongoose knows about Category

const app = express();
app.use(express.json());

// Connect to MongoDB
mongoose.connect(process.env.MONGODB_URI, {
  useNewUrlParser: true,
  useUnifiedTopology: true
})
.then(() => console.log("✅ Successfully connected to MongoDB (local)"))
.catch((err) => console.error("❌ MongoDB connection error:", err));

// GET all products (with optional category data)
app.get('/products', async (req, res) => {
  try {
    const products = await Product.find().populate('categories'); // ✅ populate categories
    res.json(products);
  } catch (error) {
    res.status(500).json({ message: 'Error fetching products', error });
  }
});

// POST new product
app.post('/products', async (req, res) => {
  try {
    const product = new Product(req.body);
    await product.save();
    res.status(201).json(product);
  } catch (error) {
    res.status(400).json({ message: 'Error creating product', error });
  }
});

// Health check
app.get('/', (req, res) => {
  res.send('✅ Product Service is alive (MongoDB connected)');
});

// Start server
const PORT = 3000;
app.listen(PORT, () => {
  console.log(`✅ Product Service running at http://localhost:${PORT}`);
});
