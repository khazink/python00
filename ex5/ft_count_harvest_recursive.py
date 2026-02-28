def ft_count_harvest_recursive():
    day = int(input("Days until harvest: "))

    def recursive(current):
        if current > day:
            print("Harvest time!")
            return
        print("Day ", current)
        recursive(current + 1)
    recursive(1)
