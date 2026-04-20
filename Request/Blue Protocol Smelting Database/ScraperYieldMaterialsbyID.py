import requests
import pandas as pd
import json
import time

def get_recipe_by_ID(recipe_id, language="en"):  # ← Recibe un ID
    """
    Get a SINGLE recipe by ID
    """
    base_url = 'https://questlog.gg/blue-protocol/api/trpc/database.getRecipe'
    params = {"id": str(recipe_id), "language": language}
    r = requests.get(base_url, params={'input': json.dumps(params)})
    r.raise_for_status()  # Check for HTTP errors
    return r.json()

def get_all_recipes():
    """
    Scrap all recipes from all pages using the get_all_recipes_by_ID function
        first get all IDs from the first page, then loop through them to get each recipe by ID
    """ 
    df = pd.read_json("Request/JSON Files/Smelting.json")
    recipe_ids = df['id'].tolist()
    print(f"Found {len(recipe_ids)} recipe IDs. Fetching details for each recipe...")
    
    all_recipes = []

    for idx, recipe_id in enumerate(recipe_ids, start=1):
        recipe_data = get_recipe_by_ID(recipe_id)
        all_recipes.append(recipe_data)
        print(f"Fetched recipe {idx}/{len(recipe_ids)} - ID: {recipe_id}")
        time.sleep(0.5)  # Prevention of rate limiting
    return all_recipes
# After fetching all recipes by ID, we need to extract the 'result.data' from each response and create a cleaner DataFrame
def extract_all_result_data(data):

    # ✅ Extraer todos los result.data
    all_recipes = []
    for item in data:
        recipe_data = item['result']['data']
        all_recipes.append(recipe_data)
    
    df = pd.DataFrame(all_recipes)
    return df


        
if __name__ == '__main__':
    #print("Downloading all recipes...")
    all_recipes = get_all_recipes()  # 
    df = extract_all_result_data(all_recipes)
    df.to_json('SmeltingRecipesData.json', orient='records', indent=2)
    print("✅ Saved to SmeltingRecipesData.json")