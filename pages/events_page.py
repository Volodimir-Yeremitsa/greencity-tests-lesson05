

import re
from turtle import title

from trio import sleep

from pages.base_page import BasePage
from selenium.webdriver.common.by import By

from pages.components.event_card_components import EventCardComponent
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class EventsPage(BasePage):

    cards_locator = (By.XPATH, "//mat-card")
    more_in_card_locator = (By.XPATH, ".//button[normalize-space()='More' or normalize-space()='Більше']")

    # cards_locator = (By.XPATH, "//*[contains(@class,'card-wrapper') ]")

    def __init__(self, driver):
        super().__init__(driver)



    def get_cards(self)->list[EventCardComponent]:
        cards_web_elements = self.driver.find_elements(*self.cards_locator)
        cards = []
        for card_element in cards_web_elements:
            card = EventCardComponent(card_element)
            cards.append(card)

        return cards
    
    
