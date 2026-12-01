#sendkey = 'SCT470480TMDyGqUYdWELKy4Y2TFH8HtfN'
from DrissionPage import ChromiumPage
import time
from serverchan_sdk import sc_send
page = ChromiumPage()
jd_url = 'https://item.jd.com/100359969926.html'
page.get('https://item.jd.com/100359969926.html')
time.sleep(1)
title = page.ele('.sku-title-name').text
price = page.ele('.product-price--value').text
# print(title)
print(price)
if float(price) < 4800:
    print('价格已低于4500！！！')
    sc_send('SCT470480TMDyGqUYdWELKy4Y2TFH8HtfN',
            f'{title}已经降价！！！',
            f'点击去购买:{jd_url}')
else:
    print('还处于承受范围之外\n再观望一会吧~')












































