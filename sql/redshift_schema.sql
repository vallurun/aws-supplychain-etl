CREATE TABLE IF NOT EXISTS public.shipments (
  shipment_id VARCHAR(64),
  sc_center VARCHAR(64),
  route VARCHAR(64),
  status VARCHAR(32),
  event_time TIMESTAMP,
  updated_at TIMESTAMP DEFAULT GETDATE()
);
