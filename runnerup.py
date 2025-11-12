if __name__ == '__main__':
    n = int(input())
    arr = map(int, input().split())
    l_arr = list(arr)
    l_s = set()
    for x in l_arr:
        l_s.add(x)
    l_s_s = sorted(l_s)
    l_s_s.pop()
    print(max(l_s_s))
