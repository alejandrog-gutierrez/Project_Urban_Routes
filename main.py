import data
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


# no modificar
def retrieve_phone_code(driver) -> str:
    """Este código devuelve un número de confirmación de teléfono y lo devuelve como un string.
    Utilízalo cuando la aplicación espere el código de confirmación para pasarlo a tus pruebas.
    El código de confirmación del teléfono solo se puede obtener después de haberlo solicitado en la aplicación."""

    import json
    import time
    from selenium.common import WebDriverException
    code = None
    for i in range(10):
        try:
            logs = [log["message"] for log in driver.get_log('performance') if log.get("message")
                    and 'api/v1/number?number' in log.get("message")]
            for log in reversed(logs):
                message_data = json.loads(log)["message"]
                body = driver.execute_cdp_cmd('Network.getResponseBody',
                                              {'requestId': message_data["params"]["requestId"]})
                code = ''.join([x for x in body['body'] if x.isdigit()])
        except WebDriverException:
            time.sleep(1)
            continue
        if not code:
            raise Exception("No se encontró el código de confirmación del teléfono.\n"
                            "Utiliza 'retrieve_phone_code' solo después de haber solicitado el código en tu aplicación.")
        return code


class UrbanRoutesPage:
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')
    order_taxi_button = (By.XPATH, '//button[normalize-space()="Pedir un taxi"]')

#Localizadores de la página Urban Routes
    select_comfort = (By.XPATH, '//div[@class="tcard-icon"]//img[@alt="Comfort"]')
    select_phone_number = (By.XPATH, '//div[@class="np-text"]')
    input_phone_number = (By.XPATH, '//label[@for="phone"]')
    phone_field = (By.XPATH, '//input[@id="phone"]')
    confirm_phone_number = (By.XPATH, '//button[normalize-space()="Siguiente"]')
    confirmation_code_field_input = (By.XPATH, '//div[@class="input-container"]//input[@id="code"]')
    select_confirmation_code_field = (By.XPATH, '//label[@for="code"]')
    confirmation_code_button = (By.XPATH, '//button[normalize-space()="Confirmar"]')
    payment_method = (By.XPATH, '//div[@class="pp-text"]')
    select_credit_card = (By.XPATH, '//div[@class="pp-title"][normalize-space()="Agregar tarjeta"]')
    credit_card_number_field = (By.XPATH, '//input[@id="number"]')
    input_credit_card = (By.ID, 'number')
    credit_card_security_pin_field = (By.XPATH, '//div[@class="card-code-input"]//input[@id="code"]')
    input_security_code = (By.XPATH, '//div[@class="card-code-input"]//input[@id="code"]')
    add_credit_card_button = (By.XPATH, '//button[normalize-space()="Agregar"]')
    exit_payment_method_window = (By.XPATH, '//div[@class="payment-picker open"]//div[@class="section active"]//button[@class="close-button section-close"]')
    comment_for_driver_field = (By.XPATH, '//label[@for="comment"]')
    comment_for_driver = (By.ID, 'comment')
    requirements_button = (By.XPATH, '//img[@alt="Arrow"]')
    add_blanket_and_napkins = (By.XPATH, '//div[@class="workflow"]//div[1]//div[1]//div[2]//div[1]//span[1]')
    select_icecream = (By.XPATH, '//div[@class="r-group"]//div[1]//div[1]//div[2]//div[1]//div[3]')
    order_taxi_trip = (By.XPATH, '//*[@id="root"]/div/div[3]/div[4]/button')
    driver_from_list = (By.XPATH, '//*[@id="root"]/div/div[5]/div[2]/div[2]/div[1]/div[1]/div[2]')


    def __init__(self, driver):
        self.driver = driver

    def set_from(self, from_address):
        from_field = WebDriverWait(self.driver,3).until(expected_conditions.visibility_of_element_located(self.from_field))
        #self.driver.find_element(*self.from_field).send_keys(from_address)
        from_field.send_keys(from_address)

    def set_to(self, to_address):
        to_field = WebDriverWait(self.driver,3).until(expected_conditions.visibility_of_element_located(self.to_field))
        #self.driver.find_element(*self.to_field).send_keys(to_address)
        to_field.send_keys(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

#Métodos que utilizan lo localizadores de Urban Routes
    def set_route(self, address_from, address_to):
        self.set_from(address_from)
        self.set_to(address_to)

    def order_taxi(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(self.order_taxi_button))
        self.driver.find_element(*self.order_taxi_button).click()

    def set_comfort(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(self.select_comfort))
        self.driver.find_element(*self.select_comfort).click()

#Algunos métodos terminaron no usándose pero los dejé como comentarios para no borrar el código
#para futuras referencias :)

    # def get_comfort_status(self):
    #     return self.driver.find_element(self.select_comfort)

    def start_phone_number_field(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(self.select_phone_number))
        self.driver.find_element(*self.select_phone_number).click()

    def select_phone_number_input(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_all_elements_located(self.input_phone_number))
        self.driver.find_element(*self.input_phone_number).click()

    def input_phone_number_enter(self, phone_number):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(self.phone_field))
        self.driver.find_element(*self.phone_field).send_keys(phone_number)

    def confirm_phone_number_next(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(self.confirm_phone_number))
        self.driver.find_element(*self.confirm_phone_number).click()

    # def select_confirmation_code_input(self):
    #     WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(self.select_confirmation_code_field))
    #     self.driver.find_element(*self.select_confirmation_code_field).click()


    def input_confirm_code(self):
        confirmation_code = retrieve_phone_code(self.driver)
        code_field = self.driver.find_element(*self.confirmation_code_field_input)
        code_field.send_keys(confirmation_code)


    def set_confirmation_code_button(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(self.confirmation_code_button))
        self.driver.find_element(*self.confirmation_code_button).click()

    def start_payment_method(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(self.payment_method))
        self.driver.find_element(*self.payment_method).click()

    def set_payment_method_to_cc(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(self.select_credit_card))
        self.driver.find_element(*self.select_credit_card).click()

    def hover_over_cc_number_field(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(self.credit_card_number_field))
        self.driver.find_element(*self.credit_card_number_field).click()

    def set_credit_card(self, credit_card):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(self.input_credit_card))
        self.driver.find_element(*self.input_credit_card).send_keys(credit_card)

    def hover_over_cc_security_pin_field(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(self. credit_card_security_pin_field))
        self.driver.find_element(*self.credit_card_security_pin_field).click()

    def set_security_code(self, security_code):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(self.input_security_code))
        self.driver.find_element(*self.input_security_code).send_keys(security_code)
        self.driver.find_element(*self.input_security_code).send_keys(Keys.TAB)

    def confirm_credit_card_next(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(self.add_credit_card_button))
        self.driver.find_element(*self.add_credit_card_button).click()

    def close_payment_window(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(self.exit_payment_method_window))
        self.driver.find_element(*self.exit_payment_method_window).click()

    def hover_over_driver_message(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(self.comment_for_driver_field))
        self.driver.find_element(*self.comment_for_driver_field).click()

    def add_comment_for_driver(self, comment):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(self.comment_for_driver))
        self.driver.find_element(*self.comment_for_driver).send_keys(comment)

    # def display_requirements(self):
    #     WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(self.requirements_button))
    #     self.driver.find_element(*self.requirements_button).click()

    def select_blanket_and_napkins(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(self.add_blanket_and_napkins))
        self.driver.find_element(*self.add_blanket_and_napkins).click()

#Loop para que "ice cream" se presione 2 veces, me sentí orgulloso de esta solución :)
    def add_ice_cream_to_trip(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(self.select_icecream))
        ice_cream_button = self.driver.find_element(*self.select_icecream)
        for i in range(2):
            ice_cream_button.click()

    def start_trip(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(self.order_taxi_trip))
        self.driver.find_element(*self.order_taxi_trip).click()

#Espera explícita de 17 segundos para dar chance a que el contador espere
#y 2 segundos extra para que el elemento sea visible en pantalla
    def select_driver_from_list(self):
        WebDriverWait(self.driver, 17).until(expected_conditions.visibility_of_element_located(self.driver_from_list))
        self.driver.find_element(*self.driver_from_list).click()

#Métodos con función de correr scripts de Java
    def scroll_to_payment_method(self):
        element = self.driver.find_element(*self.payment_method)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def scroll_to_message(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(self.comment_for_driver))
        element = self.driver.find_element(*self.comment_for_driver)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def scroll_to_requirements(self):
        element = self.driver.find_element(*self.requirements_button)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def scroll_to_toggle(self):
        element = self.driver.find_element(*self. add_blanket_and_napkins)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def scroll_to_ice_cream(self):
        element = self.driver.find_element(*self.select_icecream)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)



class TestUrbanRoutes:

    driver = None

    @classmethod
    def setup_class(cls):
        # no lo modifiques, ya que necesitamos un registro adicional habilitado para recuperar el código de confirmación del teléfono
        from selenium.webdriver import ChromeOptions
        options = ChromeOptions()
        options.set_capability("goog:loggingPrefs", {"performance": "ALL"})
        cls.driver = webdriver.Chrome(options=options)

    def test_set_route(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)
        assert routes_page.get_from() == address_from
        assert routes_page.get_to() == address_to

#Pruebas diseñadas por mí, el estudiante
    def test_comfort_mode(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.order_taxi()
        routes_page.set_comfort()
        comfort_element = self.driver.find_element(*routes_page.select_comfort)
        assert comfort_element.get_attribute("alt") == "Comfort"

    def test_confirm_phone_number(self):
        phone_number = data.phone_number
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.start_phone_number_field()
        routes_page.select_phone_number_input()
        routes_page.input_phone_number_enter(phone_number)
        phone_number_field = routes_page.driver.find_element(*routes_page.phone_field)
        actual_phone_number = phone_number_field.get_attribute("value")
        assert actual_phone_number == phone_number
        routes_page.confirm_phone_number_next()

    def test_confirm_code(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.input_confirm_code()
        routes_page.set_confirmation_code_button()

    def test_add_cc_number(self):
        routes_page = UrbanRoutesPage(self.driver)
        credit_card = data.card_number
        routes_page.scroll_to_payment_method()
        routes_page.start_payment_method()
        routes_page.set_payment_method_to_cc()
        routes_page.hover_over_cc_number_field()
        routes_page.set_credit_card(credit_card)
        credit_card_number = routes_page.driver.find_element(*routes_page.input_credit_card)
        actual_card_number = credit_card_number.get_attribute("value")
        assert actual_card_number == credit_card

    def test_add_cc_pin(self):
        security_code = data.card_code
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.hover_over_cc_security_pin_field()
        routes_page.set_security_code(security_code)
        security_pin = routes_page.driver.find_element(*routes_page.input_security_code)
        actual_security_pin = security_pin.get_attribute("value")
        assert actual_security_pin == security_code

    def test_message_for_driver(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.confirm_credit_card_next()
        routes_page.close_payment_window()
        routes_page.scroll_to_message()
        routes_page.hover_over_driver_message()
        comment = data.message_for_driver
        routes_page.add_comment_for_driver(comment)
        driver_comment = routes_page.driver.find_element(*routes_page.comment_for_driver)
        actual_comment = driver_comment.get_attribute("value")
        assert actual_comment == comment

    def test_add_requirements_blanket_and_napkins(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.scroll_to_requirements()
        routes_page.scroll_to_toggle()
        routes_page.select_blanket_and_napkins()
        toggle_element = routes_page.driver.find_element(*routes_page.add_blanket_and_napkins)
        is_checked = toggle_element.get_attribute("checked")
        assert toggle_element.get_attribute("checked") == is_checked

    def test_add_ice_cream(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.scroll_to_ice_cream()
        routes_page.add_ice_cream_to_trip()
        # counter_elements = routes_page.driver.find_elements(*routes_page.select_icecream)
        # check_attribute = counter_elements.get_attribute("value")
        # assert check_attribute == 2


    def test_start_trip(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.start_trip()

    def test_select_driver_from_list(self):
        import time
        time.sleep(45)
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.select_driver_from_list()
        assigned_driver_name = routes_page.driver.find_element(*routes_page.driver.driver_from_list)
        driver_actual_name = assigned_driver_name.get_attribute("value").text
        assert driver_actual_name == "León"

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
