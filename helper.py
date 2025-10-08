def num_to_die(num):
    if num == 0:
        return 0
    ans = ""
    while num > 0:
        ans = str(num%6) + ans
        num //= 6
    return int(ans)

num_to_die(6)