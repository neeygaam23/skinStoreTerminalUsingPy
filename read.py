"""
read.py contains  funcitons to read datas from file 

Author: Nigam Niroula
Description: read.py contains the code to read data from file. And if the file is not found, it creates 
a new file with default data which is written in exception handling block.

"""


def read_products_file():
    
    """code to read products from file"""
    
    products = []
    try:
        with open("products.txt", "r") as file:
            for line in file:
                if line.strip():
                    parts = line.strip().split(", ")
                    if len(parts) == 5:
                        item = {
                            "name": parts[0],
                            "brand": parts[1],
                            "stock": int(parts[2]),
                            "cost_price": float(parts[3]),
                            "origin": parts[4]
                        }
                        products.append(item)
                        
    except FileNotFoundError:
        print("Products file not found. Creating it now.")
        with open("products.txt", "w") as file:
            file.write("Vitamin C Serum, Garnier, 200, 1000, France\n")
            file.write("Skin Cleanser, amarda, 100, 280, Switzerland\n")
            file.write("Sunscreen, Bustin, 200, 700, India\n")
            file.write("Moisturizer, kerala, 150, 500, Afganistan\n")
            file.write("Men Facewash, garniermen, 300, 200, India\n")
            file.write("Fair and lovely, goria, 250, 600, Nepal\n")
            file.write("Fresh aura, Lotus, 150, 400, Bangladesh\n")
            file.write("Lipstick, ponds, 200, 300, China\n")
            file.write("Face Toner, CG, 180, 350, USA\n")
            file.write("Scrub, The Body Shop, 120, 800, UK\n")
        products = read_products_file()
    return products
