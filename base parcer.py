import sys
from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup


def parse_from_url(url, tag='a', attr='href'):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        response.encoding = response.apparent_encoding
    except requests.exceptions.RequestException as e:
        print(f"Ошибка при загрузке страницы: {e}")
        return []

    soup = BeautifulSoup(response.text, 'html.parser')
    results = []

    if attr:
        elements = soup.find_all(tag)
        for elem in elements:
            value = elem.get(attr)
            if value:
                if tag == 'a' and attr == 'href' and not value.startswith(('http://', 'https://', '//')):
                    value = urljoin(url, value)
                results.append(value)
    else:
        elements = soup.find_all(tag)
        results = [elem.get_text(strip=True) for elem in elements if elem.get_text(strip=True)]

    return results


def main():
    print("Парсинг ссылок с сайта")
    url = "https://ru.wikipedia.org/wiki/Python"
    links = parse_from_url(url, tag='a', attr='href')
    print(f"Найдено ссылок: {len(links)}")
    for i, link in enumerate(links[:10], 1):
        print(f"{i}. {link}")

    print("\nПарсинг заголовков ")
    headers = parse_from_url(url, tag='h2', attr=None)
    for i, h in enumerate(headers, 1):
        print(f"{i}. {h}")


if __name__ == "__main__":
    main()