
-- Rule 1: Every order must belong to an existing customer.
SELECT
    o.id AS order_id,
    o.customer_id
FROM orders o
LEFT JOIN customers c
    ON o.customer_id = c.id
WHERE c.id IS NULL;


-- Rule 2: No two customers should share an email address.
SELECT
    email,
    COUNT(*) AS duplicate_count
FROM customers
WHERE email IS NOT NULL
GROUP BY email
HAVING COUNT(*) > 1;
