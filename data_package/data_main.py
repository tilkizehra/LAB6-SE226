from data_package import (
    remove_duplicates,
    strip_whitespaces,
    calculate_mean,
    find_maximum,
    find_minimum
)

def main():
    user_input = input("Enter numbers (comma-separated): ")

    try:

        str_list = user_input.split(",")
        str_list = strip_whitespaces(str_list)
        num_list = [float(x) for x in str_list]
        num_list = remove_duplicates(num_list)

        print("Cleaned Data:", num_list)
        print("Mean:", calculate_mean(num_list))
        print("Max:", find_maximum(num_list))
        print("Min:", find_minimum(num_list))

    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()