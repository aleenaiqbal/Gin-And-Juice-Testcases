import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import Select



options = Options()



ViewAllProductXpath = '/html/body/div[2]/section/section/a'
Product1Xpath = '/html/body/div[2]/section/div/section[3]/a[1]/span[2]'
Stock= '//*[@id="stockCheckForm"]/select'
Quantity = '//*[@id="addToCartForm"]/select'
CheckStockbtn = '//*[@id="stockCheckForm"]/button'
AddToCartBtn = '//*[@id="addToCartForm"]/button'
ViewCartBtn = '/html/body/div[2]/section/div/section/div[2]/span[5]/a'
Description = '/html/body/div[2]/section/div/section/div[2]/span[2]/p[1]'
Description2 = '/html/body/div[2]/section/div/section/div[2]/span[2]/p[2]'
Place_Order = '/html/body/div[2]/section/div/div/div[2]/div/form[2]/button'
Username = '/html/body/div/section/div/section/form/input[3]'
btnLogin = '/html/body/div/section/div/section/form/button'
password = '/html/body/div/section/div/section/form/input[4]'

QtyCheckout ='/html/body/div[2]/section/div/div/div[1]/div/span[2]/span[3]/form/select'

P1Price = '/html/body/div[2]/section/div/section/div[2]/span[1]/span'

options.add_argument('--guest')
driver=webdriver.Chrome(options=options)

driver.get("https://ginandjuice.shop/")
driver.maximize_window()
#implicit wait
driver.implicitly_wait(60)


driver.find_element(By.XPATH, ViewAllProductXpath).click()

driver.find_element(By.XPATH, Product1Xpath).click()
driver.execute_script("window.scrollTo(0, 400);")

driver.find_element(By.XPATH, CheckStockbtn).click()

driver.execute_script("window.scrollTo(0, 500);")
time.sleep(2)
st1 = driver.find_element(By.XPATH, '//span[@id="stockCheckResult"]').text

st1 = st1.replace("units","")
time.sleep(1)
print(st1)

d1 = "Originally a limited edition prototype, but back by popular demand, and now premixed with premium fruit juice, Pineapple Edition Gin is sure to rock your world. What doesn't taste better with a little pineapple added? Pizza? We'll let you fight that one out for yourselves. We think the gin is pretty good though."


desCheck = driver.find_element(By.XPATH, Description).text
print(desCheck)
assert desCheck == d1

time.sleep(1)

d2 = "250ML | 12 PACK | 8% ABV"


des2Check = driver.find_element(By.XPATH, Description2).text
assert des2Check == d2
time.sleep(1)

driver.find_element(By.XPATH, AddToCartBtn).click()
time.sleep(1)

driver.find_element(By.XPATH, ViewCartBtn).click()
time.sleep(1)

price1 = driver.find_element(By.XPATH, '/html/body/div[2]/section/div/div/div[1]/div/span[2]/span[2]').text
newp1 = float(price1.replace("$",""))
print(type(newp1))   # <class 'float'>
print(newp1)


item_total_price = driver.find_element(By.XPATH,'/html/body/div[2]/section/div/div/div[2]/div/strong').text
print(item_total_price)
time.sleep(2)
ui_total = float(item_total_price.replace("$",""))
print(ui_total)

if newp1 ==ui_total:
    print("PASSED")

else:
    print("FAILED")


#increase Quantity
qtydropdown = driver.find_element(By.XPATH, QtyCheckout)
selectQTY = Select(qtydropdown)

selectQTY.select_by_index(3)  # select quantity = 4


time.sleep(2)

item_total_p = driver.find_element(By.XPATH,'/html/body/div[2]/section/div/div/div[2]/div/strong').text
print("UI Total Text:", item_total_p)
time.sleep(1)

# Remove $ and convert to float
ui_total_p = float(item_total_p.replace("$", "").strip())
print("UI Total:", ui_total_p)

# Calculate expected total
AddValue = round(newp1 * 4, 2)
print("TOTAL PRODUCT * 4: ", AddValue)

# Compare
if AddValue == ui_total_p:
    print("PASSED")
else:
    print("FAILED")



#increase Quantity
qtydropdown2 = driver.find_element(By.XPATH, QtyCheckout)
selectQTY2 = Select(qtydropdown2)

selectQTY2.select_by_index(5)  # select quantity = 6


time.sleep(2)

item_total_p2 = driver.find_element(By.XPATH,'/html/body/div[2]/section/div/div/div[2]/div/strong').text
print("UI Total Text:", item_total_p2)
time.sleep(1)

# Remove $ and convert to float
ui_total_p2 = float(item_total_p2.replace("$", "").strip())
print("UI Total:", ui_total_p2)

# Calculate expected total
AddValue2 = round(newp1 * 6, 2)
print("TOTAL PRODUCT * 6: ", AddValue2)

# Compare
if AddValue2 == ui_total_p2:
    print("PASSED")
else:
    print("FAILED")

driver.find_element(By.XPATH, Place_Order).click()
time.sleep(2)

driver.find_element(By.XPATH, Username).send_keys("carlos")
time.sleep(1)
driver.find_element(By.XPATH,btnLogin).click()
time.sleep(2)

driver.find_element(By.XPATH,password).send_keys("hunter2")
time.sleep(1)
driver.find_element(By.XPATH,btnLogin).click()
time.sleep(1)


