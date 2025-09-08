#!/usr/bin/env python3
"""
Basic usage example for PyLabguru SDK
"""

from pylabguru import LabguruClient, AuthenticationError, NotFoundError

def main():
    # Initialize the client
    client = LabguruClient(
        base_url="https://your-labguru-instance.com",
        email="your-email@example.com",
        password="your-password"
    )
    
    try:
        # List all antibodies
        print("Fetching antibodies...")
        antibodies = client.antibodies.list(page=1, meta=True)
        print(f"Found antibodies: {antibodies}")
        
        # Create a new antibody
        print("\nCreating new antibody...")
        new_antibody_data = {
            "item": {
                "title": "Test Antibody",
                "description": "Created via Python SDK"
            }
        }
        new_antibody = client.antibodies.create(new_antibody_data)
        print(f"Created antibody: {new_antibody}")
        
        # List experiments
        print("\nFetching experiments...")
        experiments = client.experiments.list(page=1)
        print(f"Found experiments: {experiments}")
        
        # List protocols
        print("\nFetching protocols...")
        protocols = client.protocols.list()
        print(f"Found protocols: {protocols}")
        
        # Example of stock lookup by barcode
        print("\nLooking up stock by barcode...")
        try:
            stock = client.stocks.get_by_barcode("TEST123")
            print(f"Found stock: {stock}")
        except NotFoundError:
            print("Stock with barcode TEST123 not found")
            
    except AuthenticationError as e:
        print(f"Authentication failed: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()