from faker import Faker


class TestData:

    fake = Faker()
    first_name = fake.first_name()
    last_name = fake.last_name()
    total_price = fake.random_int(min=10, max=99)
    deposit_paid = fake.boolean()
    check_in = fake.past_date().strftime("%Y-%m-%d")
    check_out = fake.past_date().strftime("%Y-%m-%d")
    additional_needs = fake.text(max_nb_chars=8)
