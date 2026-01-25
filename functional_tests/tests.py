from django.test import LiveServerTestCase
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By # ต้องนำเข้า By
from selenium.common.exceptions import WebDriverException
import time

MAX_WAIT = 10

class NewVisitorTest(LiveServerTestCase):

    def setUp(self):
        self.browser = webdriver.Firefox()

    def tearDown(self):
        self.browser.quit()

    def wait_for(self, fn):
        """Helper function สำหรับรอให้เงื่อนไขในฟังก์ชัน fn เป็นจริง"""
        start_time = time.time()
        while True:
            try:
                return fn()
            except (AssertionError, WebDriverException) as e:
                if time.time() - start_time > MAX_WAIT:
                    raise e
                time.sleep(0.5)

    def wait_for_row_in_list_table(self, row_text):
        def check_row():
            table = self.browser.find_element(By.ID, 'id_list_table')
            rows = table.find_elements(By.TAG_NAME, 'tr')
            self.assertIn(row_text, [row.text for row in rows])
        return self.wait_for(check_row)

    def test_can_start_a_list_for_one_user(self):
        # Edith เข้าไปที่หน้าโฮมเพจ
        self.browser.get(self.live_server_url)

        # รอจนกว่า Title จะถูกต้อง (แก้ปัญหา Title ว่าง)
        self.wait_for(lambda: self.assertIn('To-Do', self.browser.title))
        
        header_text = self.browser.find_element(By.TAG_NAME, 'h1').text
        self.assertIn('To-Do', header_text)

        # ตรวจสอบ input box
        inputbox = self.browser.find_element(By.ID, 'id_new_item')
        self.assertEqual(inputbox.get_attribute('placeholder'), 'Enter a to-do item')

        # ตรวจสอบ Priority Dropdown
        priority_select = self.browser.find_element(By.ID, 'id_item_priority')
        selected_option = priority_select.find_element(By.CSS_SELECTOR, "option[selected]").text
        self.assertEqual(selected_option, 'Medium')

        # เพิ่มรายการ High Priority
        inputbox.send_keys('Buy peacock feathers')
        priority_select.send_keys('High')
        inputbox.send_keys(Keys.ENTER)

        self.wait_for_row_in_list_table('1: Buy peacock feathers (Priority: High)')

    def test_multiple_users_can_start_lists_at_different_urls(self):
        self.browser.get(self.live_server_url)
        
        # ใช้ Syntax ใหม่: find_element(By.ID, ...)
        inputbox = self.browser.find_element(By.ID, 'id_new_item')
        inputbox.send_keys('Buy peacock feathers')
        inputbox.send_keys(Keys.ENTER)
        self.wait_for_row_in_list_table('1: Buy peacock feathers (Priority: Medium)')

        edith_list_url = self.browser.current_url
        self.assertRegex(edith_list_url, '/lists/.+')

        # Francis เข้ามาใหม่
        self.browser.quit()
        self.browser = webdriver.Firefox()

        self.browser.get(self.live_server_url)
        page_text = self.browser.find_element(By.TAG_NAME, 'body').text
        self.assertNotIn('Buy peacock feathers', page_text)

        # Francis เพิ่มรายการ Low Priority
        inputbox = self.browser.find_element(By.ID, 'id_new_item')
        priority_select = self.browser.find_element(By.ID, 'id_item_priority')
        inputbox.send_keys('Buy milk')
        priority_select.send_keys('Low')
        inputbox.send_keys(Keys.ENTER)
        
        self.wait_for_row_in_list_table('1: Buy milk (Priority: Low)')

        francis_list_url = self.browser.current_url
        self.assertRegex(francis_list_url, '/lists/.+')
        self.assertNotEqual(francis_list_url, edith_list_url)