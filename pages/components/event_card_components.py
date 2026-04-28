
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from pages.components.base_component import BaseComponent

# Це компонент однієї картки події. Він наслідується від BaseComponent, 
# тому що це частина сторінки, яка має свою структуру і логіку взаємодії.

class EventCardComponent(BaseComponent):
    more_button_locator = (By.XPATH, "./app-events-list-item/div/div[3]/div[2]/button[1]")
    # /html/body/app-root/app-main/div/div[2]/app-greencity-main/app-events/div/app-events-list/div/div/div[4]/mat-card[1]/app-events-list-item/div/div[4]/div[2]/button[1]
 
    name_locator = (By.XPATH, ".//p[contains(@class, 'event-name')]")

# Тут крапка . на початку XPath означає:
# шукати від поточного вузла
# тобто від self.node, а не від усього документа. 
# Це дозволяє нам працювати з конкретною карткою події, навіть якщо на сторінці є кілька таких карток.

    def click_more(self):
        more_button = self.find_element(*self.more_button_locator)
        more_button.click()
    def get_name(self):
        name_element = self.find_element(*self.name_locator)
        return name_element.text
    
