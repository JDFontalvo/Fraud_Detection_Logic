-- Tabla de Usuarios
CREATE TABLE usuarios (
    user_id VARCHAR(8) PRIMARY KEY,
    full_name VARCHAR(100),
    city_residence VARCHAR(50),
    risk_score FLOAT,
    created_at TIMESTAMP
);

-- Tabla de Cuentas
CREATE TABLE cuentas (
    account_id INT PRIMARY KEY,
    user_id VARCHAR(8) REFERENCES usuarios(user_id),
    account_type VARCHAR(20),
    balance DECIMAL(15, 2),
    status VARCHAR(20)
);

-- Tabla de Transacciones (Actualizada según tu script)
CREATE TABLE transacciones (
    transaction_id INT PRIMARY KEY,
    account_id INT REFERENCES cuentas(account_id),
    amount DECIMAL(15, 2),
    transaction_type VARCHAR(50),
    merchant_category VARCHAR(50),
    location_city VARCHAR(50),
    device_id VARCHAR(20),
    created_at TIMESTAMP
);

-- Contar cuántas transacciones llegaron
SELECT count(*) FROM transacciones;
