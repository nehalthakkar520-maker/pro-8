import numpy as np

class DataAnalytics:

    def __init__(self, data):
        self.array = np.array(data)

    def show_array(self):
        print("Array:", self.array)

    def sort_array(self):
        print("Ascending:", np.sort(self.array))
        print("Descending:", np.sort(self.array)[::-1])

    def search_value(self, value):
        result = np.where(self.array == value)

        if len(result[0]) > 0:
            print("Found at index:", result[0])
        else:
            print("Value not found")

    def filter_data(self, value):
        print("Filtered Array:", self.array[self.array > value])

    def mathematical_operations(self):
        print("Sum:", np.sum(self.array))
        print("Mean:", np.mean(self.array))
        print("Median:", np.median(self.array))
        print("Standard Deviation:", np.std(self.array))
        print("Variance:", np.var(self.array))

    def statistics(self):
        print("Minimum:", np.min(self.array))
        print("Maximum:", np.max(self.array))
        print("25th Percentile:", np.percentile(self.array, 25))
        print("50th Percentile:", np.percentile(self.array, 50))
        print("75th Percentile:", np.percentile(self.array, 75))


def main():

    data = list(map(int, input("Enter array elements: ").split()))

    obj = DataAnalytics(data)

    while True:

        print("\n===== NUMPY ANALYZER =====")
        print("1. Show Array")
        print("2. Sort Array")
        print("3. Search Value")
        print("4. Filter Data")
        print("5. Mathematical Operations")
        print("6. Statistical Functions")
        print("7. Exit")

        choice = int(input("Enter Choice: "))

        if choice == 1:
            obj.show_array()

        elif choice == 2:
            obj.sort_array()

        elif choice == 3:
            value = int(input("Enter Value: "))
            obj.search_value(value)

        elif choice == 4:
            value = int(input("Show values greater than: "))
            obj.filter_data(value)

        elif choice == 5:
            obj.mathematical_operations()

        elif choice == 6:
            obj.statistics()

        elif choice == 7:
            print("Program Closed")
            break

        else:
            print("Invalid Choice")


if __name__ == "__main__":
    main()