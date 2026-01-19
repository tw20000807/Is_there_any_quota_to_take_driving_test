from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select   
from bs4 import BeautifulSoup
import time
import pygame
from datetime import datetime

options = webdriver.ChromeOptions()
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

def warm() :
    pygame.mixer.init()
    pygame.mixer.music.load("rick.mp3")
    pygame.mixer.music.play()
    time.sleep(10)

while(True) :
    try :
        target_url = "https://www.mvdis.gov.tw/m3-emv-trn/exm/locations#gsc.tab=0"
        driver.get(target_url)

        ty = Select(driver.find_element(By.ID, 'licenseTypeCode')) 
        ty.select_by_index(1)

        ti = driver.find_element(By.ID, 'expectExamDateStr')
        ti.clear()
        ti.send_keys('1150127')
        driver.find_element(By.CSS_SELECTOR, "a[data-date='27']").click()

        wh1 = Select(driver.find_element(By.ID, 'dmvNoLv1'))
        wh1.select_by_index(5)

        wh2 = Select(driver.find_element(By.ID, 'dmvNo'))
        wh2.select_by_index(5)

        driver.find_element(By.PARTIAL_LINK_TEXT, "Search").click()
        driver.find_element(By.PARTIAL_LINK_TEXT, "選擇場次繼續報名").click()
        html = driver.page_source
        soup = BeautifulSoup(html, "html.parser")

        cur = soup.find(class_ = "tb_list_std gap_b2 gap_t")
        cur = cur.find("tbody")
        for i in cur.find_all("tr") :
            t = i.find_all("td")[2].text.strip()
            if t != "額滿" :
                warm()
        now = datetime.now()
        with open("log.txt", "a") as f:
            f.write(str(now) + " : all full\n")
        time.sleep(30)
    except Exception as e:
        print("error:", e)
        warm()
        continue

