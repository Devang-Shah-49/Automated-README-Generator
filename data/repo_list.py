from selenium import webdriver
from selenium.webdriver.common.by import By
import csv

browser = webdriver.Chrome()

website_url = "https://hackernoon.com/githubs-top-100-most-valuable-repositories-out-of-96-million-bb48caa9eb0b"
browser.get(website_url)

githubLinks = []
for i in range(1, 101): 
    xpath = f'//*[@id="__next"]/div/main/div/div[6]/div/ol/li[{i}]/p[4]/a[1]'
    
    element = browser.find_element(By.XPATH, xpath)
    githubLink = element.text
    githubLinks.append(githubLink)

browser.quit()

print(githubLinks)
print(type(githubLinks))


filename = 'githubRepoLinks.csv'
columns = ['Repo']

with open(filename, 'w', newline='') as csvfile:
    csvwriter = csv.writer(csvfile)
    csvwriter.writerow(columns)
    for item in githubLinks:
        csvwriter.writerow([item])

print(f"CSV file '{filename}' has been created successfully!")
