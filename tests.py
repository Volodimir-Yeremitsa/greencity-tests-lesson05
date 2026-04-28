import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep
from pages.base_page import BasePage
from pages.events_page import EventsPage
from pages.eco_news_page import EcoNewsPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestPO(unittest.TestCase):
    BASE_URL = "https://www.greencity.cx.ua/#/greenCity"
   
    
    def setUp(self):

        options = webdriver.ChromeOptions()
        self.driver = webdriver.Chrome(options=options)
        self.driver.implicitly_wait(3)
        self.driver.maximize_window()
        self.driver.get(self.BASE_URL)
        
    def tearDown(self):
        if self.driver:
            self.driver.quit()

    def test_Events_Page_Display(self):
        page = BasePage(self.driver)
        page.navigate_to_events()
        sleep(2)
        current_url = self.driver.current_url
        self.assertIn("/events", current_url, "Не вдалося перейти на сторінку подій")
        sleep(2)

    def test_Navigation_to_Event_Details(self):
        page = BasePage(self.driver)
        page.navigate_to_events()
        sleep(2)  
        current_url = self.driver.current_url
        self.assertIn("/events", current_url, "Не вдалося перейти на сторінку подій")
        sleep(2)    

        event_page = EventsPage(self.driver)
        cards = event_page.get_cards()
        self.assertTrue(len(cards) > 0, "Список івентів не відображається")
        cards[0].click_more()
        sleep(2)

        current_url = self.driver.current_url
        self.assertIn("/events/78", current_url, "Не вдалося перейти на сторінку деталей івенту")

    def test_Event_Search_Functionality(self):
        page = BasePage(self.driver)
        page.navigate_to_events()   
        sleep(2)
        
        current_url = self.driver.current_url
        self.assertIn("/events", current_url, "Не вдалося перейти на сторінку подій")
        sleep(2)   
        
        # пошук
        page.click_search_button()
        sleep(2)
        
        page.enter_search_query("test")
        sleep(2)
        # Щось знайшли?
        event_page = EventsPage(self.driver)
        cards = event_page.get_cards()
        self.assertTrue(len(cards) > 0, "Подій з таким запитом не знайдено")   

        # Очистка Clear the search field
        page.clear_search_input()
        sleep(2)
        
        # Після очистки знову має бути список івентів
        cards = event_page.get_cards()
        self.assertTrue(len(cards) > 1, "Подій з таким запитом не знайдено")        
        sleep(2)

if __name__ == "__main__":
    unittest.main()