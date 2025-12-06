-- Taxi Booking System Database Schema
-- SQLite Database Schema

-- Drop existing tables if they exist (for fresh install)
DROP TABLE IF EXISTS trip;
DROP TABLE IF EXISTS payment;
DROP TABLE IF EXISTS booking;
DROP TABLE IF EXISTS vehicle;
DROP TABLE IF EXISTS driver;
DROP TABLE IF EXISTS customer;
DROP TABLE IF EXISTS admin;

-- Admin Table
CREATE TABLE IF NOT EXISTS admin (
    admin_id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(55) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    name VARCHAR(155) NOT NULL,
    phone VARCHAR(25) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Customer Table
CREATE TABLE IF NOT EXISTS customer (
    customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(255) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    name VARCHAR(255) NOT NULL,
    address VARCHAR(255) NOT NULL,
    phone VARCHAR(255) UNIQUE NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    registered BOOLEAN DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Driver Table
CREATE TABLE IF NOT EXISTS driver (
    driver_id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(255) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    name VARCHAR(255) NOT NULL,
    address VARCHAR(255) NOT NULL,
    phone VARCHAR(25) UNIQUE NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    license_num VARCHAR(25) UNIQUE NOT NULL,
    status VARCHAR(255) DEFAULT 'available',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Vehicle Table
CREATE TABLE IF NOT EXISTS vehicle (
    vehicle_id INTEGER PRIMARY KEY AUTOINCREMENT,
    driver_id INTEGER UNIQUE,
    vehicle_type VARCHAR(255) NOT NULL,
    vehicle_num VARCHAR(255) UNIQUE NOT NULL,
    capacity INTEGER NOT NULL,
    model VARCHAR(255) NOT NULL,
    FOREIGN KEY (driver_id) REFERENCES driver(driver_id) ON DELETE SET NULL
);

-- Booking Table (Central table)
CREATE TABLE IF NOT EXISTS booking (
    booking_id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER NOT NULL,
    driver_id INTEGER,
    admin_id INTEGER,
    pick_up_location VARCHAR(255) NOT NULL,
    drop_location VARCHAR(255) NOT NULL,
    date_and_time TIMESTAMP NOT NULL,
    charge REAL DEFAULT 0.0,
    distance REAL DEFAULT 0.0,
    status VARCHAR(255) DEFAULT 'pending',
    duration INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES customer(customer_id) ON DELETE CASCADE,
    FOREIGN KEY (driver_id) REFERENCES driver(driver_id) ON DELETE SET NULL,
    FOREIGN KEY (admin_id) REFERENCES admin(admin_id) ON DELETE SET NULL
);

-- Payment Table
CREATE TABLE IF NOT EXISTS payment (
    payment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    booking_id INTEGER NOT NULL,
    amount REAL NOT NULL,
    payment_method VARCHAR(255) NOT NULL,
    payment_status VARCHAR(255) DEFAULT 'pending',
    payment_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (booking_id) REFERENCES booking(booking_id) ON DELETE CASCADE
);

-- Trip Table
CREATE TABLE IF NOT EXISTS trip (
    trip_id INTEGER PRIMARY KEY AUTOINCREMENT,
    booking_id INTEGER NOT NULL,
    trip_start TIMESTAMP,
    trip_end TIMESTAMP,
    distance REAL DEFAULT 0.0,
    trip_status VARCHAR(255) DEFAULT 'scheduled',
    FOREIGN KEY (booking_id) REFERENCES booking(booking_id) ON DELETE CASCADE
);

-- Create Indexes for Better Performance
CREATE INDEX IF NOT EXISTS idx_customer_username ON customer(username);
CREATE INDEX IF NOT EXISTS idx_driver_username ON driver(username);
CREATE INDEX IF NOT EXISTS idx_admin_username ON admin(username);
CREATE INDEX IF NOT EXISTS idx_booking_customer ON booking(customer_id);
CREATE INDEX IF NOT EXISTS idx_booking_driver ON booking(driver_id);
CREATE INDEX IF NOT EXISTS idx_booking_status ON booking(status);
CREATE INDEX IF NOT EXISTS idx_booking_datetime ON booking(date_and_time);
CREATE INDEX IF NOT EXISTS idx_payment_booking ON payment(booking_id);
CREATE INDEX IF NOT EXISTS idx_trip_booking ON trip(booking_id);