/* ============================================================
   ASCENDO — shop settings
   Change these values, save the file, and re-upload the site.
   ============================================================ */
window.ASCENDO_CONFIG = {
  // WhatsApp number that receives orders: country code + number, no "+" or spaces.
  // Example: "919876543210"
  whatsappNumber: "917010266975",

  // Your UPI ID that receives payments. Example: "ascendo@okhdfcbank"
  upiId: "kavinjesus72587-1@okaxis",

  // Name shown in the customer's UPI app when they pay.
  upiName: "ASCENDO",

  // Instagram handle without the @.
  instagram: "ascendoposters",

  // Prices in rupees.
  price: 149,           // one A4 poster
  bundleQty: 3,         // "any 3" offer (0 = off)
  bundlePrice: 399,     // price for any 3
  delivery: 40,         // delivery charge, anywhere in Tamil Nadu
  freeDeliveryQty: 3,   // free delivery when the order has this many posters or more

  // First 3 digits of the pincodes we deliver to, from-to (600-643 = Tamil Nadu).
  // Orders with other pincodes are blocked.
  pincodeRange: [600, 643]
};
