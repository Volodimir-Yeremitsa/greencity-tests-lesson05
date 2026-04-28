from selenium.webdriver.common.by import By
from time import sleep


class BasePage:
    page_events_link_locator = (By.XPATH, "//header//a[contains(@class, 'url-name') and (contains(., 'Події') or contains(., 'Events'))]")
    # будь-який <a> всередині <header>, який має клас, що містить 'url-name' і текст, що містить 'Еко новини' або 'Eco news'
    
    search_button_locator = (By.XPATH, "//span[@class='search-img']")
    search_input_locator = (By.XPATH, "//input[contains(@class,'place-input')]")

    def __init__(self, driver):
        # зберігаєм драйвер всередині класу в змінній driver , щоб потім використовувати його для пошуку елементів і взаємодії зі сторінкою.
        self.driver = driver        
    
    def get_events_link(self):
        return self.driver.find_element(*self.page_events_link_locator)
    
    def navigate_to_events(self):
        events_link = self.get_events_link()
        events_link.click()

    def get_search_button(self):
        return self.driver.find_element(*self.search_button_locator)

    def click_search_button(self):
        search_button = self.get_search_button()
        search_button.click()
    
    def get_search_input(self):
        return self.driver.find_element(*self.search_input_locator)
    
    def enter_search_query(self, query):
        search_input = self.get_search_input()
        search_input.send_keys(query)

    def clear_search_input(self):
        search_input = self.get_search_input()
        search_input.clear()
        search_input.send_keys(" ")
        search_input.clear()  