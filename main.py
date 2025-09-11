from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException, ElementClickInterceptedException
import time
import os

class Bot:
    def __init__(self):
        load_dotenv()
        self.follower = os.getenv("follow")
        self.username = os.getenv("email")
        self.password = os.getenv("password")

        self.chrome_options = webdriver.ChromeOptions()
        self.chrome_options.add_experimental_option("detach", True)
        load_dotenv()
        
        user_data_dir = os.path.join(os.getcwd(), "chrome_profile")
        self.chrome_options.add_argument(f"--user-data-dir={user_data_dir}")
        self.driver = webdriver.Chrome(options=self.chrome_options)

        url = "https://www.instagram.com"
        self.driver.get(url)
    
    def login(self):
        try:
            login_xpath = '//*[@id="mount_0_0_Wu"]/div/div/div[2]/div/div/div[1]/div[2]/div[1]/section/div/div/div[2]/div/div/div/div[1]/a'
            login_btn = WebDriverWait(self.driver,10).until(EC.element_to_be_clickable((By.XPATH,login_xpath)))
            login_btn.click()
        except:
            pass
        
        try:
            username_xpath= '//*[@id="loginForm"]/div[1]/div[1]/div/label/input'
            password_xpath = '//*[@id="loginForm"]/div[1]/div[2]/div/label/input'

            username_input = WebDriverWait(self.driver,20).until(EC.presence_of_element_located((By.CSS_SELECTOR,"input[name='username']")))
            password_input = WebDriverWait(self.driver,20).until(EC.presence_of_element_located((By.XPATH,password_xpath)))
            
            # print(username_input)

            username_input.send_keys(str(self.username))
            password_input.send_keys(str(self.password))
            password_input.send_keys(Keys.ENTER)
        except:
            pass
    

    def find_follower(self):
        try:
            self.driver.get("https://www.instagram.com/denn1su_")
            # time.sleep(5)
            # self.follower_count = self.driver.find_element(By.XPATH,'//*[@id="mount_0_0_kE"]/div/div/div[2]/div/div/div[1]/div[2]/div[1]/section/main/div/div/header/section[3]/ul/li[2]/div/a/span/span/span')
            followers = WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable((By.XPATH, "//a[contains(@href, '/followers/')]")))
            followers.click()
        except TimeoutException:
            print("Need time to cook")
    
    def scroll(self):
        time.sleep(5)
        scroll = self.driver.find_element(By.XPATH, "/html/body/div[5]/div[2]/div/div/div[1]/div/div[2]/div/div/div/div/div[2]/div/div/div[3]")
        for x in range(10):
            try:
                self.driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", scroll)
                time.sleep(2)
            except StaleElementReferenceException:
                print("meh")
            
    
    def follow(self):
        time.sleep(4)
        follow_btns = self.driver.find_elements(By.XPATH, "//button[.//div[text()='Follow']]")
        for btn in follow_btns:
            try:
                btn.click()
                time.sleep(2)
            except ElementClickInterceptedException:
                cancel_btn = self.driver.find_element(by=By.XPATH, value="//button[contains(text(), 'Cancel')]")
                cancel_btn.click()
                


dennis = Bot()
# dennis.login()
dennis.find_follower()
dennis.scroll()
dennis.follow()