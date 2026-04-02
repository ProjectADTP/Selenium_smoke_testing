#Импорт модуля time для работы с задержками
import time
# Импорт необходимых модулей Selenium для работы с Chrome
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.keys import Keys
# Импорт webdriver-manager для автоматической установки драйвера Chrome последней версии
from webdriver_manager.chrome import ChromeDriverManager
#Импорт констант с данными конфигурационных файлов, локаторов, параметров тестов
from constants_data import CONFIG, LOCATORS, TEST_CASES


def try_to_authorization(test_case, driver):
    # Заполнение поля логина
    fill_in_the_fields(
        driver,
        LOCATORS.get('login_page')['username'],
        test_case.get('login')
    )
    # Заполнение поля пароля
    fill_in_the_fields(
        driver,
        LOCATORS.get('login_page')['password'],
        test_case.get('password')
    )

    # Нажатие на клавишу Enter для авторизации
    driver.find_element(*LOCATORS.get('login_page')['login_button'][0]).send_keys(Keys.ENTER)
    # Вывод сообщения в консоль
    print(f"Клавиша ENTER нажата")
    time.sleep(3) # Задержка перед выполнением следующей команды

    #Проверка корректности перехода на страницу каталога товаров
    check_correct_redirect(driver,
        LOCATORS['products_page']['title'],
        CONFIG['expected_inventory_url']
    )


def get_options(): # Опции драйвера с отключенными разрешениями и уведомлениями
    options = webdriver.ChromeOptions()
    # Не открывать браузер (режим headless)
    options.add_argument("--headless")
    options.add_experimental_option("excludeSwitches", ['enable-automation'])
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-infobars")
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
        "profile.default_content_setting_values.notifications": 2,
        "profile.default_content_setting_values.geolocation": 2,
        "profile.default_content_setting_values.media_stream": 2,
        "translate": {"enabled": False},
    }
    options.add_experimental_option("prefs", prefs)
    return options


def check_correct_redirect(driver, locator, url_config):
    # Проверка совпадения текущего адреса страницы с адресом страницы списка товаров
    assert driver.current_url == url_config[0], \
        f"URL не совпадает!\nОжидался: {url_config[0]}, получен: {driver.current_url}"

    if locator is not None:
        # Проверка что страница загружена
        actual_text = driver.find_element(*locator).text
        assert actual_text == url_config[2], \
            f"Ошибка! Ожидался текст: '{url_config[2]}', получен: '{actual_text}"


def fill_in_the_fields(driver, locator, field_value):
    # Установка значения в поле по локатору
    field = driver.find_element(*locator[0])
    # Выделяем всё поле
    field.send_keys(Keys.CONTROL + 'a')
    print(f"Выделяем поле {locator[1]}")
    #Удаляем содержимое поля
    field.send_keys(Keys.DELETE)
    print(f"Очищаем поле {locator[1]}")
    # Ввод значений в поле
    field.send_keys(field_value)
    # Вывод сообщения в консоль
    print(f"Поле \"{locator[1]}\" заполнено, данными: {field.get_attribute('value')}")
    time.sleep(1) # Задержка перед выполнением следующей команды


def add_products_in_cart(driver, count):
    #Создание списка товаров для сравнения
    products = [{}]
    # Получение списка товаров на странице
    items = driver.find_elements(*LOCATORS.get('products_page')['item'])
    print(f"На странице найдено {len(items)} товаров")

    # Нажатие на кнопку добавления товара в корзину у каждого товра из списка
    for i, item in enumerate(items[:count], 1):
        #Нажатие на кнопку добавления в корзину
        item.find_element(*LOCATORS.get('products_page')['add_to_cart_button']).click()
        print(f"Товар №{i} добавлен в корзину")

        #Добавленое продукта в список
        name = item.find_element(*LOCATORS.get('products_page')['item_name']).text
        price_str = item.find_element(*LOCATORS.get('products_page')['item_price']).text
        products.append({
            'name':  name,
            'price_str': price_str,
            'price': float(price_str.replace('$', ''))
        })
        print(f"Данные о товаре {name} c ценой {price_str} сохранены")

        time.sleep(0.1)

    #Возвращение списка
    return products


def move_to_page(driver, locator, config_url):
    # Клик по кнопке перехода в корзину
    driver.find_element(*locator).click()
    print(f"Кнопка перехода на страницу \"{config_url[1]}\" нажата")
    # Задержка
    time.sleep(3)
    # Проверка корректности перехода на страницу коризны
    check_correct_redirect(
        driver,
        LOCATORS[config_url[1]]['title'],
        config_url
    )


def check_correct_products_on_overview_page(driver, products):
    # Получение списка товаров на странице
    items = driver.find_elements(*LOCATORS.get('overview_page')['item'])
    print(f"На странице найдено {len(items)} товаров")

    for i, item in enumerate(items, 1):
        # Получение имени товара на странице
        name = item.find_element(*LOCATORS.get('overview_page')['item_name']).text
        # Получение цены товара на странице
        price_str = item.find_element(*LOCATORS.get('overview_page')['item_price']).text

        # сравнение ожидаемого имени товара с текущем на странице
        assert name == products[i]['name'], \
            f'Ошибка! Ожидалось имя товара {products[i]['name']}, получено: {name}'
        print(f"\nУказанное название товара №{i} совпадает с ожидаемым")

        # сравнение ожидаемой цены товара с текущем на странице
        assert price_str == products[i]['price_str'], \
            f'Ошибка! Ожидалось имя товара {products[i]['price_str']}, получено: {price_str}'
        print(f"Указанная цена товара №{i} совпадает с ожидаемой")

    print("\nПроверка корректности отображения товаров в странице подтверждения заказа пройдена")

    # Получение ожидаемой общей суммы товаров
    expected_amount = sum(product['price'] for product in products[1:])
    # Получение представленной на странице общей суммы товаров
    amount_on_page = float(
        driver.find_element(*LOCATORS.get('overview_page')['total_price_label'])
        .text.replace('Item total: $', '')
    )
    # Сравнение ожидаемой общей суммой товаров с представленной на странице
    assert amount_on_page == expected_amount,\
        f"Ошибка! Ожидалась сумма: {expected_amount}, получена: {amount_on_page}"

    print("Проверка корректности суммы товаров завершена")

def main(): # Основная программа
    # Получение web драйвера браузера Chrome
    driver = webdriver.Chrome(
        options=get_options(),
        service=ChromeService(ChromeDriverManager().install())
    )

    # Переход на указанную страницу в браузере
    driver.get(CONFIG.get('base_url')[0])
    # Установка размера окна браузера в разрешение 1920x1080 (FHD)
    driver.set_window_size(*CONFIG.get('window_size'))
    print("Сайт открыт")
    #Авторизация на странице с корректными даными
    try_to_authorization(
        next((data for data in TEST_CASES if data['name'] == 'Correct_data'),
             None),
        driver
    )

    print(f"\nАвторизация пройдена!\n") # Вывод сообщения в консоль

    # Добавление товаров в корзину
    products = add_products_in_cart(driver, 2)
    # Вывод сообщения в консоль
    print("Все товары добавлены в корзину")

    # Переход на страницу корзины
    move_to_page(driver, LOCATORS.get('products_page')['cart_link'], CONFIG['expected_cart_url'])
    # Вывод сообщения в консоль
    print("\nПереход на страницу корзины осуществлён")

    # Переход на страницу оформления заказа
    move_to_page(driver, LOCATORS.get('cart_page')['checkout_button'], CONFIG['expected_checkout_step1_url'])
    # Вывод сообщения в консоль
    print("\nПереход на страницу c оформлением заказа завершён")

    #Заполнение полей страницы информации о профиле
    fill_in_the_fields(
        driver,
        LOCATORS.get('checkout_page')['first_name'],
        'Aboba'
    )
    fill_in_the_fields(
        driver,
        LOCATORS.get('checkout_page')['last_name'],
        'Abuba'
    )
    fill_in_the_fields(
        driver,
        LOCATORS.get('checkout_page')['postal_code'],
        '123'
    )

    # Переход на страницу подтверждения заказа
    move_to_page(driver, LOCATORS.get('checkout_page')['continue_button'], CONFIG['expected_overview_url'])
    # Вывод сообщения в консоль
    print("\nПереход на страницу подтверждения заказа завершён")

    # Проверка корректности содержимого станицы с ранее созданным заказом
    check_correct_products_on_overview_page(driver, products)
    # Вывод сообщения в консоль
    print("\nВсе тесты прошли проверку!")

    time.sleep(1) #Задержка
    driver.quit() # Закрытие браузера
    print("\nСайт закрыт")  # Вывод сообщения в консоль


if __name__ == '__main__':
    main()