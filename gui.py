import logging
import tkinter as tk
from tkinter import messagebox
from data_fetcher import DataFetcher
from database import Database

logging.basicConfig(filename='estate_log.txt', level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s')

class GUI:
    def __init__(self, root):

        self.root = root
        self.root.title("省会城市二手房信息")
        self.data_fetcher = DataFetcher()
        self.database = Database()
        self.create_widgets()

    def create_widgets(self):

        self.city_entry = tk.Entry(self.root, width=50)
        self.city_entry.grid(row=0, column=0, padx=20, pady=20)
        self.fetch_button = tk.Button(self.root, text="获取房屋信息", command=self.fetch_house_info)
        self.fetch_button.grid(row=1, column=0, pady=30)
        self.info_label = tk.Label(self.root, text="", wraplength=80, justify='left')
        self.info_label.grid(row=2, column=0, pady=30)
        self.refresh_button = tk.Button(self.root, text="刷新页面", command=self.refresh_page)
        self.refresh_button.grid(row=3, column=0, pady=30)

    def fetch_house_info(self):

        city = self.city_entry.get()

        capital_cities = {
            "北京", "上海", "天津", "重庆", "哈尔滨", "长春", "沈阳", "呼和浩特", "石家庄", "乌鲁木齐",
            "拉萨", "西宁", "兰州", "银川", "西安", "郑州", "济南", "太原", "合肥", "南京", "杭州",
            "福州", "南昌", "长沙", "武汉", "广州", "成都", "贵阳", "昆明", "南宁", "海口"
        }
        if city not in capital_cities:
            messagebox.showerror("输入错误", "请输入省会城市名称")
            return

        try:
            html = self.data_fetcher.fetch_house_info(city)
            house_info = self.data_fetcher.get_data(html,city)
            self.database.store_house_info(house_info)
            self.info_label.config(text=f"成功获取 {city} 的房屋信息并存储到数据库！")

        except Exception as e:
            messagebox.showerror("错误", f"获取房屋信息失败: {e}")

    def refresh_page(self):

        for widget in self.root.winfo_children():
            widget.grid_forget()  # 隐藏所有控件

        self.build_initial_ui()
        self.info_label.config(text="页面已刷新！")

    def build_initial_ui(self):

        self.city_var = tk.StringVar()
        self.location_var = tk.StringVar()
        self.house_type_var = tk.StringVar()

        tk.Label(self.root, text="城市:").grid(row=0, column=0)
        tk.Entry(self.root, textvariable=self.city_var).grid(row=0, column=1)
        tk.Label(self.root, text="地点:").grid(row=1, column=0)
        tk.Entry(self.root, textvariable=self.location_var).grid(row=1, column=1)
        tk.Label(self.root, text="户型:").grid(row=2, column=0)
        tk.Entry(self.root, textvariable=self.house_type_var).grid(row=2, column=1)

        tk.Button(self.root, text="查询", command=self.query_houses).grid(row=3, column=0, columnspan=2)

        self.result_text = tk.Text(self.root, height=10, width=50)
        self.result_text.grid(row=4, column=0, columnspan=2)

    def query_houses(self):

        city = self.city_var.get()
        location = self.location_var.get()
        house_type = self.house_type_var.get()

        logging.info(f"Querying houses with filters: city={city}, location={location}, house_type={house_type}")
        houses = self.database.query_houses(city, location, house_type)

        if houses:
            self.result_text.delete(1.0, tk.END)
            for i, house in enumerate(houses):
                self.result_text.insert(tk.END, f"{i + 1}. {house}\n")
            logging.info(f"Displayed {len(houses)} houses in the result area.")

        else:
            messagebox.showinfo("查询结果", "没有找到符合条件的房源。")
            logging.info("No houses found with the given filters.")
