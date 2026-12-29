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
  chartSetPrice: 700,   // one of each trading chart, the full set (0 = off)
  setPrices: { 3: 399, 5: 549 },  // split car sets: price of a set of 3 and a set of 5 (always free delivery)
  delivery: 40,         // delivery charge, anywhere in Tamil Nadu
  freeDeliveryQty: 3,   // free delivery when the order has this many posters or more

  // First 3 digits of the pincodes we deliver to, from-to (600-643 = Tamil Nadu).
  // Orders with other pincodes are blocked.
  pincodeRange: [600, 643],

  // Puducherry and Karaikal pincodes: blocked, because a sale outside Tamil Nadu can need GST registration.
  // The second and third rows are shared with nearby Tamil Nadu villages; those customers are asked to use WhatsApp.
  blockedPincodes: [
    605001, 605002, 605003, 605004, 605005, 605006, 605007, 605008, 605009, 605010, 605011, 605012, 605013, 605014,
    605101, 605102, 605104, 605105, 605106, 605107, 605110, 605111, 605501, 605502,
    607402, 607403,
    609601, 609602, 609603, 609604, 609605, 609606, 609607, 609609
  ]
};
