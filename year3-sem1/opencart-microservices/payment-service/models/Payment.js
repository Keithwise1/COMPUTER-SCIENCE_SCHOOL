const mongoose = require('mongoose');

const paymentSchema = new mongoose.Schema({
  userId:   { type: mongoose.Schema.Types.ObjectId, ref: 'User', required: true },
  orderId:  { type: mongoose.Schema.Types.ObjectId, ref: 'Order', required: true },
  amount:   { type: Number, required: true },
  method:   { type: String, enum: ['mpesa', 'card', 'paypal'], required: true },
  status:   { type: String, enum: ['pending', 'completed', 'failed'], default: 'pending' },
  paidAt:   { type: Date }
}, { timestamps: true });

module.exports = mongoose.model('Payment', paymentSchema);
