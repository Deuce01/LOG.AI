-- LogiRisk AI Database Initialization
-- Creates the database schema and initial data

-- Create the database (if running manually)
-- CREATE DATABASE logirisk;

-- Connect to the database
\c logirisk;

-- Create enum types
CREATE TYPE risk_level AS ENUM ('Low', 'Medium', 'High');

-- Create shipments table
CREATE TABLE IF NOT EXISTS shipments (
    id VARCHAR(50) PRIMARY KEY,
    origin_port VARCHAR(100) NOT NULL,
    destination_port VARCHAR(100) NOT NULL,
    current_lat FLOAT NOT NULL,
    current_lng FLOAT NOT NULL,
    current_location_name VARCHAR(200),
    eta TIMESTAMP NOT NULL,
    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    risk_level risk_level DEFAULT 'Low',
    risk_score FLOAT DEFAULT 0.0,
    risk_reason TEXT,
    risk_factors JSONB,
    cargo_type VARCHAR(100),
    cargo_value FLOAT,
    container_count INTEGER,
    carrier VARCHAR(100),
    vessel_name VARCHAR(100)
);

-- Create indexes for better performance
CREATE INDEX IF NOT EXISTS idx_shipments_risk_level ON shipments(risk_level);
CREATE INDEX IF NOT EXISTS idx_shipments_risk_score ON shipments(risk_score DESC);
CREATE INDEX IF NOT EXISTS idx_shipments_eta ON shipments(eta);
CREATE INDEX IF NOT EXISTS idx_shipments_location ON shipments(current_lat, current_lng);

-- Create risk events table for storing scraped risk data
CREATE TABLE IF NOT EXISTS risk_events (
    id SERIAL PRIMARY KEY,
    event_type VARCHAR(50) NOT NULL,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    location VARCHAR(200),
    latitude FLOAT,
    longitude FLOAT,
    severity VARCHAR(20),
    start_date TIMESTAMP,
    end_date TIMESTAMP,
    source VARCHAR(100),
    source_url TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE
);

-- Create indexes for risk events
CREATE INDEX IF NOT EXISTS idx_risk_events_type ON risk_events(event_type);
CREATE INDEX IF NOT EXISTS idx_risk_events_location ON risk_events(latitude, longitude);
CREATE INDEX IF NOT EXISTS idx_risk_events_active ON risk_events(is_active);
CREATE INDEX IF NOT EXISTS idx_risk_events_date ON risk_events(start_date, end_date);

-- Create analysis logs table
CREATE TABLE IF NOT EXISTS analysis_logs (
    id SERIAL PRIMARY KEY,
    shipment_id VARCHAR(50) REFERENCES shipments(id),
    analysis_type VARCHAR(50) NOT NULL,
    request_data JSONB,
    response_data JSONB,
    processing_time_ms INTEGER,
    status VARCHAR(20) DEFAULT 'success',
    error_message TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create index for analysis logs
CREATE INDEX IF NOT EXISTS idx_analysis_logs_shipment ON analysis_logs(shipment_id);
CREATE INDEX IF NOT EXISTS idx_analysis_logs_date ON analysis_logs(created_at);

-- Insert sample data for development
INSERT INTO shipments (
    id, origin_port, destination_port, current_lat, current_lng, 
    current_location_name, eta, risk_level, risk_score, risk_reason,
    cargo_type, cargo_value, container_count, carrier, vessel_name
) VALUES 
(
    'SHIP-001', 'Shanghai, China', 'Mombasa, Kenya', 
    1.2921, 36.8219, 'Mombasa Port', 
    CURRENT_TIMESTAMP + INTERVAL '3 days',
    'High', 85.0, 'Port strike at destination',
    'Electronics', 250000.00, 2, 'Maersk Line', 'MSC Gulsun'
),
(
    'SHIP-002', 'Hamburg, Germany', 'Dar es Salaam, Tanzania',
    -6.7924, 39.2083, 'Dar es Salaam Port',
    CURRENT_TIMESTAMP + INTERVAL '5 days',
    'Medium', 65.0, 'Weather delays expected',
    'Machinery', 180000.00, 3, 'Hapag-Lloyd', 'Hamburg Express'
),
(
    'SHIP-003', 'Dubai, UAE', 'Nairobi, Kenya',
    -1.2864, 36.8172, 'Inland Transport',
    CURRENT_TIMESTAMP + INTERVAL '1 day',
    'Low', 25.0, 'Normal transit',
    'Textiles', 75000.00, 1, 'Emirates Shipping', 'Dubai Trader'
);

-- Insert sample risk events
INSERT INTO risk_events (
    event_type, title, description, location, latitude, longitude,
    severity, start_date, end_date, source, is_active
) VALUES
(
    'labor_dispute', 'Port Workers Strike', 
    'Dock workers at Mombasa port have initiated a strike over wage disputes',
    'Mombasa, Kenya', -4.0435, 39.6682,
    'High', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP + INTERVAL '7 days',
    'Maritime News', TRUE
),
(
    'weather', 'Tropical Cyclone Warning',
    'Cyclone Belna approaching shipping lanes in the Indian Ocean',
    'Indian Ocean', -15.0, 60.0,
    'Medium', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP + INTERVAL '3 days',
    'Weather Service', TRUE
),
(
    'port_congestion', 'Severe Port Congestion',
    'Container backlog causing 2-3 day delays at Hamburg port',
    'Hamburg, Germany', 53.5511, 9.9937,
    'Medium', CURRENT_TIMESTAMP - INTERVAL '2 days', CURRENT_TIMESTAMP + INTERVAL '5 days',
    'Port Authority', TRUE
);

-- Grant permissions (adjust as needed for your setup)
-- GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO logirisk_user;
-- GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO logirisk_user;