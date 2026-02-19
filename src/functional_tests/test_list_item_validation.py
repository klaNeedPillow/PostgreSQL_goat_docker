from .base import FunctionalTest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

class ItemValidationTest(FunctionalTest):
    
    def test_cannot_add_empty_list_items(self):
        self.browser.get(self.live_server_url)

        # กด Enter โดยไม่พิมพ์อะไร
        self.wait_for(lambda: self.browser.find_element(By.ID, 'id_new_item').send_keys(Keys.ENTER))

        # ตรวจสอบว่ามี Error Message ปรากฏขึ้นมา
        self.wait_for(lambda: self.assertEqual(
            self.browser.find_element(By.CSS_SELECTOR, '.alert-danger').text,
            "You can't have an empty list item"
        ))

        # ลองพิมพ์ข้อมูลที่ถูกต้องลงไปใหม่
        self.browser.find_element(By.ID, 'id_new_item').send_keys('Buy milk')
        self.browser.find_element(By.ID, 'id_new_item').send_keys(Keys.ENTER)
        
        # ตรวจสอบว่าข้อมูลถูกเพิ่มลงตารางเรียบร้อย
        self.wait_for_row_in_list_table('1 Buy milk -')