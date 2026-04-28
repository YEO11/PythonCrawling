import os.path
import time
import urllib.request
import argparse

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
# from ultralytics import YOLO

parser = argparse.ArgumentParser(description="인공지능 이미지 크롤링")
parser.add_argument('keyword', type=str, help="검색할 단어")
parser.add_argument('limit', type=int, help="이미지 갯수")
parser.add_argument('path', type=str, help="저장할 경로")
parser.add_argument('name', type=str, help="이미지를 path/name.jpg 에 저장")
parser.add_argument('--weights', dest='weights', type=str, help="인공지능 모델 경로")
parser.add_argument('--conf', dest='conf', type=float, help="인공지능 사용시 저장할 이미지의 정확도")
parser.add_argument('--class-name', dest='class_name', type=str, help="이미지 구분시 사용될 모델의 클래스 이름")
args = parser.parse_args()

use_weights = False if args.weights == None else True

driver = webdriver.Chrome()
driver.get("https://www.google.com/imghp")
elem = driver.find_element_by_name("q")
elem.send_keys(args.keyword)
elem.send_keys(Keys.RETURN)

SCROLL_PAUSE_TIME = 1
last_height = driver.execute_script("return document.body.scrollHeight")
while True:
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(SCROLL_PAUSE_TIME)
    new_height = driver.execute_script("return document.body.scrollHeight")
    if new_height == last_height:
        try:
            driver.find_element_by_css_selector(".mye4qd").click()
        except:
            break
    last_height = new_height

images = driver.find_elements_by_css_selector(".rg_i.Q4LuWd")
count, order = 0, 0
for image in images:
    try:
        if os.path.isfile(os.path.join(args.path, args.name + str(order + 1) + ".jpg")):
            order += 1
            continue
        print(order)
        image.click()
        time.sleep(2)
        imgUrl = driver.find_element(By.CSS_SELECTOR, ".r48jcc.pT0Scc.iPVvYb").get_attribute("src")
        count += 1
        order += 1
        file = os.path.join(args.path, args.name + str(order) + ".jpg")
        urllib.request.urlretrieve(imgUrl, file)
        # if use_weights:
        #     detect = any(YOLO(args.weights).names[int(box.cls)] == args.class_name for box in YOLO(args.weights)(source=file, conf=args.conf)[0].boxes)
        #     if not detect:
        #         os.remove(file)
        #         count -= 1
        #         order -= 1
        if count >= args.limit:
            break
    except Exception as e:
        order -= 1
        print(e)

print(f"다운로드된 이미지 갯수: {count}")

driver.close()