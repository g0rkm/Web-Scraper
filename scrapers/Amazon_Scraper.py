from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
import time,random


def get_amazon_data(keyword):
    urunListesi=[]

    driver=webdriver.Chrome()
    search_url=f"https://www.amazon.com.tr/s?k={keyword}"
    driver.get(search_url)
    time.sleep(random.randint(2, 4))
    WebDriverWait(driver,10).until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR,".sg-col-4-of-4.sg-col-4-of-24.sg-col-4-of-12.s-result-item.s-asin.sg-col-4-of-16.sg-col.s-widget-spacing-small.sg-col-4-of-8.sg-col-4-of-20")))
    productList=driver.find_elements(By.CSS_SELECTOR,".sg-col-4-of-4.sg-col-4-of-24.sg-col-4-of-12.s-result-item.s-asin.sg-col-4-of-16.sg-col.s-widget-spacing-small.sg-col-4-of-8.sg-col-4-of-20")
    for urun in productList:
        try:
            ad=urun.find_element(By.CSS_SELECTOR,".a-size-base-plus.a-spacing-none.a-color-base.a-text-normal").text
            ad = ad.replace("\n", "").strip()
            fiyat=urun.find_element(By.CLASS_NAME,"a-price").text
            fiyat = fiyat.replace("\n", "").strip()
            fiyat = fiyat.replace("TL", " TL")
            urunDict = {"Site": "amazon.com", "Ad": ad, "Fiyat": fiyat}
            urunListesi.append(urunDict)
        except:
            continue

        if len(urunListesi) >= 10:
            break

    return urunListesi
