import unittest
from user_validation import UserValidation

class TestUserValidation(unittest.TestCase):

    # --- Email Validation Tests ---

    def test_validate_email_valid_format(self):
        self.assertTrue(UserValidation.validate_email("user@example.com"))

    def test_validate_email_missing_at_symbol(self):
        self.assertFalse(UserValidation.validate_email("userexample.com"))

    def test_validate_email_missing_domain(self):
        self.assertFalse(UserValidation.validate_email("user@"))

    def test_validate_email_invalid_tld(self):
        self.assertFalse(UserValidation.validate_email("user@mail.c"))

    def test_validate_email_with_subdomain(self):
        self.assertTrue(UserValidation.validate_email("user@mail.company.com"))

    def test_validate_email_with_special_characters(self):
        self.assertTrue(UserValidation.validate_email("ramy.gomaa21@mail.co"))

    def test_validate_email_uppercase(self):
        self.assertTrue(UserValidation.validate_email("USER@MAIL.COM"))

    def test_validate_email_with_space(self):
        self.assertFalse(UserValidation.validate_email("user name@mail.com"))

    def test_validate_email_empty(self):
        self.assertFalse(UserValidation.validate_email(""))

    def test_validate_email_null_input(self):
        self.assertFalse(UserValidation.validate_email(None))

    # --- Username Validation Tests ---

    def test_validate_username_valid(self):
        self.assertTrue(UserValidation.validate_username("ramy_gomaa"))

    def test_validate_username_too_short(self):
        self.assertFalse(UserValidation.validate_username("ab"))

    def test_validate_username_too_long(self):
        self.assertFalse(UserValidation.validate_username("ramygomaaisaverylongusername"))

    def test_validate_username_with_spaces(self):
        self.assertFalse(UserValidation.validate_username("ramy gomaa"))

    def test_validate_username_with_symbols(self):
        self.assertFalse(UserValidation.validate_username("ramy@123"))

    def test_validate_username_with_digits(self):
        self.assertTrue(UserValidation.validate_username("ramy123"))

    def test_validate_username_empty(self):
        self.assertFalse(UserValidation.validate_username(""))

    def test_validate_username_null_input(self):
        self.assertFalse(UserValidation.validate_username(None))

    # --- Egyptian Phone Number Validation Tests ---

    def test_validate_phone_number_valid_vodafone(self):
        self.assertTrue(UserValidation.validate_phone_number("01012345678"))

    def test_validate_phone_number_valid_orange(self):
        self.assertTrue(UserValidation.validate_phone_number("01234567890"))

    def test_validate_phone_number_valid_etisalat(self):
        self.assertTrue(UserValidation.validate_phone_number("01198765432"))

    def test_validate_phone_number_valid_we(self):
        self.assertTrue(UserValidation.validate_phone_number("01555555555"))

    def test_validate_phone_number_valid_vodafone_with_country_code(self):
        self.assertTrue(UserValidation.validate_phone_number("201012345678"))

    def test_validate_phone_number_valid_orange_with_country_code(self):
        self.assertTrue(UserValidation.validate_phone_number("201234567890"))

    def test_validate_phone_number_invalid_prefix(self):
        self.assertFalse(UserValidation.validate_phone_number("01812345678"))

    def test_validate_phone_number_too_short(self):
        self.assertFalse(UserValidation.validate_phone_number("0101234567"))

    def test_validate_phone_number_too_long(self):
        self.assertFalse(UserValidation.validate_phone_number("010123456789"))

    def test_validate_phone_number_contains_characters(self):
        self.assertFalse(UserValidation.validate_phone_number("01012abc678"))

    def test_validate_phone_number_empty(self):
        self.assertFalse(UserValidation.validate_phone_number(""))

    def test_validate_phone_number_null_input(self):
        self.assertFalse(UserValidation.validate_phone_number(None))

    # --- Egyptian National ID Validation Tests ---

    def test_validate_national_id_valid(self):
        self.assertTrue(UserValidation.validate_national_id("29812251234567"))

    def test_validate_national_id_too_short(self):
        self.assertFalse(UserValidation.validate_national_id("2981225123456"))

    def test_validate_national_id_too_long(self):
        self.assertFalse(UserValidation.validate_national_id("298122512345678"))

    def test_validate_national_id_contains_letters(self):
        self.assertFalse(UserValidation.validate_national_id("2981225AB34567"))

    def test_validate_national_id_invalid_century_code(self):
        self.assertFalse(UserValidation.validate_national_id("19812251234567"))

    def test_validate_national_id_invalid_month(self):
        self.assertFalse(UserValidation.validate_national_id("29813251234567"))

    def test_validate_national_id_invalid_day(self):
        self.assertFalse(UserValidation.validate_national_id("29812321234567"))

    def test_validate_national_id_invalid_governorate_code(self):
        self.assertFalse(UserValidation.validate_national_id("29812258034567"))
        
    def test_validate_national_id_empty_input(self):
        self.assertFalse(UserValidation.validate_national_id(""))
        
    def test_validate_national_id_null_input(self):
        self.assertFalse(UserValidation.validate_national_id(None))

if __name__ == '__main__':
    unittest.main()
