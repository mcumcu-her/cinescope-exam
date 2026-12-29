
from faker import Faker

fake = Faker()


class DataGenerator:

    @staticmethod
    def generate_random_email():
        return fake.unique.email()

    @staticmethod
    def generate_random_name():
        return fake.name()

    @staticmethod
    def generate_random_password():
        return fake.password(
            length=12,
            special_chars=True,
            digits=True,
            upper_case=True,
            lower_case=True
        )
