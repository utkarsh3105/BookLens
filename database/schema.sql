
CREATE DATABASE IF NOT EXISTS booklens
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE booklens;

CREATE TABLE IF NOT EXISTS books (
    id INT AUTO_INCREMENT PRIMARY KEY,
    upc VARCHAR(50) NOT NULL UNIQUE,
    title VARCHAR(500) NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    currency VARCHAR(3) DEFAULT 'GBP',
    rating TINYINT NOT NULL,
    category VARCHAR(100) NOT NULL,
    availability VARCHAR(100),
    stock_quantity INT,
    product_url VARCHAR(1000) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP,

    INDEX idx_category (category),
    INDEX idx_price (price),
    INDEX idx_rating (rating),

    CHECK (rating BETWEEN 1 AND 5),
    CHECK (price >= 0)
);
