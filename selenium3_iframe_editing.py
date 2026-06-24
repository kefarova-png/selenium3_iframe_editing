#  Импортируем необходимые библиотеки и модули
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.common.exceptions import NoSuchElementException, NoSuchFrameException


class DummyElement:
    def send_keys(self, keys):
        pass  # ничего не делаем
    def text():
        return ''  # возвращаем пустую строку


#  Chrome. Создаём переменную для опций браузера
options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)
driver = webdriver. Chrome (
    options=options,
    service=ChromeService(ChromeDriverManager().install())
)

#  Открываем вебдрайвером ссылку
base_url = 'https://www.lambdatest.com/selenium-playground/iframe-demo/'
driver.get(base_url)
driver.set_window_size(1080, 1080)
time.sleep(20)  #  Время для загрузки страницы
print('Спасибо за ожидание')

#  Находим (если оно есть) и жмём всплывшее [Allow all], чтобы не мешало(сь)
try:
    allow_all_button = driver.find_element(
        By.XPATH,
        "//button[@id='CybotCookiebotDialogBodyLevelButtonLevelOptinAllowAll']"
    )
    allow_all_button.click()
    print('Кнопка [Allow all] нажата')
except NoSuchElementException:
    print('Кнопка [Allow all] не отобразилась')

#  Найдем поле iFrame и перейдем в него, а затем найдем поле ввода текста
try:
    iframe = driver.find_element(By.XPATH, "//iframe[@id='iFrame1']")
    driver.switch_to.frame(iframe)
    time.sleep(1)
    input_pole = driver.find_element(By.XPATH, "//div[@id='__next']/div/div/div[2]")
    print('Поле ввода найдено')
except NoSuchElementException:
    input_pole = DummyElement()
    print('Поле ввода НЕ найдено. Возможно, тестовая страница загружена НЕполностью')

#  Выделим и удалим старый текст
input_pole.send_keys(Keys.CONTROL + 'a')
time.sleep(1)
input_pole.send_keys(Keys.DELETE)

#  Вставим новый текст
initial_new_text = 'New text (bold-italic-underline)'
print(f"Текст для ввода\t\t'{initial_new_text}'")
input_pole.send_keys(initial_new_text)
initial_text_value = input_pole.text  #  Запомним получившееся содержимое поля
print(f"В поле ввода текст\t'{initial_text_value}'")
time.sleep(8)

#  Выделим текст и нажмём иконки B, I, U (bold, italic, underline)
input_pole.send_keys(Keys.CONTROL + 'a')
try:  #  Специально сделано отдельными строками для корректной работы expept
    bold = driver.find_element(By.XPATH, "//button[@title='Bold']")
    bold.click()
    italic = driver.find_element(By.XPATH, "//button[@title='Italic']")
    italic.click()
    udderline = driver.find_element(By.XPATH, "//button[@title='Underline']")
    udderline.click()
    input_pole.send_keys(Keys.END)  #  Для наглядности уберём выделение
except NoSuchElementException:  #   Если что-то не нашлось
    print('Не все иконки изменения текста загрузились. Возможно, тестовая страница загружена НЕполностью')
except NoSuchFrameException:  #   Если что-то не нашлось
    print('Не все иконки изменения текста загрузились. Возможно, тестовая страница загружена НЕполностью')

#  Прочитаем текст изменившегося формата
try:  #  Ожидаем, что текст жирный-курсив-подчёркнутый (в тегах b,i,u)
    final_input_pole = driver.find_element(
        By.XPATH,
        "//*[@id='__next']/div/div/div[2]/b/i/u")
    final_text_value = final_input_pole.text
    print(f"Поле ввода содержит текст '{final_text_value}'")
except NoSuchElementException:  #   Если текст (в тегах b,i,u) не нашёлся
    print('Формат текста изменён некорректно. Возможно, тестовая страница загружена НЕполностью')
    final_text_value = None  #  Для того, чтобы было, что сравнивать в assert
#  Проверим, существует ли тест изменившегося формата и не изменилось ли его содержание
assert final_text_value == initial_text_value, 'Формат текста должен измениться. Содержание текста НЕ должно измениться'
print('Формат текста успешно изменён. Содержание текста не изменилось')

time.sleep(3)
driver.close()  #  Закрываем браузер
