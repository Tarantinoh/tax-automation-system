from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time
import logging

logger = logging.getLogger(__name__)

class BrowserAutomation:
    """Handles browser automation for tax portal filing"""
    
    def __init__(self, portal_url, username, password, field_ids):
        self.portal_url = portal_url
        self.username = username
        self.password = password
        self.field_ids = field_ids
        self.driver = None
        self.wait = None
    
    def start_browser(self):
        """Initialize browser"""
        logger.info("🚀 Starting browser...")
        self.driver = webdriver.Chrome(service=Service(WebDriverManager().install()))
        self.driver.maximize_window()
        self.wait = WebDriverWait(self.driver, 10)
        self.driver.get(self.portal_url)
        time.sleep(2)
        return True
    
    def login(self):
        """Login to the portal"""
        logger.info("🔐 Logging in...")
        try:
            self.wait.until(EC.presence_of_element_located((By.ID, "username"))).send_keys(self.username)
            self.driver.find_element(By.ID, "password").send_keys(self.password)
            self.driver.find_element(By.ID, "login-btn").click()
            time.sleep(3)
            logger.info("✅ Login successful")
            return True
        except Exception as e:
            logger.error(f"❌ Login failed: {e}")
            return False
    
    def submit_filings(self, df):
        """Submit tax filings from DataFrame"""
        
        logger.info(f"📝 Submitting {len(df)} filings...")
        success = 0
        failed = 0
        
        for index, row in df.iterrows():
            try:
                # Fill TIN
                tin_field = self.wait.until(EC.presence_of_element_located((By.ID, self.field_ids['tin'])))
                tin_field.clear()
                tin_field.send_keys(row['TIN'])
                
                # Fill VAT Amount
                amount_field = self.driver.find_element(By.ID, self.field_ids['vat_amount'])
                amount_field.clear()
                amount_field.send_keys(str(row['VAT_Amount']))
                
                # Fill Period
                period_field = self.driver.find_element(By.ID, self.field_ids['period'])
                period_field.clear()
                period_field.send_keys(row['Period'])
                
                # Select NTRS Code
                dropdown = Select(self.driver.find_element(By.ID, self.field_ids['ntrs_code']))
                dropdown.select_by_visible_text("VAT-001")  # Adjust as needed
                
                # Submit
                self.driver.find_element(By.ID, self.field_ids['submit_btn']).click()
                time.sleep(2)
                
                # Check success
                if "Success" in self.driver.page_source:
                    success += 1
                    logger.info(f"✅ {index+1}/{len(df)}: {row['Company']}")
                else:
                    failed += 1
                    logger.warning(f"⚠️ {index+1}/{len(df)}: {row['Company']} - Status unknown")
                
                # New entry
                self.driver.find_element(By.ID, self.field_ids['new_entry_btn']).click()
                time.sleep(1)
                
            except Exception as e:
                failed += 1
                logger.error(f"❌ {index+1}/{len(df)}: {row['Company']} - {e}")
        
        logger.info(f"✅ Success: {success} | ❌ Failed: {failed}")
        return success, failed
    
    def close(self):
        """Close browser"""
        if self.driver:
            self.driver.quit()
            logger.info("🔚 Browser closed")