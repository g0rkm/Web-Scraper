from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
import time,random

def get_trendyol_data(keyword):
    urunListesi=[]

    driver=webdriver.Chrome()
    search_url=f"https://www.trendyol.com/sr?q={keyword}"
    driver.get(search_url)
    time.sleep(random.randint(2, 4))
    WebDriverWait(driver,10).until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, ".p-card-wrppr")))
    productList=driver.find_elements(By.CSS_SELECTOR,".p-card-wrppr")

    for urun in productList:
        try:
            ad=urun.find_element(By.CLASS_NAME,"prdct-desc-cntnr-ttl-w").text
            ad = ad.replace("\n", "").strip()
            try:
                fiyat=urun.find_element(By.CSS_SELECTOR, ".price-item.lowest-price-discounted").text
                fiyat = fiyat.replace("\n", "").strip()
            except:
                fiyat=urun.find_element(By.CLASS_NAME,"price-information").text
                fiyat = fiyat.replace("\n", "").strip()
            urunDict={"Site":"trendyol.com","Ad":ad,"Fiyat":fiyat}
            urunListesi.append(urunDict)
        except:
            continue

        if len(urunListesi) >= 10:
            break
    return urunListesi