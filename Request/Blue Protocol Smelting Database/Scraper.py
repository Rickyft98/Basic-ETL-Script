import requests
import pandas as pd
import json
import time

def get_all_recipes(main_category="smelting", language="en"):
    """
    Get all recipes from all pages
    """
    base_url = 'https://questlog.gg/blue-protocol/api/trpc/database.getRecipes'
    all_recipes = []
    
    try:
        # Page 1 - Test Connection and get total pages
        params = {"language": language, "page": 1, "mainCategory": main_category, "subCategory": ""}
        r = requests.get(base_url, params={'input': json.dumps(params)})
        r.raise_for_status()  # Check for HTTP errors
        data = r.json() # Payload
        total_pages = data['result']['data']['pageCount']
        all_recipes.extend(data['result']['data']['pageData'])
        
        print(f"Page 1/{total_pages} - {len(data['result']['data']['pageData'])} recipes")
        
        # Pages 2 to total_pages
        for page in range(2, total_pages + 1):
            params["page"] = page
            r = requests.get(base_url, params={'input': json.dumps(params)})
            r.raise_for_status()
            recipes = r.json()['result']['data']['pageData']
            all_recipes.extend(recipes)
            print(f"Page {page}/{total_pages} - +{len(recipes)} recipes (Total: {len(all_recipes)})")
            time.sleep(0.5)
        
        return all_recipes
        
    except Exception as e:
        print(f"❌ Error fetching recipes: {e}")
        return []

if __name__ == '__main__':
    print("Downloading all recipes...")
    all_recipes = get_all_recipes()
    
    if all_recipes:
        df = pd.DataFrame(all_recipes)
        print(f"\n✅ Total recipes: {len(df)}")
        
        df.to_json('RecipesData.json', orient='records', indent=2)
        print("✅ Saved to RecipesData.json")
        
        # Optional: Show first few recipes as preview
        print("\n📝 Preview of first 3 recipes:")
        print(df[['name', 'grade', 'id']].head(3))
    else:
        print("❌ No recipes were downloaded. Check your connection or API.")