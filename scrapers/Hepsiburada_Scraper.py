from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
import time,random

def get_hepsiburada_data(keyword):
    urunListesi=[]

    driver=webdriver.Chrome()
    search_url=f"https://www.hepsiburada.com/ara?q={keyword}"
    driver.get(search_url)
    time.sleep(random.randint(2,4))
    WebDriverWait(driver,10).until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR,"li.productListContent-zAP0Y5msy8OHn5z7T_K_")))
    productList=driver.find_elements(By.CSS_SELECTOR,"li.productListContent-zAP0Y5msy8OHn5z7T_K_")

    for urun in productList:
        try:
            ad = urun.find_element(By.CLASS_NAME, "title-module_titleText__8FlNQ").text
            ad = ad.replace("\n", "").strip()
            fiyat = urun.find_element(By.CLASS_NAME, "price-module_finalPrice__LtjvY").text
            fiyat = fiyat.replace("\n", "").strip()
            urunDict = {"Site":"hepsiburada.com","Ad": ad, "Fiyat": fiyat}
            urunListesi.append(urunDict)
        except:
            continue

        if len(urunListesi) >= 10:
            break
    return urunListesi
