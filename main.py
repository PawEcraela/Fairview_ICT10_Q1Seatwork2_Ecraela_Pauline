from pyscript import document

# Variabels for skincare brand information
brand_name = "PolkiDots"                  # string
owner_name = "Pauline Ecraela"            # string
year_established = 2025                   # integer
popular_item_price = 250                  # integer
is_cruelty_free = True                    # boolean (true/false)
business_hours = "Mon-Sat: 9 AM - 6 PM"   # string
tax_rate = 0.08                           # float/decimal

product_names = [                         # list (because it is only in brackets)
    "Bubble Pop Cleanser",
    "Morning Dew Serum",
    "Cloud Cream Moisturizer"
]

menu_prices = {                           # dictionary (because it has pairs)
    "Bubble Pop Cleanser": 250,
    "Morning Dew Serum": 400,
    "Cloud Cream Moisturizer": 350,
    "Soothing Leaf Mask": 300,
    "Hydrating Mist": 280
}

common_allergens = [                      # list
    "Fragrance",
    "Alcohol",
    "Parabens"
]

care_tips = [                             # list
    "Patch test before use",
    "Store in a cool, dry place",
    "Avoid direct sunlight",
    "Keep away from eyes"
]


document.getElementById("brand_header").innerText = brand_name          #To display stuff on the webpage
document.getElementById("slogan").innerText = "Simple. Clean. Even."
document.getElementById("tagline").innerText = "Raw. Unpolished. Natural."


about_list = document.getElementById("brand_info_list") # abt the brand section
about_info = [
    f"Owner: {owner_name}",
    f"Founded: {year_established}",
    f"Cruelty-Free: {is_cruelty_free}",
    f"Business Hours: {business_hours}",
    f"Popular Item Price: ₱{popular_item_price}" 
]
for item in about_info:
    li = document.createElement("li")
    li.innerText = item
    about_list.appendChild(li)

# Product list
product_list = document.getElementById("product_list")
for product in product_names:
    li = document.createElement("li")
    li.innerText = product
    product_list.appendChild(li)

# Product prices
price_list = document.getElementById("price_list")
for product, price in menu_prices.items():
    li = document.createElement("li")
    li.innerText = f"{product}: ₱{price}"
    price_list.appendChild(li)

# Care instructions
care_list = document.getElementById("care_list")
for tip in care_tips:
    li = document.createElement("li")
    li.innerText = tip
    care_list.appendChild(li)
# Allergy Information
allergen_list = document.getElementById("allergen_list")
for allergen in common_allergens:
    li = document.createElement("li")
    li.innerText = allergen
    allergen_list.appendChild(li)
