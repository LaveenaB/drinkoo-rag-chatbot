-- =====================================================================
-- DRINKOO RAG Chatbot Platform - Seed Data
-- =====================================================================
-- Run this AFTER loading schema.sql
--   sqlite3 drinkoo.db < Database/seed_data.sql
-- =====================================================================

-- -------  users  -------
INSERT INTO users (username, email, password_hash, role) VALUES
  ('admin',   'admin@drinkoo.com',   'e7cf3ef4f17c3999a94f2c6f612e8a888e5b1026878e4e19398b23bd38ec221a', 'admin'),
  ('alice',   'alice@example.com',   'e7cf3ef4f17c3999a94f2c6f612e8a888e5b1026878e4e19398b23bd38ec221a', 'customer'),
  ('bob',     'bob@example.com',     'e7cf3ef4f17c3999a94f2c6f612e8a888e5b1026878e4e19398b23bd38ec221a', 'customer');

-- -------  products  -------
INSERT INTO products (product_code, product_name, category, flavor, size_ml, sugar_g_per_100ml, calories_per_100ml, price_inr, is_bulk_available, description) VALUES
  ('DRK-COL-250',  'DRINKOO Classic Cola',      'soda',      'cola',       250,  10.5, 42.0,  25.0, 1, 'Crisp classic cola with a smooth finish'),
  ('DRK-ORA-500',  'DRINKOO Orange Blast',      'juice',     'orange',     500,   8.0, 35.0,  40.0, 1, 'Fresh-squeezed orange taste, no preservatives'),
  ('DRK-LEM-330',  'DRINKOO Lemon Fizz',        'sparkling', 'lemon',      330,   5.0, 22.0,  30.0, 1, 'Light sparkling lemon with natural extracts'),
  ('DRK-MAN-500',  'DRINKOO Mango Magic',       'juice',     'mango',      500,  12.0, 55.0,  45.0, 1, 'Tropical mango with real fruit pulp'),
  ('DRK-GRA-250',  'DRINKOO Grape Rush',        'soda',      'grape',      250,   9.5, 40.0,  28.0, 0, 'Bold grape soda with natural colour'),
  ('DRK-SPK-500',  'DRINKOO Sparkling Water',   'sparkling', 'plain',      500,   0.0,  0.0,  20.0, 1, 'Pure sparkling mineral water, zero sugar'),
  ('DRK-LIM-330',  'DRINKOO Lime Zest',         'sparkling', 'lime',       330,   4.5, 18.0,  28.0, 1, 'Zingy lime sparkling drink, low sugar'),
  ('DRK-GIN-500',  'DRINKOO Ginger Brew',       'soda',      'ginger',     500,   7.0, 30.0,  38.0, 1, 'Fiery ginger brew, great for digestion'),
  ('DRK-COL-1L',   'DRINKOO Cola Family Pack',  'soda',      'cola',      1000,  10.5, 42.0,  80.0, 1, 'Family-size classic cola bottle'),
  ('DRK-MIX-330',  'DRINKOO Tropical Mix',      'juice',     'mixed',      330,  11.0, 48.0,  35.0, 0, 'Blend of mango, orange, and guava');

-- -------  ingredients  -------
INSERT INTO ingredients (ingredient_name, allergen_flag, is_natural, notes) VALUES
  ('Carbonated Water',     0, 1, 'Base for sparkling drinks'),
  ('Sugar',                0, 1, 'Cane sugar sweetener'),
  ('High Fructose Syrup',  0, 0, 'Artificial sweetener'),
  ('Natural Cola Flavour', 0, 1, 'Proprietary blend'),
  ('Citric Acid',          0, 1, 'Natural acidulant'),
  ('Orange Juice Concentrate', 0, 1, 'From fresh oranges'),
  ('Mango Pulp',           0, 1, 'Alphonso mango'),
  ('Grape Extract',        0, 1, 'Natural grape colour and flavour'),
  ('Ginger Extract',       0, 1, 'Organic ginger root'),
  ('Lime Juice Concentrate', 0, 1, 'Natural lime extract'),
  ('Potassium Sorbate',    0, 0, 'Preservative E202'),
  ('Carbon Dioxide',       0, 1, 'Carbonation gas'),
  ('Ascorbic Acid',        0, 0, 'Vitamin C / antioxidant'),
  ('Caramel Colour',       0, 0, 'E150d colouring agent'),
  ('Phosphoric Acid',      0, 0, 'Acidulant in cola drinks');

-- -------  product_ingredients  -------
-- Classic Cola
INSERT INTO product_ingredients (product_id, ingredient_id, quantity_notes) VALUES
  (1, 1, 'primary'), (1, 2, 'primary'), (1, 4, 'trace'), (1, 5, 'trace'),
  (1, 14, 'colouring'), (1, 15, 'acidulant'), (1, 12, 'carbonation');

-- Orange Blast
INSERT INTO product_ingredients (product_id, ingredient_id, quantity_notes) VALUES
  (2, 6, 'primary'), (2, 2, 'added'), (2, 13, 'antioxidant'), (2, 11, 'preservative');

-- Lemon Fizz
INSERT INTO product_ingredients (product_id, ingredient_id, quantity_notes) VALUES
  (3, 1, 'primary'), (3, 5, 'acidulant'), (3, 2, 'added'), (3, 12, 'carbonation');

-- Mango Magic
INSERT INTO product_ingredients (product_id, ingredient_id, quantity_notes) VALUES
  (4, 7, 'primary'), (4, 2, 'added'), (4, 13, 'antioxidant'), (4, 11, 'preservative');

-- Grape Rush
INSERT INTO product_ingredients (product_id, ingredient_id, quantity_notes) VALUES
  (5, 8, 'primary'), (5, 1, 'base'), (5, 2, 'added'), (5, 12, 'carbonation');

-- Sparkling Water
INSERT INTO product_ingredients (product_id, ingredient_id, quantity_notes) VALUES
  (6, 1, 'primary'), (6, 12, 'carbonation');

-- Lime Zest
INSERT INTO product_ingredients (product_id, ingredient_id, quantity_notes) VALUES
  (7, 10, 'primary'), (7, 1, 'base'), (7, 5, 'acidulant'), (7, 2, 'trace');

-- Ginger Brew
INSERT INTO product_ingredients (product_id, ingredient_id, quantity_notes) VALUES
  (8, 9, 'primary'), (8, 1, 'base'), (8, 2, 'added'), (8, 12, 'carbonation');

-- Cola Family Pack (same as Classic Cola)
INSERT INTO product_ingredients (product_id, ingredient_id, quantity_notes) VALUES
  (9, 1, 'primary'), (9, 2, 'primary'), (9, 4, 'trace'), (9, 14, 'colouring'),
  (9, 15, 'acidulant'), (9, 12, 'carbonation');

-- Tropical Mix
INSERT INTO product_ingredients (product_id, ingredient_id, quantity_notes) VALUES
  (10, 7, 'blend'), (10, 6, 'blend'), (10, 2, 'added'), (10, 13, 'antioxidant');

-- -------  orders  -------
INSERT INTO orders (user_id, product_id, quantity, unit_price_inr, status, shipping_address, tracking_code) VALUES
  (2, 1, 24,  25.0, 'delivered',  'Mumbai, MH',  'TRK-001'),
  (2, 3, 12,  30.0, 'shipped',    'Mumbai, MH',  'TRK-002'),
  (3, 4,  6,  45.0, 'pending',    'Delhi, DL',   NULL),
  (2, 6, 48,  20.0, 'delivered',  'Mumbai, MH',  'TRK-004'),
  (3, 2,  6,  40.0, 'damaged',    'Delhi, DL',   'TRK-005'),
  (2, 9, 10,  80.0, 'cancelled',  'Mumbai, MH',  NULL);

-- -------  support_articles  -------
INSERT INTO support_articles (title, category, content, keywords) VALUES
  ('How to place a bulk order', 'products', 'DRINKOO offers bulk ordering for products marked as bulk-available. To place a bulk order, log in to your account, select the product, choose a quantity of 12 or more, and proceed to checkout. Bulk orders receive a 10% discount automatically. Contact support@drinkoo.com for orders above 100 units.', 'bulk,order,quantity,discount'),
  ('What to do if your order arrives damaged', 'shipping', 'If your DRINKOO order arrives damaged, please follow these steps: 1. Take clear photographs of the damaged packaging and products. 2. Contact DRINKOO support at support@drinkoo.com within 48 hours of delivery. 3. Provide your order ID and tracking code. 4. DRINKOO will arrange a replacement or full refund within 5-7 business days. Do not discard the packaging until instructed by support.', 'damaged,returns,refund,replacement,shipping'),
  ('DRINKOO low-sugar products guide', 'products', 'DRINKOO offers several low-sugar options for health-conscious customers. Our top low-sugar products include: DRINKOO Sparkling Water (0g sugar per 100ml), DRINKOO Lime Zest (4.5g per 100ml), DRINKOO Lemon Fizz (5.0g per 100ml). All nutritional information is available on the product page. For diabetic-friendly options, consult your healthcare provider.', 'low sugar,diet,healthy,sparkling,lime,lemon'),
  ('DRINKOO sparkling beverages promotions', 'products', 'DRINKOO regularly runs promotions on sparkling beverages. Current promotions include: SPARK20 - 20% off all sparkling drinks when you buy 6 or more. NEWUSER10 - 10% off your first order across all categories. Check the promotions page or use the chatbot to ask about active deals. Promotions cannot be combined unless stated.', 'promotion,discount,sparkling,deal,offer'),
  ('Return and refund policy', 'returns', 'DRINKOO accepts returns within 7 days of delivery for unopened products. Damaged items can be returned within 48 hours. Refunds are processed within 5-7 business days to the original payment method. To initiate a return, contact support@drinkoo.com with your order ID.', 'return,refund,policy,cancel'),
  ('DRINKOO product ingredients and allergens', 'products', 'DRINKOO is committed to transparency. All products list their ingredients on the label. Products containing allergens are clearly marked. Our Ginger Brew contains ginger extract which may cause reactions in sensitive individuals. None of our products contain nuts, gluten, or dairy. For full allergen information, visit the product page or contact support.', 'allergen,ingredients,gluten,dairy,nuts,ginger'),
  ('Cancellation policy', 'billing', 'You can cancel your DRINKOO order within 2 hours of placement. Once shipped, cancellation is not possible. For cancellation requests, contact support@drinkoo.com with your order ID. Refunds for cancelled orders are processed within 3-5 business days.', 'cancel,cancellation,refund,order');

-- -------  promotions  -------
INSERT INTO promotions (promo_code, title, description, category, discount_pct, min_qty, valid_from, valid_until) VALUES
  ('SPARK20', '20% off sparkling drinks',
   'Buy 6 or more sparkling beverages and get 20% off automatically.',
   'sparkling', 20.0, 6, '2026-01-01', '2026-12-31'),

  ('NEWUSER10', '10% off your first order',
   'Welcome to DRINKOO! Get 10% off your first order on any product.',
   NULL, 10.0, 1, '2026-01-01', '2026-12-31'),

  ('BULK15', 'Bulk order 15% discount',
   'Order 24 or more units of any product and receive 15% off.',
   NULL, 15.0, 24, '2026-01-01', '2026-09-30'),

  ('SUMMER25', 'Summer juice fiesta 25% off',
   'Celebrate summer with 25% off all juice category products.',
   'juice', 25.0, 3, '2026-04-01', '2026-06-30');
