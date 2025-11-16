"""
Mock Shipment Data Generator
Generates large-scale mock shipment data for testing and development
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import uuid

class ShipmentDataGenerator:
    def __init__(self):
        # Major ports and their coordinates
        self.ports = {
            'Shanghai, China': (31.2304, 121.4737),
            'Singapore': (1.2966, 103.7764),
            'Hamburg, Germany': (53.5511, 9.9937),
            'Rotterdam, Netherlands': (51.9244, 4.4777),
            'Dubai, UAE': (25.2048, 55.2708),
            'Los Angeles, USA': (33.7701, -118.1937),
            'Long Beach, USA': (33.7701, -118.1937),
            'Hong Kong': (22.3193, 114.1694),
            'Busan, South Korea': (35.1796, 129.0756),
            'Antwerp, Belgium': (51.2194, 4.4025),
            'Mombasa, Kenya': (-4.0435, 39.6682),
            'Dar es Salaam, Tanzania': (-6.7924, 39.2083),
            'Durban, South Africa': (-29.8587, 31.0218),
            'Lagos, Nigeria': (6.4281, 3.4219),
            'Alexandria, Egypt': (31.2001, 29.9187)
        }
        
        # East African destination ports (primary focus)
        self.ea_destinations = [
            'Mombasa, Kenya',
            'Dar es Salaam, Tanzania',
            'Durban, South Africa',
            'Lagos, Nigeria'
        ]
        
        # Cargo types
        self.cargo_types = [
            'Electronics', 'Machinery', 'Textiles', 'Automotive Parts',
            'Chemicals', 'Food Products', 'Raw Materials', 'Consumer Goods',
            'Medical Equipment', 'Construction Materials', 'Furniture',
            'Pharmaceuticals', 'Agricultural Products', 'Steel Products'
        ]
        
        # Carriers
        self.carriers = [
            'Maersk Line', 'MSC', 'CMA CGM', 'COSCO Shipping',
            'Hapag-Lloyd', 'ONE', 'Evergreen', 'Yang Ming',
            'Emirates Shipping', 'Safmarine', 'PIL', 'ZIM'
        ]
        
        # Vessel names
        self.vessels = [
            'MSC Gulsun', 'Ever Ace', 'HMM Algeciras', 'MSC Mia',
            'OOCL Hong Kong', 'Madrid Maersk', 'Cosco Shipping Universe',
            'MSC Isabella', 'Ever Golden', 'Hamburg Express',
            'Dubai Trader', 'Nairobi Express', 'Mombasa Star'
        ]
    
    def generate_shipments(self, num_shipments=1000000):
        """Generate mock shipment data"""
        
        print(f"Generating {num_shipments:,} mock shipments...")
        
        shipments = []
        
        for i in range(num_shipments):
            if i % 100000 == 0:
                print(f"Generated {i:,} shipments...")
            
            # Generate shipment ID
            shipment_id = f"SHIP-{str(uuid.uuid4())[:8].upper()}"
            
            # Select origin and destination
            origin_port = random.choice(list(self.ports.keys()))
            # 70% chance of East African destination
            if random.random() < 0.7:
                destination_port = random.choice(self.ea_destinations)
            else:
                destination_port = random.choice(list(self.ports.keys()))
                while destination_port == origin_port:
                    destination_port = random.choice(list(self.ports.keys()))
            
            # Generate current location (somewhere between origin and destination)
            origin_coords = self.ports[origin_port]
            dest_coords = self.ports[destination_port]
            
            # Progress between 0.1 and 0.9 (10% to 90% of journey)
            progress = random.uniform(0.1, 0.9)
            current_lat = origin_coords[0] + (dest_coords[0] - origin_coords[0]) * progress
            current_lng = origin_coords[1] + (dest_coords[1] - origin_coords[1]) * progress
            
            # Add some random variation to current location
            current_lat += random.uniform(-2, 2)
            current_lng += random.uniform(-2, 2)
            
            # Generate ETA (1 to 30 days from now)
            eta_days = random.randint(1, 30)
            eta = datetime.now() + timedelta(days=eta_days)
            
            # Generate cargo details
            cargo_type = random.choice(self.cargo_types)
            cargo_value = random.uniform(10000, 500000)  # $10K to $500K
            container_count = random.randint(1, 10)
            
            # Generate carrier info
            carrier = random.choice(self.carriers)
            vessel = random.choice(self.vessels)
            
            # Generate basic risk score (will be updated by risk scoring job)
            risk_score = random.uniform(0, 100)
            
            shipment = {
                'shipment_id': shipment_id,
                'origin_port': origin_port,
                'destination_port': destination_port,
                'current_lat': round(current_lat, 6),
                'current_lng': round(current_lng, 6),
                'eta': eta.strftime('%Y-%m-%d %H:%M:%S'),
                'cargo_type': cargo_type,
                'cargo_value': round(cargo_value, 2),
                'container_count': container_count,
                'carrier': carrier,
                'vessel_name': vessel,
                'risk_score': round(risk_score, 2)
            }
            
            shipments.append(shipment)
        
        return pd.DataFrame(shipments)
    
    def save_to_csv(self, df, filename='/data/mock_shipments.csv'):
        """Save shipments to CSV file"""
        print(f"Saving {len(df):,} shipments to {filename}...")
        df.to_csv(filename, index=False)
        print(f"Saved successfully!")
        
        # Print sample statistics
        print("\nDataset Statistics:")
        print(f"Total shipments: {len(df):,}")
        print(f"Unique origins: {df['origin_port'].nunique()}")
        print(f"Unique destinations: {df['destination_port'].nunique()}")
        print(f"Average cargo value: ${df['cargo_value'].mean():,.2f}")
        print(f"Date range: {df['eta'].min()} to {df['eta'].max()}")

def main():
    """Main function to generate mock data"""
    generator = ShipmentDataGenerator()
    
    # Generate 1M+ shipments
    num_shipments = 1000000
    df = generator.generate_shipments(num_shipments)
    
    # Save to CSV
    generator.save_to_csv(df)
    
    print("\nMock data generation completed!")

if __name__ == "__main__":
    main()