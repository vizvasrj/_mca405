inventory_data = [
    {"id": "P001", "name": "Amul Butter (500g)", "stock": 150, "reorder_level": 50, "price": 255.00},
    {"id": "P002", "name": "Tata Salt (1kg)",    "stock": 40,  "reorder_level": 100, "price": 28.00},  
    {"id": "P003", "name": "Aashirvaad Atta",    "stock": 25,  "reorder_level": 30,  "price": 210.00}, 
    {"id": "P004", "name": "Maggi Noodles (4x)", "stock": 200, "reorder_level": 80,  "price": 56.00},
    {"id": "P005", "name": "Parle-G Biscuits",   "stock": 500, "reorder_level": 150, "price": 10.00},
    {"id": "P006", "name": "Dabur Honey (250g)", "stock": 15,  "reorder_level": 20,  "price": 95.00}   
]

def generate_inventory_reports(inventory):
    print("\n" + "="*50)
    print("report 1: stock availability")
    print("="*50)
    print("Product ID, Product Name, Current Stock")
    
    for item in inventory:
        print(f"{item['id']}, {item['name']}, {item['stock']} units")
    
    print("\n" + "="*50)
    print("report 2: reorder alerts")
    print("="*50)
    
    items_to_reorder = []
    for item in inventory:
        
        if item['stock'] <= item['reorder_level']:
            items_to_reorder.append(item)
            
    if len(items_to_reorder) == 0:
        print("All products have sufficient stock. No reordering needed.")
    else:
        print("Product Name, Current Stock, Minimum Required")
        for item in items_to_reorder:
            print(f"{item['name']}, {item['stock']} units, {item['reorder_level']} units")

    print("\n" + "="*50)
    print("report 3: inventory valuation")
    print("="*50)
    print("Product Name, Stock x Price, Total Value")
    
    grand_total_value = 0
    
    for item in inventory:
        item_total_value = item['stock'] * item['price']
        grand_total_value += item_total_value
        formatted_price = f"₹{item['price']:,.2f}"
        formatted_item_value = f"₹{item_total_value:,.2f}"
        print(f"{item['name']}, {item['stock']} x {formatted_price}, {formatted_item_value}")
        
    print("-" * 50)
    
    print(f"grand total inventory value: ₹{grand_total_value:,.2f}")
    print("="*50 + "\n")

if __name__ == "__main__":
    print("SAURAV RAJ | R24CA2CA0028")
    generate_inventory_reports(inventory_data)