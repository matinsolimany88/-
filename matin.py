import csv
from bs4 import BeautifulSoup
import requests

sit = "https://www.technolife.com/product/list/69_70_77/%DA%AF%D9%88%D8%B4%DB%8C-%D9%85%D9%88%D8%A8%D8%A7%DB%8C%D9%84-%D8%B3%D8%A7%D9%85%D8%B3%D9%88%D9%86%DA%AF-samsung"

response = requests.get(sit).content
soup = BeautifulSoup(response, 'lxml')

mobile = soup.find_all('h2', class_="yekanbakh-en line-clamp-3 h-[75px] overflow-hidden text-sm font-medium leading-6.5 -tracking-0.5 text-gray-800")

phone_names = [item.text.strip() for item in mobile]

with open('phones.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['name'])
    for name in phone_names:
        writer.writerow([name])

print("phones.csv")
