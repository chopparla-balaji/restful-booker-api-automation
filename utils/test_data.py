from faker import Faker


class TestData:

    fake: Faker = Faker()
    first_name: str = fake.first_name()
    last_name: str = fake.last_name()
    total_price: int = fake.random_int(min=10, max=99)
    deposit_paid: bool = fake.boolean()
    check_in: str = fake.past_date().strftime("%Y-%m-%d")
    check_out: str = fake.past_date().strftime("%Y-%m-%d")
    additional_needs: str = fake.text(max_nb_chars=8)
