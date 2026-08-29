ALTER TABLE customers ADD COLUMN email TEXT;
UPDATE customers SET email = lower(name) || '@example.test' WHERE email IS NULL;
