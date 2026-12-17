from time import sleep
import random
from bs4 import BeautifulSoup
import json

#selenium потому что сайт прогружает карточки через JavaScript
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver

url = "https://edadeal.ru/sankt-peterburg/offers"
driver = webdriver.Edge()
stores = {}

try:
    driver.get(url)
    #WebDriverWait ждет появление карточек
    WebDriverWait(driver, 25).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "article.b-slider__option")))
    
    soup = BeautifulSoup(driver.page_source, "lxml")

    cards = soup.find_all("article", class_="b-slider__option") #все карточки магазинов
    #print(len(cards))
    for card in cards: 
        link = card.find("a").get("href")
        name = card.find("a").get("aria-label").split("магазина ")[-1]
        stores[name]= {"url": link, "actions": []} 
        #в action будут складываться акции каждого магазина
    with open("data/promos.json", "w", encoding="utf-8") as file:
        json.dump(stores, file, ensure_ascii=False, indent=4)
finally:
    driver.quit()