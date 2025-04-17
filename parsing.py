from pyrogram import Client
from selenium.webdriver.common.by import By
from selenium import webdriver
import os
import asyncio
import aiohttp
from dotenv import load_dotenv
import winloop


asyncio.set_event_loop_policy(winloop.EventLoopPolicy())

load_dotenv()

api_id = os.getenv('api_id')
api_hash = os.getenv('api_hash')

app = Client("my_session", api_id=api_id, api_hash=api_hash)

links_list = [
    "https://habr.com/ru/flows/develop/posts/",
    "https://tproger.ru/",
    "https://3dnews.ru/",
    "https://razrabotchik.ru/"
]

tgk_list = ["json_tg", "Java_Iibrary", "python_tg", "codecamp"]


async def download_image(img_url):
    async with aiohttp.ClientSession() as session:
        async with session.get(img_url) as response:
            if response.status == 200:
                file_name = os.path.join("images", img_url.split("/")[-1])
                os.makedirs("images", exist_ok=True)
                with open(file_name, "wb") as file:
                    file.write(await response.read())
                print(f"Изображение успешно сохранено: {file_name}")
            else:
                print(f"Ошибка при скачивании изображения: {response.status}")


async def pars_habr(index):
    def selenium_task():
        with webdriver.Chrome() as browser:
            browser.get(links_list[index])

            posts = browser.find_elements(By.CLASS_NAME, "tm-post-snippet__content")
            results = []

            for div in posts[:5]:
                try:
                    all_p = div.find_elements(By.TAG_NAME, 'p')
                    text_paragraph = ''
                    post_name = all_p[0].text if all_p else "Нет заголовка"
                    for p in all_p[1:]:
                        text_paragraph += p.text
                        text_paragraph += "\n"

                    figure = div.find_element(By.CLASS_NAME, "full-width")
                    img_tag = figure.find_element(By.TAG_NAME, "img")
                    img_url = img_tag.get_attribute("src")

                    results.append((post_name, text_paragraph, img_url))
                except Exception as e:
                    print(f"Ошибка при обработке поста: {e}")

            return results

    posts_data = await asyncio.to_thread(selenium_task)
    for post_name, text_paragraph, img_url in posts_data:
        print(f"Заголовок поста: {post_name}")
        print(f"Текст параграфа: {text_paragraph}")
        print(f"URL изображения: {img_url}")
        await download_image(img_url)


async def main():
    await pars_habr(0)


if __name__ == "__main__":
    asyncio.run(main())