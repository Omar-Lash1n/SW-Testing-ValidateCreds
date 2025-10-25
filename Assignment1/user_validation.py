import re
from datetime import datetime

class UserValidation:
    @staticmethod
    def validate_email(email: str) -> bool:
        if not isinstance(email, str):
            return False
        # A comprehensive regex for standard email validation
        email_regex = re.compile(
            r"(^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$)"
        )
        return re.match(email_regex, email) is not None

    @staticmethod
    def validate_username(username: str) -> bool:
        if not isinstance(username, str):
            return False
        # Regex to match 3 to 20 characters, allowing only letters, numbers, and underscores
        username_regex = re.compile(r"^[a-zA-Z0-9_]{3,20}$")
        return re.match(username_regex, username) is not None

    @staticmethod
    def validate_phone_number(phone: str) -> bool:
        if not isinstance(phone, str):
            return False
        # Regex to match Egyptian phone number formats
        phone_regex = re.compile(r"^(01[0125]\d{8}|201[0125]\d{8})$")
        return re.match(phone_regex, phone) is not None

    @staticmethod
    def validate_national_id(national_id: str) -> bool:
        if not isinstance(national_id, str) or not national_id.isdigit() or len(national_id) != 14:
            return False

        # 1. Validate century digit
        century_digit = int(national_id[0])
        if century_digit not in [2, 3]:
            return False

        # 2. Validate birth date
        year = int(national_id[1:3])
        month = int(national_id[3:5])
        day = int(national_id[5:7])

        if century_digit == 2:
            year += 1900
        else: # century_digit == 3
            year += 2000

        try:
            datetime(year, month, day)
        except ValueError:
            return False # Invalid date (e.g., month > 12 or day > 31)

        # 3. Validate governorate code
        governorate_code = int(national_id[7:9])
        valid_governorate_codes = [
            1, 2, 3, 4, 11, 12, 13, 14, 15, 16, 17, 18, 19, 21, 22, 23, 24,
            25, 26, 27, 28, 29, 31, 32, 33, 34, 35, 88
        ]
        if governorate_code not in valid_governorate_codes:
            if not (1 <= governorate_code <= 35 or governorate_code == 88):
                return False


        return True
