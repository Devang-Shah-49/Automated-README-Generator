from selenium import webdriver
import pandas as pd
from selenium.webdriver.common.by import By

commit_list= []

new_url='https://github.com/facebook/react/commits/main'
# new_url='https://github.com/facebook/react-native/commits/main'
# new_url='https://github.com/angular/angular/commits/main'

driver = webdriver.Chrome()

list_of_commits=[]
total_commits=0
page_number=0
dataDf = pd.DataFrame()

def get_commits_helper_func(url):
    global total_commits
    global page_number
    url=url

    driver.get(url)
    
    button = driver.find_elements(By.CLASS_NAME,'ellipsis-expander')
    for btn in button:
        # if btn.exists():
            btn.click()
        # else:
            # pass

    commits = driver.find_elements(By.CLASS_NAME,'ws-pre-wrap')
    page_number+=1
    total_commits+=len(commits)
    print(page_number, total_commits)

    for commit in commits:
        # if commit.exists():
            list_of_commits.append(commit.text)
        # else:
            # pass
 
    all_btn=driver.find_elements(By.CLASS_NAME,'BtnGroup-item')
    for btn in all_btn:
        if btn.text=='Older':
            older_btn_link=btn.get_attribute('href')
    return older_btn_link 



while(new_url!=None):
# for i in range(1):
    new_url=get_commits_helper_func(new_url)
    
print(len(list_of_commits)) 
print(list_of_commits)       
driver.close()    


dataDf["commits"] = list_of_commits
dataDf.to_csv(r'react_commits.csv', index=False) 
