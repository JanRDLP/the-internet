from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

class Internet:
#Localizadores
    #Campo usuario
    username_field = (By.NAME, "username")
    #Campo contraseña
    password_field = (By.NAME, "password")
    #Boton iniciar sesión
    login_button = (By.CLASS_NAME, "radius")
    #Página Secure Area
    secure_area = (By.ID, "flash")
    #Boton cerrar sesión
    logout_button = (By.LINK_TEXT, "Logout")

    def __init__(self, driver):
        self.driver = driver

#Métodos
    #Ingresar Username
    def set_username(self, username):
        put_username = (WebDriverWait(self.driver, 5).until(ec.visibility_of_element_located
                                                             (self.username_field)))
        put_username.send_keys(username)

    def get_username(self):
        return self.driver.find_element(*self.username_field).get_attribute("value")

    #Ingresar Password
    def set_password(self, password):
        put_password = (WebDriverWait(self.driver, 5).until(ec.visibility_of_element_located
                                                             (self.password_field)))
        put_password.send_keys(password)

    def get_password(self):
        return self.driver.find_element(*self.password_field).get_attribute("value")

    #Iniciar sesión
    def login(self):
        login = (WebDriverWait(self.driver, 5).until(ec.element_to_be_clickable
                                                     (self.login_button)))
        login.click()

    #Pantalla Secure Area
    def successful_login(self):
        return (WebDriverWait(self.driver, 5).until(ec.visibility_of_element_located
                                             (self.secure_area)))

    #Cerrar sesión
    def logout(self):
        logout = (WebDriverWait(self.driver, 5).until(ec.element_to_be_clickable
                                                      (self.logout_button)))
        logout.click()

