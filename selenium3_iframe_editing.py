#  Импортируем необходимые библиотеки и модули
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.common.exceptions import NoSuchElementException, ElementClickInterceptedException

class DummyElement:  #  Заглушка (пустая) для поля ввода, если поле ввода не нашлось
    def send_keys(self, keys):
        pass  #  Ничего не делаем при send_keys()
    @property  #  Декоратор для превращения метода text в переменную экземпляра
    def text(self):
        return ''  #  Возвращает пустую строку при обращении DummyElement().text

def click_allow_all_button():  #  Находим (если оно есть) и жмём всплывшее [Allow all], чтобы не мешало(сь)
    time.sleep(1)
    try:
        driver.find_element(
            By.XPATH,"//button[@id='CybotCookiebotDialogBodyLevelButtonLevelOptinAllowAll']"
        ).click()
        print('Кнопка [Allow all] нажата для закрытия всплывшего окна')
    except NoSuchElementException:
        print('Кнопка [Allow all] не отобразилась')
    finally:
        time.sleep(1)

def ifame_loading_to_edit():
    driver.switch_to.frame(
        driver.find_element(By.XPATH, "//iframe[@id='iFrame1']")
    )  #  Найдем поле iFrame и перейдем в него, а затем найдем поле ввода текста
    time.sleep(1)
    global input_pole
    input_pole = driver.find_element(By.XPATH,"//div[@class='rsw-ce']")
    print('Поле ввода найдено')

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
time.sleep(5)  #  Добавочное время для загрузки страницы
print('Спасибо за ожидание')

#  Найдем поле iFrame и перейдем в него, а затем найдем поле ввода текста
try:
    ifame_loading_to_edit()  #   1-я попытка
except NoSuchElementException:
    time.sleep(10)  #  Добавочное время для дозагрузок
    try:
        ifame_loading_to_edit()  #  2-я попытка
    except NoSuchElementException:
        input_pole = DummyElement()  #   Не ищется -- ставим "заглушку"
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
time.sleep(2)

#  Находим (если оно есть) и жмём всплывшее [Allow all], чтобы не мешало(сь)
driver.switch_to.default_content()
click_allow_all_button()
driver.switch_to.frame(
    driver.find_element(By.XPATH, "//iframe[@id='iFrame1']")
)

#  Выделим текст и нажмём иконки B, I, U (bold, italic, underline)
input_pole.send_keys(Keys.CONTROL + 'a')
try:
    bold = driver.find_element(By.XPATH, "//button[@title='Bold']").click()
    time.sleep(1)
    italic = driver.find_element(By.XPATH, "//button[@title='Italic']").click()
    time.sleep(1)
    underline = driver.find_element(By.XPATH, "//button[@title='Underline']").click()
    time.sleep(1)
    input_pole.send_keys(Keys.END)  #  Для наглядности уберём выделение
    time.sleep(1)
    print('Иконки изменения формата нажаты')
except NoSuchElementException:  #  Если веб-элементы не нашлись
    print('''Не все иконки изменения текста загрузились. Возможно,
    тестовая страница загружена НЕполностью (NoSuchElementException)''')
except ElementClickInterceptedException:  #   Если клик по веб-элементу не получился
    print('''Существуют перекрывающие элементы или не все иконки изменения текста  
    полностью загружены или отображены на странице. (ElementClickInterceptedException)''')

#  Прочитаем текст изменившегося формата
try:  #  Ожидаем, что текст жирный-курсив-подчёркнутый (в тегах b,i,u) и ищем имеено такой
    final_input_pole = driver.find_element(
        By.XPATH,
        "//*[@id='__next']/div/div/div[2]/b/i/u")
    final_text_value = final_input_pole.text
    print(f"В поле ввода текст\t'{final_text_value}'")  #
except NoSuchElementException:  #   Если текст (в тегах b,i,u) не нашёлся
    print('Формат текста изменён некорректно. Возможно, тестовая страница загружена НЕполностью (NoSuchElementException)')
    final_text_value = None  #  Для того, чтобы было, что сравнивать в assert
#  Проверим, существует ли текст изменившегося формата и не изменилось ли его содержание
assert final_text_value == initial_text_value, 'Формат текста должен измениться. Содержание текста НЕ должно измениться'
print('Формат текста успешно изменён.\nСодержание текста при этом не изменилось',sep='')
#
# time.sleep(3)
# driver.close()  #  Закрываем браузер
