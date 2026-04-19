
from pickle import LIST
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time
import sys
import traceback
import pandas as pd
from pathlib import Path
'''
This script automates the process of logging into an Odoo CRM system and performing searches based on a list of phone numbers or IDs. It uses Selenium for browser automation and includes error handling and progress tracking.
'''
LOGIN_PATH = '/web/login'

# Credentials
try:
    config_path = Path(__file__).parent / "config.json"
    credentials = pd.read_json(config_path).to_dict()
    
    USERNAME = credentials['baseurl']['PBX']['username']
    PASSWORD = credentials['baseurl']['PBX']['password']
    BASE_URL = credentials['baseurl']['PBX']['URL']
    print(f"✅ Credentials loaded - User: {USERNAME}")
    
except FileNotFoundError:
    print(f"❌ config.json not found {config_path}")
    raise
    
except KeyError as e:
    print(f"❌ Invalid JSON structure - Missing key: {e}")
    raise

# Search Data

ID_LIST =  []
# ID_LIST = pd.read_csv("file.csv")
PHONE_LIST = [
    '+1234122661039', '+1234245818191', '+1234129605252', '+1234122964563',
    '+1234123996359', '+1234142508394', '+1234121720297', '+1234245684832',
    '+1234164726855', '+1234126327705', '+1234145148012', '+1234120322902',
    '+1234162079079', '+1234121658025', '+1234245370329', '+1234123586006',
    '+1234141203694', '+1234242060125', '+1234125061747', '+1234165540418',
    '+1234241986829', '+1234125830250', '+1234149400894', '+1234221930049',
    '+1234128296813']

# PHONE_LIST = pd.read_csv("file.csv")

class OdooAutomation:


    def __init__(self):
        self.driver = None

     # Progress bar function

    def show_progress(self, current, total, description="Progress"):
            """Show a progress bar in console"""
            bar_length = 40
            percent = 100 * (current / float(total))
            filled_length = int(bar_length * current // total)
            bar = '█' * filled_length + '░' * (bar_length - filled_length)
            
            sys.stdout.write(f'\r{description}: |{bar}| {percent:.1f}% ({current}/{total})')
            sys.stdout.flush()
            
            if current == total:
                print()  # New line when complete

     #Function to open browser
    def open_browser(self): 
        """Initialize and open the browser"""
        print("🚀 Opening browser...")
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        print("✅ Browser ready")
        
     # Autologin function
    def fill_login_form(self):
        """Main logic: Navigate, fill form, and login"""
        
        # Step 1: Go to login page
        print("📄 Opening login page...")
        self.driver.get(f"{BASE_URL}{LOGIN_PATH}")
        time.sleep(5)
        
        # Step 2: Wait for and fill login form
        print("⏳ Waiting for login form...")


        username_field = WebDriverWait(self.driver, 15).until(
            EC.presence_of_element_located((By.ID, "login"))
        )
        
        print("🔑 Filling credentials...")
        username_field.click()
        time.sleep(1)
        username_field.send_keys(USERNAME)
        
        password_field = self.driver.find_element(By.NAME, "password")
        password_field.send_keys(PASSWORD)
        password_field.send_keys(Keys.RETURN)

        # Step 3: Wait for login success
        print("🔐 Waiting for login...")
        WebDriverWait(self.driver, 15).until(
            EC.url_changes(f"{BASE_URL}{LOGIN_PATH}")
        )
        print("✅ Login successful")

    #Navigate from Main to CRM
    def fromMainToCRM(self): 
        print("Clicking CRM menu item...")
        crm_link = WebDriverWait(self.driver, 5).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href='/odoo/crm']")))       
        crm_link.click()

    def fromMainToContracts(self): #Navigate from Main to Contacts
        print("Clicking Contacts menu item...")
        contacts_link = WebDriverWait(self.driver, 5).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, 'a[href="/odoo/action-456"]')))       
        contacts_link.click()


    def LoopAllSearches(self, search_list, module_name): #Loop through any list in any module
        print(f"\n🔍 Starting searches in {module_name}...")
        print(f"Total items to search: {len(search_list)}")
        
        successful = 0
        failed = 0
        
        try:
            # Navigate to the module first
            if module_name == "CRM":
                self.fromMainToCRM()
            elif module_name == "Contracts":
                self.fromMainToContracts()
            time.sleep(3)
            
            # Do all searches in that module
            for i, item in enumerate(search_list, 1):
                print(f"\n📋 [{i}/{len(search_list)}] Processing: {item}")
                
                try:
                    if module_name == "CRM":
                        self.CRMSearchPhonesinput(item)
                    elif module_name == "Contracts":
                        self.ContractsCT(item)
                    
                    successful += 1
                    print(f"   ✅ Success")
                    
                except Exception as e:
                    failed += 1
                    print(f"   ❌ Failed: {str(e)}")
                    # Continue with next item
                    continue
                
                # Update progress bar
                self.show_progress(i, len(search_list), f"{module_name} Searches")
                time.sleep(0.5)
            
            print(f"\n{'='*50}")
            print(f"✅ {module_name} searches completed!")
            print(f"   Successful: {successful}")
            print(f"   Failed: {failed}")
            print(f"{'='*50}")
            
        except Exception as e:
            print(f"\n❌ Failed to process {module_name} module: {str(e)}")
    
    def CRMSearchPhonesinput(self, phone_number): #Search phone in CRM(Only one phone)
        print(f"Searching for phone number: {phone_number}")

        search_input = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "input.o_searchview_input[type='text'][role='searchbox']"))
        )
        # Click the phone search option
        search_input.send_keys(phone_number)
        phone_search_option = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//li[contains(@class, 'o_menu_item')]//b[contains(text(), 'Phone/Mobile')]"))) # It shall fail when user has another language set
        phone_search_option.click()

    def quit_browser(self): #Close the browser(Optional function, not used in current flow)
        """Close the browser"""
        if self.driver:
            self.driver.quit()
            print("🔚 Browser closed")

    def ContractsCT(self, phone_number):
        print(f"Searching for CT: {phone_number}")
        
        search_input = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "input.o_searchview_input"))
        )
        search_input.clear()
        search_input.send_keys(phone_number)
        
        # Click by ID
        phone_search_option = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//li[contains(@class, 'o_menu_item')]//b[contains(text(), 'Cliente')]")))
        phone_search_option.click()


# Main Execution - Example usage
if __name__ == "__main__": 
    try:
        odoo_selenium = OdooAutomation()
        odoo_selenium.open_browser()  #Step 1: Open browser
        odoo_selenium.fill_login_form()  #Step 2: Fill login form
        
        # Now you can choose what to search and where:

        # Example 1: Search ID_LIST in Contracts
        # odoo_selenium.LoopAllSearches(ID_LIST, "Contracts")
       
        # Example 2: Search PHONE_LIST in CRM  
        odoo_selenium.LoopAllSearches(PHONE_LIST, "CRM")
       
        # Or do them both in sequence:
        
        print("\n" + "="*60)
        print("✅ All operations completed!")
        print("Browser will stay open. Press Ctrl+C in the terminal to close the script.")
        print("="*60)
        
        # Keep browser open
        while True:
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\n\n⚠️ Script interrupted by user (Ctrl+C)")
    except Exception as e:
        print(f"\n\n❌ Fatal error in main execution: {str(e)}")
        print("Stack trace:")
        traceback.print_exc()
    finally:
        print("\nScript ended.")