from selenium import webdriver
from selenium.webdriver.common.by import By
import re
import pandas as pd

driver = webdriver.Chrome()

new_url = 'https://github.com/facebook/react/issues'
list_of_issues = []
total_issues = 0
dataDf = pd.DataFrame()

def get_issues_helper_func(url):
    global total_issues
    url = str(url)

    driver.get(url)
    issues = driver.find_elements(By.CLASS_NAME,'markdown-title')
    total_issues += len(issues)
    
    for issue in issues:
        list_of_issues.append(issue.text)
    
    next_btn = driver.find_elements(By.CLASS_NAME,'next_page') 
    
    return next_btn[0].get_attribute('href')


while(new_url!=None):
    new_url=get_issues_helper_func(new_url)

print(total_issues)
driver.close()

dataDf["issues"] = list_of_issues
dataDf.to_csv(r'react_issues.csv', index=False) 
