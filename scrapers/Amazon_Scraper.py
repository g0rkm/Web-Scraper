from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.chrome.options import Options


def _create_headless_driver():
	options = Options()
	options.add_argument("--headless=new")
	options.add_argument("--disable-gpu")
	options.add_argument("--window-size=1920,1080")
	options.add_experimental_option("excludeSwitches", ["enable-automation", "enable-logging"])
	options.add_experimental_option("useAutomationExtension", False)
	prefs = {
		"profile.managed_default_content_settings.images": 2,
		"profile.default_content_setting_values.notifications": 2,
	}
	options.add_experimental_option("prefs", prefs)
	driver = webdriver.Chrome(options=options)
	driver.set_page_load_timeout(15)
	return driver


def get_amazon_data(keyword):
	urunListesi=[]

	driver=_create_headless_driver()
	try:
		search_url=f"https://www.amazon.com.tr/s?k={keyword}"
		driver.get(search_url)
		WebDriverWait(driver,15).until(expected_conditions.presence_of_all_elements_located((By.CSS_SELECTOR, ".sg-col-4-of-4.sg-col-4-of-24.sg-col-4-of-12.s-result-item.s-asin.sg-col-4-of-16.sg-col.s-widget-spacing-small.sg-col-4-of-8.sg-col-4-of-20")))
		productList=driver.find_elements(By.CSS_SELECTOR, ".sg-col-4-of-4.sg-col-4-of-24.sg-col-4-of-12.s-result-item.s-asin.sg-col-4-of-16.sg-col.s-widget-spacing-small.sg-col-4-of-8.sg-col-4-of-20")
		for urun in productList:
			try:
				ad=urun.find_element(By.CSS_SELECTOR, ".a-size-base-plus.a-spacing-none.a-color-base.a-text-normal").text
				ad = ad.replace("\n", "").strip()
				fiyat=urun.find_element(By.CLASS_NAME, "a-price").text
				fiyat = fiyat.replace("\n", "").strip()
				fiyat = fiyat.replace("TL", " TL")
				urunDict = {"Site": "amazon.com", "Ad": ad, "Fiyat": fiyat}
				urunListesi.append(urunDict)
			except:
				continue

			if len(urunListesi) >= 10:
				break

		return urunListesi
	finally:
		try:
			driver.quit()
		except:
			pass
