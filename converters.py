def celsius_to_fahrenheit(c: int):
    return (c * 9 / 5) + 32


def km_to_miles(km: float):
    return km * 0.621371


def kg_to_pounds(kg: float):
    return kg * 2.20462


EARTH_RADIUS_KM = 6371


if __name__ == "__main__":
    print(celsius_to_fahrenheit(30))  # Ans:86.0
    print(km_to_miles(5_000))  # Ans: 3106.855
    print(kg_to_pounds(78))  # Ans: 171.96035999999998
    print(EARTH_RADIUS_KM)  # 6371
