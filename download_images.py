import urllib.request
import urllib.parse
import json
import os
import time

items = {
    "starters": [
        "Bruschetta",
        "Mushroom soup",
        "Crispy corn",
        "Paneer tikka",
        "Chicken 65",
        "Spring roll",
        "Chilli potato",
        "Gobi manchurian",
        "Tandoori chicken",
        "Hara bhara kebab"
    ],
    "mains": [
        "Butter chicken",
        "Paneer makhani",
        "Hyderabadi biryani",
        "Biryani",
        "Dal makhani",
        "Mixed vegetable curry",
        "Tagliatelle",
        "Fish fillet",
        "Mushroom curry",
        "Chicken tikka masala"
    ],
    "desserts": [
        "Molten chocolate cake",
        "Tiramisu",
        "Chocolate brownie",
        "Gulab jamun",
        "Ras malai",
        "Gajar ka halwa",
        "Custard",
        "Creme brulee",
        "Sundae",
        "Kulfi"
    ],
    "beverages": [
        "Limeade",
        "Mojito",
        "Lassi",
        "Iced coffee",
        "Mango lassi",
        "Masala chai",
        "Indian filter coffee",
        "Pina colada",
        "Watermelon juice",
        "Diet Coke"
    ]
}

os.makedirs('assets/images/menu_new', exist_ok=True)

def get_wiki_image(query):
    search_url = f"https://en.wikipedia.org/w/api.php?action=query&list=search&srsearch={urllib.parse.quote(query)}&utf8=&format=json&srlimit=1"
    headers = {'User-Agent': 'ClassicFoodsBot/1.0 (contact@classicfoods.com)'}
    try:
        req = urllib.request.Request(search_url, headers=headers)
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode())
            if not data['query']['search']:
                return None
            title = data['query']['search'][0]['title']
            
            time.sleep(1) # delay
            
            image_url = f"https://en.wikipedia.org/w/api.php?action=query&titles={urllib.parse.quote(title)}&prop=pageimages&format=json&pithumbsize=600"
            req2 = urllib.request.Request(image_url, headers=headers)
            with urllib.request.urlopen(req2) as response2:
                data2 = json.loads(response2.read().decode())
                pages = data2['query']['pages']
                page = list(pages.values())[0]
                if 'thumbnail' in page:
                    return page['thumbnail']['source']
    except Exception as e:
        print(f"Error for {query}: {e}")
    return None

for category, items_list in items.items():
    for i, item in enumerate(items_list):
        # check if already exists
        prefix = f"assets/images/menu_new/{category}_{i+1}"
        if any(os.path.exists(f"{prefix}.{ext}") for ext in ['jpg', 'jpeg', 'png']):
            print(f"Skipping {item}, already downloaded.")
            continue
            
        img_url = get_wiki_image(item)
        if img_url:
            ext = img_url.split('.')[-1]
            if len(ext) > 4: ext = 'jpg'
            filename = f"{prefix}.{ext}"
            try:
                req = urllib.request.Request(img_url, headers={'User-Agent': 'Mozilla/5.0'})
                with urllib.request.urlopen(req) as response:
                    with open(filename, 'wb') as out_file:
                        out_file.write(response.read())
                print(f"Downloaded {filename} for {item}")
            except Exception as e:
                print(f"Failed to download image for {item}: {e}")
        else:
            print(f"No image found for {item}")
        time.sleep(1.5) # delay between items
