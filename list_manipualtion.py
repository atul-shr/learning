if __name__ == '__main__':
    N = int(input())
    main_list = []
    for value in range(N):
        var = input()
        items = var.split(" ")
        command = ""
        idx = None
        data = None
        if len(items) == 3:
            command = items[0]
            idx = int(items[1])
            data = int(items[2])
        elif len(items) == 2:
            command = items[0]
            data = int(items[1])
        elif len(items) == 1:
            command = items[0]
        print(f"{command}, {idx}, {data}")
        if data is None and idx is None and command:
            print("I am here in only command")
            if command == "print":
                print(main_list)
            elif command == "sort":
                main_list.sort()
            elif command == "pop":
                main_list.pop()
            elif command == "reverse":
                main_list.reverse()
        elif idx is None and data and command:
            print("I am here in data and command")
            if command == "remove":
                main_list.remove(data)
            elif command == "append":
                main_list.append(data)
        elif idx is not None and data is not None and command:
            print("I am here in all 3")
            if command == "insert":
                main_list.insert(idx, data)
                print(main_list)
