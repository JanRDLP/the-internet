import data
from methods import Internet

class TestInternet:
    driver = None

    @classmethod
    def setup_class(cls):
        from selenium import webdriver
        cls.driver = webdriver.Chrome()
        cls.driver.implicitly_wait(10)
        cls.driver.maximize_window()

    def setup_method(self):
        self.driver.get(data.URL)

        self.internet = Internet(self.driver)

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()

#Prueba ingresar usuario
    def test_put_username(self):
        user = data.USERNAME
        self.internet.set_username(user)
        assert self.internet.get_username() == user

#Prueba ingresar contraseña
    def test_put_password(self):
        self.test_put_username()
        password = data.PASSWORD
        self.internet.set_password(password)
        assert self.internet.get_password() == password

#Prueba iniciar sesión
    def test_login(self):
        self.test_put_password()
        self.internet.login()
        flash_message = self.internet.successful_login()
        assert "You logged into a secure area!" in flash_message.text

#Prueba cerrar sesión
    def test_logout(self):
        self.test_login()
        self.internet.logout()

