import matplotlib.pyplot as plt


def show_bmi_graph(username, records):
    if not records:
        raise ValueError("No BMI history available.")
    dates = [record[1] for record in records]
    bmi_values = [record[0] for record in records]
    plt.figure(figsize=(9, 5))
    plt.plot(dates, bmi_values, marker="o", color="blue", linestyle="-", label="BMI Trend")

    plt.axhline(y=18.5, linestyle="--", color="orange", label="Underweight limit")

    plt.axhline(y=25, linestyle="--", color="green", label="Normal limit")

    plt.axhline(y=30, linestyle="--", color="red", label="Obesity limit")

    plt.title(f"BMI History - {username}")
    plt.xlabel("Date")
    plt.ylabel("BMI")
    plt.xticks(rotation=30)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()
