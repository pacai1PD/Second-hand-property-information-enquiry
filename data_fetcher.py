import requests
import time
from bs4 import BeautifulSoup

#爬取
class DataFetcher:

    def fetch_house_info(self,city):
        capital_cities_tuples = [
            ("北京", "bj"),("上海", "sh"),("天津", "tj"),("重庆", "cq"),
            ("哈尔滨", "hrb"),("长春", "cc"),("沈阳", "sy"),("呼和浩特", "hhht"),
            ("石家庄", "sjz"),("乌鲁木齐", "wlmq"),("兰州", "lz"),("银川", "yc"),
            ("西安", "xa"),("郑州", "zz"), ("济南", "jn"),("太原", "ty"),("合肥", "hf"),
            ("南京", "nj"),("杭州", "hz"),("福州", "fz"), ("南昌", "nc"),("长沙", "cs"),
            ("武汉", "wh"),("广州", "gz"),("成都", "cd"),("贵阳", "gy"),("昆明", "km"),
            ("南宁", "nn"),("海口", "hk")
        ]
        abbreviation = None
        for city_tuple in capital_cities_tuples:
            if city_tuple[0] == city:
                abbreviation = city_tuple[1]
                break
        if abbreviation is None:
            raise ValueError(f"暂无{city} 的房屋信息。")

        url = f"https://{abbreviation}.lianjia.com/ershoufang/"
        try:
            headers = {
                'user-agent':
                    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36 Edg/130.0.0.0'
            }
            data = requests.get(url, headers=headers)
            return data.text

        except requests.RequestException as e:
            print(f"API 请求失败: {e}")
            raise

        finally:
            # 访问频率控制
            time.sleep(1)

    def get_data(self,data,city):
        soup = BeautifulSoup(data, 'html.parser')
        items = soup.find_all('li', class_='clear LOGVIEWDATA LOGCLICKDATA')
        house_info_list = []
        try:
            for item in items:
                house_info = {
                    'city':city,
                    'title': item.find('div', class_='title').find('a').get_text(strip=True),
                    'location': item.find('div', class_='positionInfo').get_text(strip=True, separator=' '),
                    'house_info': item.find('div', class_='houseInfo').get_text(strip=True, separator=' | '),
                    'total_price': item.find('div', class_='totalPrice').find('span').get_text(strip=True) + '万',
                    'unit_price': item.find('div', class_='unitPrice').find('span').get_text(strip=True)
                }

                house_info_list.append(house_info)

            return house_info_list

        except Exception as e:
            print(f"解析失败: {e}")
            raise





