from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException


def _create_headless_driver():
	options = Options()
	options.add_argument("--headless=new")
	options.add_argument("--disable-gpu")
	options.add_argument("--no-sandbox")
	options.add_argument("--disable-dev-shm-usage")
	options.add_argument("--window-size=1920,1080")
	options.add_argument("--lang=tr-TR")
	options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36")
	options.add_experimental_option("excludeSwitches", ["enable-automation", "enable-logging"])
	options.add_experimental_option("useAutomationExtension", False)
	prefs = {
		"profile.managed_default_content_settings.images": 2,
		"profile.default_content_setting_values.notifications": 2,
	}
	options.add_experimental_option("prefs", prefs)
	options.page_load_strategy = 'eager'
	driver = webdriver.Chrome(options=options)
	driver.set_page_load_timeout(25)
	return driver


def _accept_cookies_if_present(driver):
	try:
		buttons = driver.find_elements(By.ID, "onetrust-accept-btn-handler")
		if buttons:
			buttons[0].click()
	except:
		pass


def _wait_and_collect_products(driver):
	try:
		WebDriverWait(driver, 10).until(lambda d: d.execute_script("return document.readyState") in ("interactive", "complete"))
	except TimeoutException:
		pass
	_accept_cookies_if_present(driver)
	selectors = [".p-card-wrppr"]
	for sel in selectors:
		elems = driver.find_elements(By.CSS_SELECTOR, sel)
		if elems:
			return elems
	for _ in range(3):
		driver.execute_script("window.scrollBy(0, Math.floor(document.body.scrollHeight*0.7));")
		for sel in selectors:
			try:
				WebDriverWait(driver, 3).until(lambda d: len(d.find_elements(By.CSS_SELECTOR, sel)) > 0)
				elems = driver.find_elements(By.CSS_SELECTOR, sel)
				if elems:
					return elems
			except TimeoutException:
				continue
	return []

fiyat_secenekleri = [
    ".price-item.lowest-price-discounted",
    ".price-item.basket-price-original",
    ".price-information"
]

def get_trendyol_data(keyword):
	urunListesi=[]

	driver=_create_headless_driver()
	try:
		search_url=f"https://www.trendyol.com/sr?q={keyword}"
		driver.get(search_url)
		productList=_wait_and_collect_products(driver)

		for urun in productList:
			try:
				ad=urun.find_element(By.CLASS_NAME, "prdct-desc-cntnr-ttl-w").text
				ad = ad.replace("\n", "").strip()
				for secenek in fiyat_secenekleri:
					try:
						fiyat = urun.find_element(By.CSS_SELECTOR, secenek).text
						fiyat = fiyat.replace("\n", "").strip()
						if fiyat:
							break
					except:
						continue
				urunDict={"Site":"trendyol.com","Ad":ad,"Fiyat":fiyat}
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

