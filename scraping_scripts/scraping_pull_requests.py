from selenium import webdriver
from selenium.webdriver.common.by import By
import re
import pandas as pd

driver = webdriver.Chrome()

new_url = 'https://github.com/facebook/react/pulls'
list_of_pulls = []
total_pulls = 0
dataDf = pd.DataFrame()

def get_pulls_helper_func(url):
    global total_pulls
    url = str(url)

    driver.get(url)
    pulls = driver.find_elements(By.XPATH, "//a[@class='Link--primary v-align-middle no-underline h4 js-navigation-open markdown-title']")
    total_pulls += len(pulls)
    
    for issue in pulls:
        list_of_pulls.append(issue.text)
    
    next_btn = driver.find_elements(By.CLASS_NAME,'next_page') 
    
    return next_btn[0].get_attribute('href')


while(new_url!=None):
    new_url=get_pulls_helper_func(new_url)

print(total_pulls)
driver.close()

dataDf["pulls"] = list_of_pulls
dataDf.to_csv(r'react_pulls.csv', index=False) 
