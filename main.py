import data

        page = UrbanRoutesPage(self.driver)

        page.set_route(data.address_from, data.address_to)

        assert page.get_from() == data.address_from
        assert page.get_to() == data.address_to


    def test_select_comfort(self):

        page = UrbanRoutesPage(self.driver)

        page.order_taxi()
        page.set_comfort()

        comfort = self.driver.find_element(*page.select_comfort)

        assert comfort.get_attribute("alt") == "Comfort"


    def test_phone_number(self):

        page = UrbanRoutesPage(self.driver)

        page.start_phone_number()
        page.enter_phone_number(data.phone_number)

        value = self.driver.find_element(*page.phone_field).get_attribute("value")

        assert value == data.phone_number

        page.confirm_phone()


    def test_add_credit_card(self):

        page = UrbanRoutesPage(self.driver)

        page.open_payment_method()

        page.add_credit_card(data.card_number, data.card_code)

        card_value = self.driver.find_element(*page.credit_card_number_field).get_attribute("value")

        assert card_value == data.card_number


    def test_comment_for_driver(self):

        page = UrbanRoutesPage(self.driver)

        page.add_driver_comment(data.message_for_driver)

        comment = self.driver.find_element(*page.comment_for_driver).get_attribute("value")

        assert comment == data.message_for_driver


    @classmethod
    def teardown_class(cls):

        cls.driver.quit()
