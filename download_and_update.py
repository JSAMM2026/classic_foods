from duckduckgo_search import DDGS
import urllib.request
import os
import re
import time

menu_data = {
    "starters": [
        {"name": "Classic Bruschetta", "price": "₹150", "desc": "Grilled sourdough topped with slow-roasted tomatoes, basil, and olive oil.", "tags": ["Vegetarian"]},
        {"name": "Wild Mushroom Bisque", "price": "₹180", "desc": "Creamy mushroom soup with a swirl of truffle oil and fresh thyme.", "tags": ["Gluten Free"]},
        {"name": "Crispy Chilli Corn", "price": "₹160", "desc": "Sweet corn kernels fried to a crisp and tossed with peppers and spices.", "tags": ["Vegetarian", "Spicy"]},
        {"name": "Paneer Tikka", "price": "₹220", "desc": "Cottage cheese cubes marinated in yogurt and spices, grilled in a tandoor.", "tags": ["Vegetarian", "Chef's Pick"]},
        {"name": "Chicken 65", "price": "₹250", "desc": "Spicy, deep-fried chicken morsels tossed in curry leaves and chilies.", "tags": ["Spicy", "Bestseller"]},
        {"name": "Vegetable Spring Rolls", "price": "₹140", "desc": "Crispy rolls stuffed with julienned vegetables, served with sweet chili dip.", "tags": ["Vegetarian"]},
        {"name": "Honey Chilli Potato", "price": "₹160", "desc": "Crispy potato wedges tossed in a sweet and spicy sesame honey glaze.", "tags": ["Vegetarian"]},
        {"name": "Gobi Manchurian", "price": "₹180", "desc": "Cauliflower florets fried and tossed in a tangy soy-garlic sauce.", "tags": ["Vegetarian"]},
        {"name": "Tandoori Chicken (Half)", "price": "₹350", "desc": "Classic bone-in chicken marinated in tandoori spices and charred to perfection.", "tags": ["Gluten Free"]},
        {"name": "Hara Bhara Kebab", "price": "₹190", "desc": "Pan-fried patties made from spinach, peas, and potatoes with mild spices.", "tags": ["Vegetarian"]}
    ],
    "mains": [
        {"name": "Butter Chicken", "price": "₹320", "desc": "Tender chicken tikka simmered in a rich, creamy tomato gravy.", "tags": ["Bestseller", "Gluten Free"]},
        {"name": "Paneer Butter Masala", "price": "₹280", "desc": "Soft paneer cubes cooked in a mildly spiced, velvety tomato and cashew curry.", "tags": ["Vegetarian", "Gluten Free"]},
        {"name": "Hyderabadi Mutton Biryani", "price": "₹380", "desc": "Aromatic basmati rice layered with tender mutton and slow-cooked in dum style.", "tags": ["Chef's Pick", "Spicy"]},
        {"name": "Chicken Dum Biryani", "price": "₹320", "desc": "Classic Hyderabadi style biryani with marinated chicken and saffron infused rice.", "tags": ["Bestseller"]},
        {"name": "Dal Makhani", "price": "₹220", "desc": "Slow-cooked black lentils and kidney beans enriched with butter and cream.", "tags": ["Vegetarian"]},
        {"name": "Kadai Vegetable", "price": "₹240", "desc": "Mixed vegetables wok-tossed with crushed spices and bell peppers.", "tags": ["Vegetarian", "Vegan"]},
        {"name": "Truffle Tagliatelle", "price": "₹350", "desc": "House-made egg pasta tossed in black truffle cream and wild mushrooms.", "tags": ["Vegetarian"]},
        {"name": "Grilled Lemon Herb Fish", "price": "₹390", "desc": "Pan-seared fish fillet served with buttered veggies and lemon caper sauce.", "tags": ["Gluten Free"]},
        {"name": "Mushroom Masala", "price": "₹260", "desc": "Fresh button mushrooms cooked in a semi-dry onion and tomato gravy.", "tags": ["Vegetarian", "Gluten Free"]},
        {"name": "Chicken Tikka Masala", "price": "₹330", "desc": "Roasted chicken chunks in a spicy, flavorful onion-tomato gravy.", "tags": ["Spicy"]}
    ],
    "desserts": [
        {"name": "Chocolate Lava Cake", "price": "₹190", "desc": "Warm chocolate fondant with a molten center, served with vanilla ice cream.", "tags": ["Vegetarian"]},
        {"name": "Classic Tiramisu", "price": "₹220", "desc": "Espresso-drenched savoiardi, silky mascarpone cream, and cocoa powder.", "tags": ["Vegetarian"]},
        {"name": "Sizzling Brownie", "price": "₹240", "desc": "Warm walnut brownie served on a hot sizzler plate with ice cream and chocolate sauce.", "tags": ["Vegetarian", "Bestseller"]},
        {"name": "Gulab Jamun", "price": "₹90", "desc": "Deep-fried milk dumplings soaked in cardamom-scented sugar syrup.", "tags": ["Vegetarian"]},
        {"name": "Rasmalai", "price": "₹120", "desc": "Soft cottage cheese discs soaked in sweetened, thickened saffron milk.", "tags": ["Vegetarian", "Gluten Free"]},
        {"name": "Gajar Ka Halwa", "price": "₹140", "desc": "Traditional slow-cooked carrot pudding with nuts and khoya (seasonal).", "tags": ["Vegetarian", "Gluten Free"]},
        {"name": "Fruit Custard", "price": "₹110", "desc": "Chilled vanilla custard mixed with fresh seasonal fruits.", "tags": ["Vegetarian", "Gluten Free"]},
        {"name": "Crème Brûlée", "price": "₹210", "desc": "Classic French vanilla custard with a perfectly caramelized sugar crust.", "tags": ["Vegetarian", "Gluten Free"]},
        {"name": "Ice Cream Sundae", "price": "₹160", "desc": "Three scoops of ice cream topped with nuts, cherries, and chocolate syrup.", "tags": ["Vegetarian"]},
        {"name": "Matka Kulfi", "price": "₹130", "desc": "Rich and creamy traditional Indian frozen dessert with pistachios.", "tags": ["Vegetarian", "Gluten Free"]}
    ],
    "beverages": [
        {"name": "Fresh Lime Soda", "price": "₹80", "desc": "Refreshing cooler with freshly squeezed lemon juice, sweet or salted.", "tags": ["Vegan", "Gluten Free"]},
        {"name": "Classic Mojito", "price": "₹140", "desc": "Muddled mint, lime, sugar, and soda water.", "tags": ["Vegan"]},
        {"name": "Sweet Lassi", "price": "₹90", "desc": "Thick, creamy yogurt drink blended with sugar and a hint of cardamom.", "tags": ["Vegetarian", "Gluten Free"]},
        {"name": "Cold Coffee with Ice Cream", "price": "₹160", "desc": "Blended iced coffee topped with a scoop of vanilla ice cream.", "tags": ["Vegetarian"]},
        {"name": "Mango Lassi", "price": "₹120", "desc": "Classic yogurt-based mango smoothie.", "tags": ["Vegetarian", "Gluten Free"]},
        {"name": "Masala Chai", "price": "₹50", "desc": "Indian tea brewed with milk and aromatic spices.", "tags": ["Vegetarian"]},
        {"name": "Filter Coffee", "price": "₹60", "desc": "Traditional South Indian style frothy coffee.", "tags": ["Vegetarian"]},
        {"name": "Virgin Piña Colada", "price": "₹170", "desc": "A tropical blend of pineapple juice and coconut cream.", "tags": ["Vegetarian", "Gluten Free"]},
        {"name": "Watermelon Juice", "price": "₹110", "desc": "Freshly pressed watermelon juice, no added sugar.", "tags": ["Vegan", "Gluten Free"]},
        {"name": "Diet Coke", "price": "₹60", "desc": "Selection of canned soft drinks.", "tags": ["Vegan", "Gluten Free"]}
    ]
}

os.makedirs('assets/images/menu_real', exist_ok=True)

print("Downloading images...")
with DDGS() as ddgs:
    for category, items in menu_data.items():
        for i, item in enumerate(items):
            query = f"{item['name']} food photography high quality"
            if category == 'beverages':
                query = f"{item['name']} drink photography"
            
            # get image url
            filename = f"assets/images/menu_real/{category}_{i+1}.jpg"
            item['img'] = f"{category}_{i+1}.jpg"
            
            if os.path.exists(filename):
                continue
                
            try:
                results = ddgs.images(query, max_results=2)
                if results:
                    url = results[0]['image']
                    
                    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                    with urllib.request.urlopen(req, timeout=5) as response:
                        with open(filename, 'wb') as f:
                            f.write(response.read())
                    print(f"Downloaded {filename} for {item['name']}")
                else:
                    print(f"No results for {item['name']}")
            except Exception as e:
                print(f"Error for {item['name']}: {e}")
                
            time.sleep(1)

def create_html(items, cat_id):
    html = '<div class="menu-grid">\n'
    for i, item in enumerate(items):
        tags_html = "".join([f'<span class="tag tag-veg">{t}</span>' for t in item["tags"]])
        html += f"""
            <article class="menu-card reveal-card">
              <div class="menu-card-img-wrap">
                <img src="assets/images/menu_real/{item['img']}" alt="{item['name']}" class="menu-card-img" loading="lazy" />
              </div>
              <div class="menu-card-body">
                <div class="menu-card-header">
                  <h3 class="menu-item-name">{item['name']}</h3>
                  <span class="menu-item-price">{item['price']}</span>
                </div>
                <p class="menu-item-desc">{item['desc']}</p>
                <div class="menu-item-tags">
                  {tags_html}
                </div>
              </div>
            </article>
"""
    html += '          </div>'
    return html

print("Updating index.html...")
with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

starters_html = create_html(menu_data["starters"], "starters")
content = re.sub(r'(<div class="menu-panel active" id="tab-starters".*?>\s*)<div class="menu-grid">.*?</div>(\s*</div>\s*<!-- MAINS -->)', 
                 r'\1' + starters_html + r'\2', content, flags=re.DOTALL)

mains_html = create_html(menu_data["mains"], "mains")
content = re.sub(r'(<div class="menu-panel" id="tab-mains".*?>\s*)<div class="menu-grid">.*?</div>(\s*</div>\s*<!-- DESSERTS -->)', 
                 r'\1' + mains_html + r'\2', content, flags=re.DOTALL)

desserts_html = create_html(menu_data["desserts"], "desserts")
content = re.sub(r'(<div class="menu-panel" id="tab-desserts".*?>\s*)<div class="menu-grid">.*?</div>(\s*</div>\s*<!-- BEVERAGES -->)', 
                 r'\1' + desserts_html + r'\2', content, flags=re.DOTALL)

beverages_html = create_html(menu_data["beverages"], "beverages")
content = re.sub(r'(<div class="menu-panel" id="tab-beverages".*?>\s*)<div class="menu-grid">.*?</div>(\s*</div>\s*<div class="menu-footer reveal-up">)', 
                 r'\1' + beverages_html + r'\2', content, flags=re.DOTALL)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Done!")
