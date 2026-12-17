nums = [1,2,6,7]
result = 3
len1 = 2

for i in range(2,len(nums)):
    if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
        len1 += 1
    else:
        len1 = 2
    result = max(result,min(len(nums),len1 + 1))
for i in range(1,len(nums)-1):
    gap = nums[i+1] - nums[i-1]
    if gap % 2 != 0:
        continue
    d = gap//2
    if nums[i] - nums[i-1] == d:
        continue
    left = 1
    for j in range(i-1,0,-1):
        if nums[j] - nums[j-1] == d:
            left += 1
        else:
            break
    right = 1
    for j in range(i+1,len(nums)-1):
        if nums[j+1] - nums[j] == d:
            right += 1
        else:
            break
    result = max(result,left + 1 + right)
print(result)








'''nums = [1,2,6,7]
n = len(nums)
left = [[1,1] for i in range(n)]
right = [[1,1] for i in range(n)]
for i in range(1,n):
    if nums[i-1] <= nums[i]:
        left[i][1] = left[i-1][1] + 1
    else:
        left[i][0] = left[i-1][0] + 1
for i in range(n-2,-1,-1):
    if nums[i] <= nums[i+1]:
        right[i][1] = right[i+1][1] + 1
    else:
        right[i][0] = right[i+1][0] + 1
print(left,right)
ans = 0
for i in range(len(left)):
    ans = max(ans, left[i][0],left[i][1])
    ans = max(ans,right[i][1],right[i][0])
# print(ans)
for i in range(n):
    l = left[i-1][0] if i > 0 else 0
    m = left[i-1][1] if i > 0 else 0
    n1 = right[i+1][0] if i < n-1 else 0
    o = right[i+1][1] if i < n-1 else 0
    a = l + n1
    b = m + o
    if i > 0:
        ans = max(ans, l + 1,m + 1)
    if i < n - 1:
        ans = max(ans, n1 + 1, o + 1)
    if i > 0 and i < n - 1 and nums[i - 1] <= nums[i + 1]:
        ans = max(ans, a + 1, b + 1)
print(ans)

print(left,right)'''









# nums = [1, 2, 3, 1, 2]
# n = len(nums)
# left = [1] * n
# right = [1] * n
# for i in range(1, n):
#     if nums[i - 1] <= nums[i]:
#         left[i] = left[i - 1] + 1
# for i in range(n - 2, -1, -1):
#     if nums[i] <= nums[i + 1]:
#         right[i] = right[i + 1] + 1
# ans = max(max(left), max(right))
# for i in range(n):
#     l = left[i - 1] if i > 0 else 0
#     r = right[i + 1] if i < n - 1 else 0
#     if i > 0:
#         ans = max(ans, l + 1)
#     if i < n - 1:
#         ans = max(ans, r + 1)
#     if i > 0 and i < n - 1 and nums[i - 1] <= nums[i + 1]:
#         ans = max(ans, l + 1 + r)
# print(min(ans, n))









# used = False
# prev = 0
# max1 = 0
# last_index = 0
# a = 0
# for i in range(len(nums)-1):
#     if nums[i] > nums[i+1]:
#         if prev < nums[i+1]:
#             if used == False:
#                 used = True
#             max1 = max(max1,a + (i - last_index))
#             a = i - last_index
#         else:
#             used = True
#         last_index = i








'''nums = [-5,7,0]
for i in range(len(nums)):
    nums[i] = abs(nums[i])
nums.sort()
a = nums[-1]
b = nums[-2]
c = 10 ** 5
ans = a * b * c
print(ans)
'''






'''hamsters = ".HH.H.H.H.."
arr = []
for i in range(len(hamsters)):
    if hamsters[i] == "H":
        arr.append(i)
last_check  = False
# print(arr)
found = True
ans = 0
for i in range(1,len(arr)):
    if arr[i] - arr[i - 1] == 2:
        ans += 1
        found = True
        last_check = False
    elif arr[i] - arr[i-1] < 2:
        if found == False:
            print(-1)
            break
        else:
            found = False
            if i == 1 and arr[i-1] != 0:
                ans += 1
            if i == 1 and arr[i-1] == 0:
                print(-1)
                break
            if last_check == True:
                ans += 1
        last_check = False
    else:
        last_check = True
        ans += 1
        found = True
print(ans)
print(arr)
if found == False and arr[-1] == len(hamsters) - 1:
    print(-1)
elif found == False:
    ans += 1
if last_check == True:
    ans += 1
print(ans)
'''






# hamsters = "H..H"
# ans = 0
# # i = 0
# j = 0
# last = 0
# found = False











'''s = "abc"
list1 = [s[0]]
str1 = "abcdefghijklmnopqrstuvwxyz"
hash1 = {}
for i in range(len(str1)):
    a = str1[i - 1]
    if i == len(str1) - 1:
        b = str1[0]
    else:
        b = str1[i+1]
    hash1[str1[i]] = [a,b]
# print(hash1)
for i in range(1,len(s)):
    if list1 and (hash1[s[i]][0] == list1[-1] or hash1[s[i]][1] == list1[-1]):
        list1.pop()
    elif list1 and (hash1[s[i]][0] == s[i] or hash1[s[i]][1] == s[i]):
        pass
    else:
        list1.append(s[i])
        # print(list1)
print(list1)'''

# print(hash1)








'''items = [[6,2],[2,6],[3,4]]
budget = 9
t = []
n = len(items)
min_price = float('inf')
for i in range(n+1):
    list1 = []
    for j in range(budget + 1):
        list1.append(-1)
    t.append(list1)
copies = [0] * n
for i in range(n):
    min_price = min(min_price,items[i][1])
    copy = 0
    for j in range(n):
        if i == j:
            continue
        else:
            if items[j][0] % items[i][0] == 0:
                copy += 1
    copies[i] = copy

for b in range(budget+1):
    t[0][b] = b//min_price

for i in range(1,n+1):
    for b in range(0,budget+1):
        price = items[i-1][1]
        take = 0
        if price <= b:
            take = copies[i-1] + t[i-1][b-price]
        skip = t[i-1][b]
        t[i][b] = max(take,skip)
print(t[n][budget])'''


# def solve(n,budget, minprice, items, copies):
#     if n == 0:
#         return budget//minprice
#     if t[n][budget] != -1:
#         return t[n][budget]
#
#     take = 0
#     price = items[n-1][1]
#     if price <= budget:
#         take = 1 + copies[n-1] + solve(n-1,budget-price, minprice,items, copies)
#     skip = solve(n-1,budget, minprice,items, copies)
#     a = max(take,skip)
#     t[n][budget] = a
#     return t[n][budget]
#
# for i in range(n):
#     min_price = min(min_price,items[i][1])
#     copy = 0
#     for j in range(n):
#         if i == j:
#             continue
#         else:
#             if items[j][0] % items[i][0] == 0:
#                 copy += 1
#     copies[i] = copy
# print(solve(n,budget,min_price,items,copies))






'''n = 1
compare = 10
alice = False
while compare <= n:
    n = n - compare
    compare -= 1
    if alice == True:
        alice = False
    else:
        alice = True
print(alice)'''







'''nums = [3,3,3]
n = len(nums)
base = max(nums) + 1
result = n
l = 1
r = n
mod = 10 ** 9 + 7
def check(nums,size,base):
    hash1 = {}
    i = 0
    j = 0
    hash_cal = 0
    p = base ** (size -1)
    while j < len(nums):
        hash_cal = ((hash_cal * base) + nums[j]) % mod
        if j - i + 1 < size:
            j += 1
        else:
            if hash_cal not in hash1:
                hash1[hash_cal] = 1
            else:
                hash1[hash_cal] += 1
                hash_cal = (hash_cal - (nums[i] * p) % mod + mod) % mod
            i = i + 1
            j = j + 1
    for value in hash1.values():
        if value == 1:
            return True
    return False

while l <= r:
    mid = (l + r)//2
    if check(nums,mid,base):
        print(mid)
        result = mid
        r = mid - 1
    else:
        l = mid + 1
print(result)'''












'''nums = [59,27,9,81,33]
max1 = max(nums)
nums.sort()
nums1 = nums.copy()
nums1[0] = max1
nums1[1] = max1
nums1.sort()
ans1 = abs(nums1[0] - nums1[-1])
nums2 = nums.copy()
nums2[-1] = max1
nums2[-2] = max1
nums2.sort()
ans2 = abs(nums2[0] - nums2[-1])
nums3 = nums.copy()
nums3[0] = max1
nums3[-1] = max1
nums3.sort()
ans3 = abs(nums3[0] - nums3[-1])
ans = min(ans1,ans2,ans3)
print(ans)'''





'''s = "00001111"
ans = 0
for i in range(0,len(s),2):
    if s[i] != s[i+1]:
        ans += 1
print(ans)'''



# count_zero = 0
# count_one = 0
# ans = 0
# last = ""
# for i in s:
#     if i == "1":
#         count_one += 1
#     elif i == "0":
#         count_zero += 1
#     if last:
#         if i == last:
#             last = i
#             # pass
#         else:
#             if i == "0":
#                 if count_one % 2 != 0:
#                     ans += 1
#                 last = "1"
#             else:
#                 if count_zero % 2 != 0:
#                     ans += 1
#                 last = "0"
#             count_zero = 0
#             count_one = 0
#     else:
#         last = i
#
# print(ans)






'''grid = [[1,1,1],
        [1,1,1]]
coloumsone = [0] * len(grid[0])
rowsone = [0] * len(grid)
for i in range(len(grid)):
    count_one = 0
    for j in range(len(grid[0])):
        if grid[i][j] == 1:
            count_one += 1
    rowsone[i] = count_one
for i in range(len(grid[0])):
    count_one = 0
    for j in range(len(grid)):
        if grid[j][i] == 1:
            count_one += 1
    coloumsone[i] = count_one
ans = [[0 for i in range(len(grid[0]))] for j in range(len(grid))]
for i in range(len(ans)):
    for j in range(len(ans[0])):
        diff = rowsone[i] + coloumsone[j] - (len(grid) - rowsone[i]) - (len(grid[0]) - coloumsone[j])
        ans[i][j] = diff
print(rowsone,coloumsone)
print(ans)
# print(ans)'''













'''points = [[1,3],[3,3],[5 ,3],[2,2]]
queries = [[2,3,1],[4,3,1],[1,1,2]]
ans = []
for i in range(len(queries)):
    a = queries[i][0]
    b = queries[i][1]
    radius = queries[i][2]
    count = 0
    for item in points:
        c = item[0]
        d = item[1]
        if a+radius >= c >= a - radius and b+radius <=
print(ans)'''






'''s = "00000000"
k = 3
while len(s) > k:
    count = 0
    sum1 = 0
    local = ""
    for i in range(len(s)):
        if count < k:
            sum1 += int(s[i])
            count += 1
        else:
            local += str(sum1)
            sum1 = 0
            count = 0
            sum1 += int(s[i])
            count += 1
        # print(sum1)
    if count != 0:
        local += str(sum1)
    # print(local)
    s = local
print(s)'''








'''garbage = ["MMM","PGM","GP"]
travel = [3,10]
ans = 0
campare = "PGM"
# campare_index = 0
temp = [0]
for i in travel:
    temp.append(temp[-1] + i)
# print(temp)
for campare_index in range(len(campare)):
    last = 0
    for i in range(len(garbage)):
        for j in range(len(garbage[i])):
            if garbage[i][j] == campare[campare_index]:
                # temp = []
                last = temp[i]
                ans += 1
            # ans += 1
    ans = ans + last
print(ans)
'''




# from collections import deque




'''cost1 = 5
cost2 = 4
costBoth = 15
need1 = 2
need2 = 3
total = 0
if costBoth > (cost1 + cost2):
    min1 = min(need1,need2)
    total = total + (min1 * cost1)
    total = total + (min1 * cost2)
    need1 -= min1
    need2 -= min1
else:
    min1 = min(need1,need2)
    total = total + (min1 * costBoth)
    need1 -= min1
    need2 -= min1
if need1:
    if costBoth > cost1:
        total = total + (cost1 * need1)
        need1 = 0
    else:
        total = total + (costBoth * need1)
        need1 = 0
if need2:
    if costBoth > cost2:
        total = total + ( cost2 * need2)
        need2 = 0
    else:
        total = total + (costBoth * need2)
        need2 = 0
print(total)'''

# while need1 and need2:
#     if costBoth > (cost1 + cost2):
#         total += cost1
#         total += cost2
#         need1 -= 1
#         need2 -= 1
#     else:
#         total += costBoth
#         need1 -= 1
#         need2 -= 1
# while need1:
#     if costBoth > cost1:
#         total += cost1
#         need1 -= 1
#     else:
#         total += costBoth
#         need1 -= 1
# while need2:
#     if costBoth > cost2:
#         total += cost2
#         need2 -= 1
#     else:
#         total += costBoth
#         need2 -= 1
# print(total)








'''n = 4
costs = [1, 2, 3, 4]
total = 0
dp = [float('inf')] * (len(costs) + 1)
# print(dp)
for i in range(len(costs)):'''





# last = 0
# for i in range(len(costs)-1):
#     if costs[i] <= costs[i+1]:
#         cal = (i+1 - last) ** (i+1 - last)
#         total = total + costs[i] + cal
#         last = i+1
# print(total)
# total = total + (costs[last]) + ((len(costs)) - last) ** ((len(costs)) - last)
# print(total)












'''grid = [[1,1,0,0],[0,0,1,0],[0,0,1,0],[0,0,0,1]]
count = 0
count = 0
for i in range(len(grid)):
    for j in range(len(grid[0])):
        if grid[i][j] == 1:
            communicate = False
            for k in range(len(grid[0])):
                if j != k and grid[i][k] == 1:
                    communicate = True
                    break
            if communicate:
                count += 1
            else:
                for k in range(len(grid)):
                    if i != k and grid[k][j] == 1:
                        count += 1
                        break
print(count)'''
















'''# from collections import deque
import heapq
servers = [3,3,2]
tasks = [1,2,3,2,1,2]
n = len(servers)
free_servers = []
for i in range(n):
    heapq.heappush(free_servers,(servers[i],i))
busy_servers = []
ans = [0] * len(tasks)
time = 0
for j in range(len(tasks)):
    time = max(j,time)
    while busy_servers and busy_servers[0][0] <= time:
        free_time, weight, index = heapq.heappop(busy_servers)
        heapq.heappush(free_servers,(weight,index))
    if not free_servers:
        time = busy_servers[0][0]
        while busy_servers and busy_servers[0][0] <= time:
            free_time,weight,index = heapq.heappop(busy_servers)
            heapq.heappush(free_servers,(weight,index))
    weight,index = heapq.heappop(free_servers)
    ans[j] = index
    free_time = time + tasks[j]
    heapq.heappush(busy_servers,(free_time,weight,index))
print(ans)
'''




'''n = 3
logs = [[1,3],[2,6],[1,5]]
x = 5
queries = [10,11]
logs.sort(key=lambda a:a[1])
sorted_quries = sorted((q,i) for i,q in enumerate(queries))
count = {}
ans = [0] * len(queries)

left = 0
right= 0
active = 0

for q, idx in sorted_quries:
    while right < len(logs) and logs[right][1] <= q:
        server = logs[right][0]
        if server not in count:
            count[server] = 0
        if count[server] == 0:
            active += 1

        count[server] += 1
        right += 1
    while left < len(logs) and logs[left][1] < q - x:
        server = logs[left][0]
        count[server] -= 1
        if count[server] == 0:
            active -= 1
        left += 1
    ans[idx] = n - active
print(ans)'''









'''matrix = [[1,2,3],[4,5,6],[7,8,9],[10,11,12]]
row1 = 2
col1 = 1
row2 = 0
col2 = 1
while True:

'''




'''nums = [1,2,3]
min1 = min(nums)
sum1 = 0
for item in nums:
    sum1 = sum1 + (item - min1)
print(sum1)'''








'''grid = [[0,1,0],[0,0,1],[1,0,0]]
m = len(grid)
n = len(grid[0])
mod = 10 ** 9 + 7
left = 1
up = 0
dp = [[[-1,-1] for i in range(n+1)]for _ in range(m+1)]
print(dp)
def solve(grid,i,j,camfrom,dp):
    if i >= m or j >= n:
        return 0
    if i == m-1 and j == n-1:
        return 1
    if dp[i][j][camfrom] != -1:
        return dp[i][j][camfrom] % mod
    if grid[i][j] == 1:
        if camfrom == left:
            dp[i][j][camfrom] = (solve(grid, i+1,j,up,dp)) % mod
            return dp[i][j][camfrom] % mod
        else:
            dp[i][j][camfrom] = (solve(grid,i,j+1,left,dp)) % mod
            return dp[i][j][camfrom] % mod
    total_path = 0
    total_path = (total_path + solve(grid,i,j+1,left,dp)) % mod
    total_path = total_path + solve(grid,i+1,j,up,dp) % mod
    dp[i][j][camfrom] = (total_path) % mod
    return dp[i][j][camfrom]
print(solve(grid,0,0,left,dp))'''




'''grid = [[1,2],[3,4]]
m = len(grid)
n = len(grid[0])

dp = [set() for i in range(n)]
# print(dp)
dp[0].add(grid[0][0])
for i in range(m):
    for j in range(n):
        if i == 0 and j == 0:
            continue
        value = grid[i][j]
        reachable = dp[j] | (dp[j-1] if j > 0 else set())
        # print(reachable)
        dp[j] = {k ^ value for k in reachable}
print(dp)
print(min(dp[-1]))
'''








'''m = 1
n = 4
grid = []
for i in range(m):
    list1 = []
    for j in range(n):
        list1.append("#")
    grid.append(list1)
i = 0
j = 0
while True:
    if j < m:
        grid[j][i] = "."
        j = j + 1
    else:
        if i < n:
            grid[j-1][i] = "."
            i = i + 1
        else:
            break
print(grid)
ans = []
for item in grid:
    ans.append("".join(item))
print(ans)








grid = [[0,2,1,0,0],[0,5,0,0,5],[0,0,1,0,0],[0,1,4,7,0],[0,2,0,0,8]]
k = 5
count = 0
m = len(grid)
n = len(grid[0])
def dfs(grid,r,c):
    if r < 0 or r >= m or c < 0 or c >= n:
        return 0
    if grid[r][c] == 0:
        return 0
    sum1 = grid[r][c]
    grid[r][c] = 0
    left = dfs(grid,r,c-1)
    right = dfs(grid,r,c+1)
    up = dfs(grid,r-1,c)
    down = dfs(grid,r+1,c)
    return sum1 + left + right + up + down
for i in range(m):
    for j in range(n):
        if grid[i][j] != 0:
            sum1 = 0
            a = dfs(grid,i,j)
            # print(a)
            if a % k == 0:
                count += 1

print(count)'''


'''grid = [[1,1,1,1,1,1,1,0],[1,0,0,0,0,1,1,0],[1,0,1,0,1,1,1,0],[1,0,0,0,0,1,0,1],[1,1,1,1,1,1,1,0]]
m = len(grid)
n = len(grid[0])
count = 0
def dfs(grid,r,c):
    if r >= m or c >= n or r < 0 or c < 0:
        return False
    if grid[r][c] == 1:
        return True
    grid[r][c] = 1
    left = dfs(grid,r,c-1)
    right = dfs(grid,r,c+1)
    up = dfs(grid,r-1,c)
    down = dfs(grid,r+1,c)
    return left and right and up and down

for i in range(m):
    for j in range(n):
        if grid[i][j] == 0:
            if dfs(grid,i,j) == True:
                count+=1
print(count)'''








# nums = [0,3,2,1]







'''nums = [1,0,2,3]
zero = nums.index(0)
def check(step):
    for i in range(len(nums)):
        prev = (zero + (i-1) * step ) % len(nums)
        curr = (zero + i * step) % len(nums)

        if nums[prev] > nums[curr]:
            return False
    return True
ans = float('inf')
if check(1):
    ans = min(ans,zero)
    ans = min(ans , len(nums) - zero + 2)
if check(-1):
    ans = min(ans, zero + 2)
    ans = min(ans, len(nums) - zero)
if ans == float('inf'):
    return -1'''




# depth = False
# high = False
# flag = False
# find = 0
# for i in range(1,len(nums)-1):
#     if nums[i-1] >= nums[i] < nums[i+1] or nums[i-1] > nums[i] <= nums[i+1]:
#         if flag == False:
#             flag = True
#         else:
#             print(-1)
#             break
#         depth = True
#         find = i
#     if nums[i-1] <= nums[i] > nums[i+1] or nums[i-1] < nums[i] >= nums[i+1]:
#         if flag == False:
#             flag = True
#         else:
#             print(-1)
#             break
#         high = True
#         find = i
# print(depth)
# if flag == False:
#     if nums[0] > nums[-1]:
#         print(1)
#     else:
#         print(0)
# ans = float('inf')
# if depth:
#     if nums[-1] <= nums[0]:
#         ans = min(find,(len(nums)-1)-find)
#     else:
#         print(-1)
#
# if high:
#     if nums[-1] >= nums[0]:
#         ans = (min(find,(len(nums)-1)-find)) + 1
#     else:
#         print(-1)
# print(ans)









'''s = "edc"

def issorted(str1):
    sorted_str1 = sorted(str1)
    for i in range(len(str1)):
        if sorted_str1[i] == str1[i]:
            pass
        else:
            return False
    return True


def check(str1):
    if issorted(str1) is True:
        return 0
    min_char = "z"
    max_chr = "a"
    for i in range(len(str1)):
        min_char = min(min_char,str1[i])
        max_chr = max(max_chr,str1[i])
    if min_char == str1[0] or max_chr == str1[-1]:
        return 1
    max_mid = "z"
    min_mid = "a"
    for i in range(1,len(str1)-1):
        print("jsj")
        max_mid = min(max_mid,str1[i])
        print(max_mid)
        min_mid = max(min_mid,str1[i])
    if str1[0] > max_mid and str1[-1] < min_mid:
        return 3
    else:
        return 2

check(s)'''










'''nums = [7,6,5]
sortable_array = nums.copy()
sortable_array.sort()

n = len(nums)
result =0
def find_lps(pattern):
    m = len(pattern)
    lps = [0] * m
    lenght = 0
    i = 1
    while i < m:
        if pattern[i] == pattern[lenght]:
            lenght += 1
            lps[i] = (lenght)
            i = i + 1
        else:
            if lenght != 0:
                lenght = lps[lenght - 1]
            else:
                lps[i] = 0
                i = i + 1
    return lps
def check(pattern,text):
    m = len(pattern)
    n = len(text)
    lps = find_lps(pattern)
    find = False
    i = 0
    j = 0
    while i < n:
        if pattern[j] == text[i]:
            i = i + 1
            j = j + 1
        if j == m:
            return True
        elif i < n and pattern[j] != text[i]:
            if j != 0:
                j = lps[j-1]
            else:
                i = i + 1
    return False
for k in range(1,n+1):
    if n % k != 0:
        continue
    # flag = True
    for l in range(0, n, k):
        vect_sort1 = sortable_array[l:l+k]
        vect_actual1 = nums[l:l+k]
        # print(vect_sort1,vect_actual1,"jsigd")
        if check(vect_sort1,vect_actual1 + vect_actual1) is False:
            # flag = True
            break
    else:
        result += k
print(result)'''


# a = "".join(["q","a"])
# print(a)











'''nums = [100,4,200,1,3,2]
set1 = set(nums)
max_len = 1
for i in set1:
    if i - 1 not in set1:
        s = i
        count = 1
        while s + 1 in set1:c
            s = s + 1
            count += 1
        max_len = max(max_len,count)
print(max_len)'''











# nums = [1,2,5,2,3]
# target = 2
# left = 0
# right = len(nums) - 1
# while left <= right:
#     mid = (left + right)//2
#     if nums[mid] < target:
#         left = mid + 1
#     elif nums[mid] > target:
#         right = mid - 1
#     else:







'''nums = [3,4,5,1,2]
n = len(nums) + 1
mod = 10 ** 9 + 7
pt = []
for i in range(n):
    list1 = [1 for j in range(i+1)]
    if list1 != []:
        pt.append(list1)
    for k in range(1,i):
        pt[i][k] = (pt[i-1][k-1] + pt[i-1][k]) % mod

def solve(nums):
    n = len(nums)
    if n < 3:
        return 1
    root = nums[0]
    left_array = []
    right_arry = []
    for i in range(1,n):
        if nums[i] < root:
            left_array.append(nums[i])
        else:
            right_arry.append(nums[i])
    x = solve(left_array) % mod
    y = solve(right_arry) % mod
    z = ((pt[n-1][len(left_array)] )% mod)
    return (((x*y) % mod) * z) % mod

print(solve(nums) % mod)
'''





'''nums = [18,43,34,16]
list1 = []
# hash1 = {}
for i in range(len(nums)):
    a = 0
    for j in str(nums[i]):
        a = a + int(j)
    b = []
    list1.append([a,nums[i],i])
    # hash1[nums[i]] = i
list1.sort()
count = 0
set1 = set()
for i in range(len(list1)):
    if list1[i][2] == i or i in set1:
        continue
    j = i
    cycle_count =0
    while j not in set1:
        set1.add(j)
        j = list1[j][2]
        cycle_count += 1
    count += cycle_count
        # set1.add(hash1[a])
print(count)
# print(count//2)'''







'''str1 = "001011"
ans = [0] * len(str1)
for i in range(len(str1)):
    for j in range(len(str1)):
        if str1[j] == "1":
            check1 = abs(i-j)
            ans[i] += check1
print(ans)
class Solution:
    def minOperations(self, boxes: str) -> list[int]:
        res=[0]*len(boxes)
        balls,moves=0,0
        for i in range(len(boxes)):
            res[i]=balls+moves
            moves=moves+balls
            balls+=int(boxes[i])
        balls,moves=0,0
        for i in reversed (range (len(boxes))):
            res[i]+=balls+moves
            moves=moves+balls
            balls+=int(boxes[i])
        return res
'''





'''nums = 1
sum = 10
ans = ""
while sum >= 9:
    ans = ans + "9"
    sum -= 9
if sum > 0:
    ans = ans + str(sum)
while len(ans) < nums:
    ans = ans + "0"
print(ans)'''





'''num = 151027
sum = 1359250
str1 = "1"
range1 = num - 1
while range1:
    str1 += "0"
    range1 -= 1
max_square = 0
ans = 0
while len(str1) <= num:
    check_square = 0
    check_sum = 0
    str_ans = ""
    for i in range(len(str1)):
        check_sum += int(str1[i])
        str_ans = str_ans + str1[i]
        check_square = check_square + (int(str1[i]) * int(str1[i]))
    if check_sum == sum:
        if max_square < check_square:
            ans = str_ans
            max_square = check_square
    str1 = int(str1)
    str1 = str1 + 1
    str1 = str(str1)
print(ans)'''










'''nums = [1,-1,2,-2,3,-3]
for i in range(len(nums)):
    if nums[i] < 0:
        nums[i] = -(nums[i])
nums.sort()
i =0
j = len(nums) - 1
ans = 0
while i < j:
    ans = ans + (nums[j] * nums[j])
    ans = ans - (nums[i] * nums[i])
    j = j - 1
    i = i + 1
# print(i,j)
if i == j:
    ans = ans + (nums[j] * nums[j])
print(ans)'''













'''nums = [2,6,5,8]
k = 2
frequency_count = [0] * 32
for item in nums:
    bin1 = str(bin(item))[2:]
    bin1 = bin1[::-1]
    for i in range(len(bin1)):
        if bin1[i] == "1":
            frequency_count[i] += 1
ans = 0
while k:
    str1 = ""
    found = False
    for j in range(len(frequency_count)-1,-1,-1):
        if frequency_count[j] != 0:
            found = True
        if frequency_count[j] != 0:
            frequency_count[j] -= 1
            str1 = str1 + "1"
        else:
            if found == True:
                str1 = str1 + "0"
    k = k - 1
    a = 0
    if str1 != "":
        a = int(str1,2)
    ans = ans + (a * a)
print(ans)
'''










'''from collections import deque
grid = [[2,1,1],[1,1,0],[0,1,1]]
direction = [[0,1],[0,-1],[1,0],[-1,0]]
dque1 = deque()
m = len(grid)
n = len(grid[0])
freshcount = 0
for i in range(m):
    for  j in range(n):
        if grid[i][j] == 2:
            dque1.append([i,j])
        else:
            if grid[i][j] == 1:
                freshcount += 1
if freshcount == 0:
    print(0)
    # return
minutes = 0
while dque1:
    N = len(dque1)
    while N:
        curr = dque1.popleft()
        i = curr[0]
        j = curr[1]
        for dir in direction:
            new_i = i + dir[0]
            new_j = j + dir[1]
            if new_i >= 0 and new_i < m and new_j >= 0 and new_j < n and grid[new_i][new_j] == 1:
                grid[new_i][new_j] = 2
                dque1.append([new_i,new_j])
                freshcount -= 1
        N -= 1

    minutes += 1

print(minutes - 1)'''











'''nums1 = [1,4,10,12]
nums2 = [5,8,6,9]
k1 = 2
k2 = 2
diff_array = []
for i in range(len(nums1)):
    a = abs(nums1[i] - nums2[i])
    diff_array.append(a)
# max_valu1 = max(diff_array)
if max(diff_array) == 0:
    # return
    print(0)
counting_array = [0] * (max(diff_array)+ 1)
full_k = k1 + k2
for item in diff_array:
    counting_array[item] += 1
print(counting_array)
prev = 0
for i in range(len(counting_array)-1, -1, -1):
    counting_array[i] = counting_array[i] + prev
    scope = min(full_k,counting_array[i])
    # a = counting_array[i] - scope
    counting_array[i] = counting_array[i] - scope
    full_k -= scope
    prev = scope
# print(counting_array)
ans = 0
for i in range(len(counting_array)):
    a = counting_array[i] * i
    ans = ans + (a * i)
print(ans)'''






#
# import heapq
# nums1 = [7,5,0,12,14]
# nums2 = [7,5,0,12,14]
# k1 = 2
# k2 = 9
# diff_array = []
# for i in range(len(nums1)):
#     a = abs(nums1[i] - nums2[i])
#     if a != 0:
#         diff_array.append(-a)
# full_k = k1 + k2
# heapq.heapify(diff_array)
# while diff_array and full_k > 0:
#     pop1 = -(heapq.heappop(diff_array))
#     pop1 -= 1
#     full_k -= 1
#     if pop1 != 0:
#         break
#         heapq.heappush(diff_array,-(pop1))
# ans = 0
# while diff_array:
#     num1 = -(heapq.heappop(diff_array))
#     ans = ans + (num1 * num1)
# print(ans)














# from collections import deque
# nums = [1, 3, -1, -3, 5, 3, 6, 7]
# k = 3
# dq = deque()
# ans = []
# for i in range(len(nums)):
#     while dq and dq[0] < (i - k) + 1:
#         dq.popleft()
#     while dq and nums[dq[-1]] <= nums[i]:
#         dq.pop()
#     dq.append(i)
#     if i > k - 1:
#         ans.append(nums[dq[0]])
# print(ans)





'''import heapq

nums = [1,-1]
k = 1
heap = []
ans = []
for i in range(len(nums)):
    heapq.heappush(heap,[-nums[i],i])
    if len(heap) >= k:
        pop1 = heapq.heappop(heap)
        while True:
            if (i - (k - 1)) <= pop1[1] <= i:
                break
            pop1 = heapq.heappop(heap)
        ans.append(-(pop1[0]))
        heapq.heappush(heap,pop1)
        # print(heap)
print(ans)'''







'''s = "()())()"
# set1 = set()
def solve(i,curr,count,s,maxlen,set1):
    if count < 0:
        return
    if i == len(s):
        if count == 0:
            if len(curr) > maxlen:
                maxlen = len(curr)
                # set1.clear()
            if len(curr) == maxlen:
                # print(curr)
                set1.add(tuple(curr))
        return
    if s[i] != "(" and s[i] != ")":
        curr.append(s[i])
        solve(i+1, curr,count,s,maxlen,set1)
        curr.pop()
    else:
        curr.append(s[i])
        if s[i] == "(":
            solve(i+1,curr, count + 1, s, maxlen, set1)
        else:
            solve(i+1,curr, count - 1,s, maxlen, set1)
        curr.pop()
        solve(i+1,curr, count,s ,maxlen, set1)
    print(set1)
i = 0
set1 = set()
solve(i,[],0,s,0,set1)
max1 = 0
for item in set1:
    max1 = max(max1,len(item))
ans = []
for item in set1:
    if max1 == len(item):
        ans.append(item)
ans1 = []
for item in ans:
    a = "".join(item)
    ans1.append(a)
print(ans1)'''

# print(max1)










'''s = "()()()()()()()(((())))"
sum1 = 0
def solve(str1):
    sum1 = 0
    count_left = 0
    count_right = 0
    start = 0
    for i in range(len(str1)):
        if str1[i] == "(":
            count_left += 1
        else:
            count_right += 1
        if count_left == count_right:
            if i - start == 1:
                sum1 = sum1 + 1
                start = i + 1
                # return 1
            else:
                a = solve(str1[(start+1): i])
                sum1 = sum1 + (2 * a)
                start = i+1
    return sum1
print(solve(s))'''


# solve(s,sum1)





'''s = "(()    )"
sum1 = 0
def solve(str1,sum1):
    if len(str1) == 2:
        return 1
    stack = []
    start = 0
    for i in range(len(str1)):
        if str1[i] == "(":
            stack.append("(")
        else:
            stack.pop()
        if stack == []:
            a = solve(str1[start:i+1],sum1)
            start = i + 1
            if a == 1:
                sum1 += 1
            else:
                sum1 = sum1 + (2 * a)
            return sum1
solve(s,sum1)'''














'''s = "()"
stack = []
star_count = 0
for i in range(len(s)):
    if s[i] == "(":
        stack.append("(")
    elif stack and stack[-1] == "(":
        stack.pop()
    else:
        stack.append("")'''






'''s = "(()"
left = 0
right = 0
max_len = 0
for i in range(len(s)):
    if s[i] == "(":
        left += 1
    else:
        right += 1
    if left < right:
        left = 0
        right = 0
    elif left == right:
        max_len = max(max_len,right * 2)
left = 0
right = 0
for i in range(len(s)-1,-1,-1):
    if s[i] == "(":
        left += 1
    else:
        right += 1
    if left > right:
        left = 0
        right = 0
    elif left == right:
        max_len = max(max_len,right * 2)
print(max_len)'''


'''s = "(()"
stack = [-1]
max_len = 0
for i in range(len(s)):
    if s[i] == "(":
        stack.append(i)
    else:
        stack.pop()
        if not stack:
            stack = [i]
        max_len = max(max_len,i-stack[-1])
print(max_len)'''




# open_count = 0
# close_count = 0
# for i in range(len(s)):
#     if s[i] == "(":
#         open_count += 1
#     else:
#         close_count += 1
# min1 = min(open_count,close_count)
# ans = min1 + min1
# print(ans)






'''n = 1
ans = []
def solve(n,str1):
    if len(str1) == n:
        ans.append(str1)
        return
    if str1 != "":
        if str1[-1] == "0":
            solve(n,str1 + "1")
        elif str1[-1] == "1":
            solve(n,str1 + "1")
            solve(n,str1 + "0")
    else:
        solve(n,str1 + "0")
        solve(n,str1 + "1")
    return
solve(n,"")
print(ans)'''




'''n = 3
ans = []
def solve(curr, open_count, closed_count):
    if len(curr) == 2 * n:
        ans.append(curr)
        return
    print(curr,"first",open_count,closed_count)
    if open_count < n:
        solve(curr + "(", open_count + 1, closed_count)
    print(curr,open_count,closed_count)
    if closed_count < open_count:
        solve(curr + ")", open_count, closed_count + 1)
    return


curr = ""
open_count = 0
closed_count = 0
a = solve(curr, open_count, closed_count)
print(ans)'''




'''matches = [[1,3],[2,3],[3,6],[5,6],[5,7],[4,5],[4,8],[4,9],[10,4],[10,9]]
hash1 = {}
for i in range(len(matches)):
    b = matches[i][1]
    if b not in hash1:
        hash1[b] = 1
    else:
        hash1[b] += 1
# print(hash1)
ans = []
for i in range(len(matches)):
    if matches[i][0] not in hash1:
        ans.append(matches[i][0])
ans1 = []
for key, value in hash1.items():
    if value == 1:
        ans1.append(key)

set1 = set(ans)
set2 = set(ans1)
ans = list(set1)
ans1 = list(set2)
print(ans,ans1)
'''














'''seq = "()(())()"
ans = []
a = []
b = []
for i in range(len(seq)):
    if len(a) <= len(b):
        if a and a[-1] != seq[i]:
            a.pop()
            ans.append(0)
        elif a == [] and seq[i] == ")":
            b.append(")")
            ans.append(1)
        else:
            a.append(seq[i])
            ans.append(0)
    else:
        ans.append(1)
        if b and b[-1] != seq[i]:
            b.pop()
        else:
            b.append(seq[i])
print(ans)
'''







'''seq = "(()())"
ans = []
a = []
b = []
for i in range(len(seq)):
    if len(a) <= len(b):
        # print("jbdsjb")
        if a and a[-1] != seq[i] and a[-1] == "(" and seq[i] == ")":
            a.pop()
            ans.append(0)
        elif a == [] and seq[i] == "(":
            a.append(seq[i])
            ans.append(0)
        elif seq[i] == ")":
            if b and b[-1] != seq[i]:
                b.pop()
            b.append(seq[i])
            ans.append(1)
        else:
            a.append("(")
            ans.append(0)
    else:
        if b and b[-1] != seq[i]:
            b.pop()
            print("jds")
            ans.append(1)
        else:
            b.append(seq[i])
            ans.append(1)
    print(a,b)
print(ans)'''










'''grid = [["(","("],[")","("],["(","("],["(","("]]
m = len(grid)
n = len(grid[0])
if (m + n - 1) % 2 ==1:
    # return
    print(False)
if grid[0][0] == ")" or grid[m-1][n-1] == "(":
    # return
    print(False)
dp = [[[-1 for _ in range(201)] for _j in range(101)]for _i in range(101)]
def solve(i,j,open_count,grid):
    if grid[i][j] == "(":
        open_count += 1
    else:
        open_count -= 1
    if open_count < 0:
        return False
    if dp[i][j][open_count] != -1:
        return dp[i][j][open_count]
    if i == m - 1 and j == n-1:
        dp[i][j][open_count] = open_count == 0
        return dp[i][j][open_count]
    if i + 1 < m:
        if solve(i+1,j,open_count,grid):
            dp[i][j][open_count] = True
            return dp[i][j][open_count]
    if j+1 < n:
        if solve(i,j+1,open_count,grid):
            dp[i][j][open_count] = True
            return dp[i][j][open_count]
    dp[i][j][open_count] = False
print(solve(0,0,0,grid))
# print(dp)'''






'''s = "leetcode"
hash1 = {}
list1 = [""] * len(s)

for i in range(len(s)):
    if s[i] in {"a","e","i","o","u"}:
        if s[i] not in hash1:
            hash1[s[i]] = 1
        else:
            hash1[s[i]] += 1
    else:
        list1[i] = s[i]
list_hash2 = []
for item in hash1.items():
    list_hash2.append(list(item))
for i in range(len(list_hash2)):
    for j in range(len(list_hash2)-i-1):
        if list_hash2[j][1] < list_hash2[j+1][1]:
            # print(list_hash2)
            list_hash2[j],list_hash2[j+1] = list_hash2[j+1], list_hash2[j]
list_hash2.reverse()
for i in range(len(list1)):
    if list1[i] == "":
        if list_hash2[-1][1] != 0:
            list1[i] = list_hash2[-1][0]
            list_hash2[-1][1] -= 1
        else:
            list_hash2.pop()
            list1[i] = list_hash2[-1][0]
            list_hash2[-1][1] -= 1
print(list1)

print(list_hash2)'''







'''s = "a(ba)"
stack = []
for i in range(len(s)):
    if s[i] == ")":
        temp = ""
        while stack[-1] != "(":
            temp = stack[-1] + temp
            stack.pop()
        stack.pop()
        temp2 = ""
        for item in temp:
            temp2 = item + temp2
        stack.append(temp2)
    else:
        stack.append(s[i])
ans = ""
for item2 in stack:
    ans += item2
print(ans)
'''







'''s = "(ed(et(oc))(ab)el)"
stack = []
ans = ""
i = 0
while i < len(s):
    if ans == "":
        if s[i] == ")":
            while stack[-1] != "(":
                ans = stack[-1] + ans
                stack.pop()
            stack.pop()
        else:
            stack.append(s[i])
        i = i + 1
    else:
        while s[i] != ")":
            ans = ans + s[i]
            i = i + 1
        i = i + 1
        while stack[-1] != "(":
            ans = stack[-1] + ans
            stack.pop()
        stack.pop()
    temp = ""
    for item in ans:
        temp = item + temp
    ans = temp
print(ans)
# print(i)'''





'''s = "(a)(a)(a)aaa"
knowledge = [["a","yes"]]
hash1 = {}
ans = ""
for item in knowledge:
    a = item[0]
    a = "("+a + ")"
    b = item[1]
    hash1[a] = b
print(hash1)
str1 = ""
for i in range(len(s)):
    if s[i] == "(" or str1 != "":
        str1 += s[i]
    if s[i] == ")":
        if str1 in hash1:
            ans += hash1[str1]
        else:
            ans += "?"
        str1 = ""
    if str1 == "" and s[i] != ")":
        ans += s[i]
print(ans)'''













# a = 18
# b =
# 6
# while b:
#     a,b = b,a%b
# print(a)









# s = "ssssss"
# count = 0
# set1 = set()
# for i in range(len(s)):
#     if s[i] not in set1:
#         set1.add(s[i])
#     else:
#         count += 1
#         set1 = set()
#         set1.add(s[i])
# if set1 != set():
#     count += 1
# print(count)







'''nums = [4,3,2,7,8,2,3,1]
i = 1
while (i - 1) < len(nums):
    if i == nums[i-1]:
        i = i + 1
    elif nums[i-1] == nums[nums[i-1]-1]:
        i = i + 1
    else:
        nums[nums[i-1]-1],nums[i-1] = nums[i-1],nums[nums[i-1]-1]
# print(nums)
n = len(nums)
ans = []
for i in range(1,n+1):
    if i == nums[i-1]:
        pass
    else:
        ans.append(nums[i-1])
print(ans)'''










'''s = "ABB"
k = 1
max1 = 0
for i in range(27):
    count_k = 0
    m = 0
    n = 0
    while n < len(s):
        if s[n] != chr(65+i):
            if k > count_k:
                count_k += 1
                n = n + 1
            else:
                max1 = max((n)-m,max1)
                if s[m] != chr(65 + i):
                    count_k -= 1
                    m = m + 1
                else:
                    m = m + 1
        else:
            n = n + 1
    max1 = max((n)-m,max1)
print(max1)'''






'''radius = 1
xCenter = 0
yCenter = 1
x1 = -3
y1 = 0
x2 = -1
y2 = 1
if (x1 <= (xCenter+radius)) and x1 > x2 :
    pass
elif x2 >=  xCenter - radius and x2 < 0:
    pass
else:
    print(False)
if (y1 <= (yCenter + radius)) and y1 > y2:
    pass
elif y2 >= yCenter - radius and y2 < 0:
    pass
else:
    print(False)'''





# if x2 + radius <= xCenter:
#     print(True)
# elif xCenter + radius >= x1:
#     print(True)
# elif y2 + radius <= yCenter:
#     print(True)
# elif yCenter + radius >= y1:
#     print(True)
# else:
#     print(False)






'''arr = [3,3,3]
target = 6
n = len(arr)
best_so_far = float('inf')
best_ending_before = [float('inf')] * n   # best window length fully ending at or before index i
ans = float('inf')

sum1 = 0
i = 0
for j in range(n):
    sum1 += arr[j]
    while sum1 > target:
        sum1 -= arr[i]
        i += 1
    if sum1 == target:
        count_lenght = j - i + 1
        if count_lenght < best_so_far:
            best_so_far = count_lenght
        if i > 0 and best_ending_before[i - 1] != float('inf'):
            total = count_lenght + best_ending_before[i - 1]
            if total < ans:
                ans = total
    best_ending_before[j] = best_so_far
print(ans)'''


# arr = [3,3,3,3]
# target = 6
#
# subarrays = []
#
# i = 0
# j = 0
# sum1 = 0
# count_lenght = 0
# last = False
# while j < len(arr):
#     if sum1 < target:
#         sum1 += arr[j]
#         j += 1
#         count_lenght += 1
#     elif sum1 > target:
#         sum1 -= arr[i]
#         i += 1
#         count_lenght -= 1
#     else:
#         subarrays.append((i, j - 1, count_lenght))
#         sum1 -= arr[i]
#         i += 1
#         count_lenght -= 1
# if sum1 == target:
#     subarrays.append((i, j - 1, count_lenght))
# # if last == True:
# #     sum1 -= arr[i]
# #     count_lenght -= 1
# #     subarrays.append((i+1, j - 1, count_lenght))
#
#
# print(subarrays)
#
# min_length = float('inf')
#
# for x in range(len(subarrays)):
#
#     start1 = subarrays[x][0]
#     end1 = subarrays[x][1]
#     length1 = subarrays[x][2]
#
#     for y in range(x + 1, len(subarrays)):
#
#         start2 = subarrays[y][0]
#         end2 = subarrays[y][1]
#         length2 = subarrays[y][2]
#
#         # Non-overlapping
#         if end1 < start2 or end2 < start1:
#
#             total = length1 + length2
#
#             if total < min_length:
#                 min_length = total
#
#
# if min_length == float('inf'):
#     print(-1)
# else:
#     print(min_length)




'''arr = [3, 3, 3,3]
target = 6

min_lenght1 = float('inf')
min_lenght2 = float('inf')

count_lenght = 0
sum1 = 0

i = 0
j = 0

prev_end = -1


while j < len(arr):

    if sum1 < target:
        sum1 += arr[j]
        j += 1
        count_lenght += 1

    elif sum1 > target:
        sum1 -= arr[i]
        i += 1
        count_lenght -= 1

    else:
        # We found one valid subarray
        start = i
        end = j - 1
        length = count_lenght

        # First valid subarray
        if min_lenght1 == float('inf'):
            min_lenght1 = length
            prev_end = end

        # Current subarray does not overlap with previous one
        elif start > prev_end:
            if length < min_lenght1:
                min_lenght2 = min_lenght1
                min_lenght1 = length
                prev_end = end

            elif length < min_lenght2:
                min_lenght2 = length

        # Move window forward
        sum1 = 0
        count_lenght = 0

        i = i + 1
        j = i


if min_lenght1 != float('inf') and min_lenght2 != float('inf'):
    print(min_lenght1 + min_lenght2)
else:
    print(-1)'''





'''arr = [3,3,3]
target = 6
min_lenght1 = float('inf')
min_lenght2 = float('inf')
count_lenght = 0
prev = 0
sum1 = 0
i = 0
j = 0
while j < len(arr):
    if sum1 < target:
        sum1 += arr[j]
        j = j + 1
        count_lenght += 1
    elif sum1 > target:
        sum1 -= arr[i]
        if i < j:
            i = i + 1
        else:
            j = j + 1
        count_lenght -= 1
    else:
        if min_lenght1 >= count_lenght:
            if prev >= i:
                min_lenght1 = count_lenght
            else:
                min_lenght2 = min_lenght1
                min_lenght1 = count_lenght
                prev = (j) - 1
        elif min_lenght2 >= count_lenght > min_lenght1:
            min_lenght2 = count_lenght
            prev = (j) - 1
        j = i
        i = i + 1
        j = j + 1
        sum1 = 0
        count_lenght = 0
if sum1 == target:
    if min_lenght1 >= count_lenght:
        if prev >= i:
            min_lenght1 = count_lenght
        else:
            min_lenght2 = min_lenght1
            min_lenght1 = count_lenght
    elif min_lenght2 >= count_lenght > min_lenght1:
        min_lenght2 = count_lenght
print(min_lenght1,min_lenght2)'''







'''n = 3
ans = []
def solve(curr,open_count,closed_count):
    if len(curr) == 2*n:
        ans.append(curr)
        return
    if open_count < n:
        solve(curr + "(",open_count +1,closed_count)
    if closed_count < open_count:
        solve(curr + ")",open_count,closed_count+1)
    return
curr = ""
open_count = 0
closed_count  = 0
a = solve(curr,open_count,closed_count)'''

'''A = [[1,1,0],[0,1,0],[0,1,0]]
B = [[0,0,0],[0,1,1],[0,0,1]]
n = len(A)
max_ans = 0
def count_index(A,B,rowoff,colloff):
    count_now =0
    for i in range(n):
        for j in range(n):
            b_i = i + rowoff
            b_j = j + colloff
            if b_i < 0 or b_i >= n or b_j < 0 or b_j >= n:
                continue
            if A[i][j] == 1 and  B[b_i][b_j] == 1:
                count_now += 1
    return count_now
for rowoff in range(-n+1,n):
    for colloff in range(-n+1,n):
        current_count = count_index(A,B,rowoff,colloff)
        max_ans = max(max_ans,current_count)
print(max_ans)'''









'''score = [[10,6,9,1],[7,5,11,2],[4,8,3,15]]
k = 2
score.sort(key=lambda x : x[k],reverse=True)
print(score)'''





'''n = 1004590
n_str1 = str(n)
str1 = "999"
str2 = ""
list1 = []
for i in range(1,6):
    str2 = str2 + str1
    list1.append(str2)
ans = 0
for item in list1:
    if int(item) <= n:
        ans = ans + (n - int(item))
    else:
        break
print(ans)
'''







# print(1004590 - 999999)



# n = 1002
# ans = 0
# if n >= 1000:
#     ans = (n - 1000) + 1
# print(ans)
# c






'''s = "abc"
n = len(s)
M= (10 ** 9) + 7
dp = []
for i in range(2001):
    dp.append(-1)
prev = [0] * (n+1)
last_seen = [0] * 26
def solve(n):
    if n == 0:
        return 1
    if dp[n] != -1:
        return dp[n]
    total = (2*solve(n-1) + M) % M
    if prev[n] != 0:
        duplicates = solve(prev[n] - 1)
        total = (total - duplicates + M) % M
    dp[n] = total
    return dp[n]
for i in range(1,n+1):
    idx = ord(s[i-1]) - ord("a")
    prev[i] = last_seen[idx]
    last_seen[idx] = i
a = (solve(n)-1 + M) % M
print(a)'''





'''s = "rabbbit"
t = "rabbit"
dp = []'''









'''groupSizes = [2,1,3,3,3,2]
hash1 = {}
ans = []
for i in range(len(groupSizes)):
    if groupSizes[i] not in hash1:
        hash1[groupSizes[i]] = [i]
    else:
        hash1[groupSizes[i]].append(i)
    if len(hash1[groupSizes[i]]) == groupSizes[i]:
        ans.append(hash1[groupSizes[i]])
        hash1[groupSizes[i]] = []
print(ans)'''








'''nums = [6,3,2,0,4,10,5]
k = 1
max_value = [nums[0]]
min_value = [nums[-1]]
for i in range(len(nums)):
    a = max(nums[i],max_value[-1])
    max_value.append(a)
for i in range(len(nums)-1,-1,-1):
    b = min(nums[i],min_value[-1])
    min_value.append(b)
min_value.reverse()
max_value.pop(0)
min_value.pop()
print(max_value,min_value)
# j = 0
for i in range(len(max_value)):
    if (max_value[i] - min_value[i]) <= k:
        print(max_value[i],min_value[i])
        print(i)
        break
else:
    print(-1)'''






'''nums1 = [4,6]
min1 = float('inf')
for i in range(len(nums1)):
    min1 = min(min1,nums1[i])
if min1 % 2 != 0:
    print(True)
else:
    for i in range(len(nums1)):
        if nums1[i] % 2 != 0:
            print(False)
            break
    else:
        print(True)'''






'''n = 10
count = 0
for i in range(2,n+1):
    j = 2
    while i >= j * j:
        if i % j == 0:
            break
        j = j + 1
    else:
        count += 1
print(count)'''







'''num = 23
str1 = str(num)
check =  ""
for i in range(len(str1)):
    check += str1[i]
    if check == "1":
        print(False)
        break
        # return False
    else:
        j = 2
        while int(check) >= j * j:
            if int(check) % j == 0:
                print(False)
                break
            j = j + 1
        else:
            pass
check2 = ""
for i in range(len(str1)-1,-1,-1):
    check2 = str1[i] + check2
    if check2 == "1":
        print(False)
        break
    else:
        j = 2
        while int(check2) >= j * j:
            if int(check2) % j == 0:
                print(check2)
                print(False)
                break
            j = j + 1
        else:
            pass
print(True)'''








'''nums = [-87,60,-30,-67,74,55,76,-53]
min1 = float('inf')
max1 = float('-inf')
min1_index = 0
max1_index = 0
for i in range(len(nums)):
    if nums[i] > max1:
        max1 = nums[i]
        max1_index = i
    if nums[i] < min1:
        # print(nums[i])
        min1 = nums[i]
        min1_index = i
print(max1_index,min1_index)
from_front = float('inf')
if min1_index < max1_index:
    sum1 = (min1_index + 1)
    sum1 = sum1 + ((max1_index+1) - (min1_index+1))
    from_front = sum1
elif min1_index > max1_index:
    sum1 = (max1_index + 1)
    sum1 = sum1 +((min1_index+1) - (max1_index+1))
    from_front = sum1
from_back = float('inf')
if min1_index < max1_index:
    sum1 = len(nums) - max1_index
    cal1 = sum1
    sum1 = sum1 + ((len(nums) - min1_index) - cal1)
    from_back = sum1
elif min1_index > max1_index:
    sum1 = len(nums) - min1_index
    cal1 = sum1
    sum1 = sum1 + ((len(nums) - max1_index) - cal1)
    from_back = sum1
from_both_side = float('inf')
if min1_index < max1_index:
    sum1 = (min1_index + 1)
    sum1 = sum1 + (len(nums) - max1_index)
    from_both_side = sum1
elif min1_index > max1_index:
    sum1 = (max1_index + 1)
    sum1 = sum1 + (len(nums) - min1_index)
    from_both_side = sum1
min1 = float('inf')
if min1_index == max1_index:
    check1 = len(nums) - max1_index
    check2 = (max1_index + 1)
    min1 = min(check1,check2)
ans = min(from_front,from_back,from_both_side,min1)
print(ans)
'''






'''nums = [4,3,23,84,34,88,44,44,18,15]
limit = 3
nums1 = []
for i in range(len(nums)):
    a = [nums[i],i]
    nums1.append(a)
print(nums1)
nums1.sort()
print(nums1)
# j = 0
i = 1
while i < len(nums1):
    if i == 0:
        i = 1
    cal = (nums1[i][0] - nums1[i-1][0])
    if cal <= limit:
        if nums1[i-1][1] > nums1[i][1]:
            nums1[i-1][0],nums1[i][0] = nums1[i][0],nums1[i-1][0]
            nums1[i-1],nums1[i] = nums1[i],nums1[i-1]
            i = i - 1
        else:
            i = i + 1
    else:
        i = i + 1
print(nums1)
ans = [0] * len(nums)
for item in nums1:
    element1 = item[0]
    idx = item[1]
    ans[idx] = element1
print(ans)'''
















'''s = "aaaa"
set1 = set()
str1 = ""
ans = []
for i in range(len(s)):
    str1 += s[i]
    # print(str1)
    if str1 not in set1:
        set1.add(str1)
        ans.append(str1)
        print(ans)
        str1 = ""
    # else:
        # str1 += s[i]
if str1 != "":
    if str1 not in set1:
        ans.append(str1)
print(ans)'''













'''nums = [3,3,4]
k = 0
nums.sort()
# k = 4
count = 0
j = 0
for i in range(len(nums)):
    if nums[i] <= k:
        count += 1
    else:
        j = i
        break
else:
    j = len(nums)
ans = (count * (count - 1))//2
if ans == 0:
    ans += 1
i = 0
while j < len(nums):
    if i == j:
        j = j + 1
    elif abs(nums[j]-nums[i]) <= k:
        cal = j - i
        ans += cal
        j = j + 1
    else:
        i = i + 1
print(ans)'''










'''s = "aab"
target = "aab"
s_arr = list(s)
s_arr.sort()
target_arr = list(target)
if s_arr[-1] < target_arr[0]:
    print("")
i = 0
j = 0
set1 = set()
ans = ""
hash4 = {}
while i < len(s_arr) and j < len(target_arr):
    if s_arr[i] == target_arr[j]:
        ans = ans + s_arr[i]
        set1.add(i)
        i = i + 1
        j = j + 1
    elif s_arr[i] > target_arr[j]:
        if target_arr[j] in hash4 and hash4[target_arr[j]] > 0:
            ans = ans + target_arr[j]
            hash4[target_arr[j]] -= 1
        else:
            set1.add(i)
            ans = ans + s_arr[i]
            break
    else:
        if s_arr[i] not in hash4:
            hash4[s_arr[i]] = 1
        else:
            hash4[s_arr[i]] += 1
        i = i + 1
for i in range(len(s_arr)):
    if i not in set1:
        if s_arr[i] in hash4:
            if hash4[s_arr[i]] > 0:
                ans += s_arr[i]
        else:
            ans += s_arr[i]
if ans <= target:
    ans_arr = list(ans)
    for i in range(len(ans)-1, 0,-2):
        print(ans_arr)
        if ans_arr[i-1] != ans_arr[i]:
            ans_arr[i-1],ans_arr[i] = ans_arr[i],ans_arr[i-1]
            if "".join(ans_arr) > target:
                print(ans_arr)
                break

    ans = "".join(ans_arr)
    if ans <= target:
        print("")
    else:
        print(ans)
else:
    print(ans)
'''








'''s = "leet"
target = "code"
s_arr = list(s)
target_arr = list(target)
s_arr.sort()
hash1 = {}
for i in range(len(s_arr)):
    if s_arr[i] not in hash1:
        hash1[s_arr[i]] = 1
    else:
        hash1[s_arr[i]] += 1
copy_hash1 = {}
for i in range(len(s_arr)):
    if s_arr[i] not in copy_hash1:
        copy_hash1[s_arr[i]] = 1
    else:
        copy_hash1[s_arr[i]] += 1
ans = ""
for item in target_arr:
    if item in hash1 and hash1[item] > 0:
        ans = ans + item
        hash1[item] -= 1
    else:
        if item == "z":
            print("")
            break
        else:
            ascii_1 = ord(item)
            ascii_1 += 1
            # print(ascii_1)
            while chr(ascii_1) not in hash1:
                ascii_1 += 1
                if ascii_1 > 122:
                    break
            if ascii_1 < 123:
                ans = ans + chr(ascii_1)
                hash1[chr(ascii_1)] -= 1
                break
for i in range(len(s_arr)):
    if s_arr[i] in hash1:
        if hash1[s_arr[i]] > 0:
            ans = ans + s_arr[i]
            hash1[s_arr[i]] -= 1
ans2 = ""
if ans <= target:
    ascii_1 = ord(target[0])
    ascii_1 += 1
    while chr(ascii_1) not in copy_hash1:
        ascii_1 += 1
        if ascii_1 > 122:
            # print("")
            break
        # print(ascii_1)
    if ascii_1 < 123:
        copy_hash1[chr(ascii_1)] -= 1
        # print(copy_hash1)
        ans2 += chr(ascii_1)
for i in range(len(s_arr)):
    if s_arr[i] in copy_hash1:
        if copy_hash1[s_arr[i]] > 0:
            ans2 = ans2 + s_arr[i]
            copy_hash1[s_arr[i]] -= 1
print(ans,ans2)
'''















'''s = "001110101101101111"
k = 10
ans = []
for i in range(len(s)):
    count = 0
    j = i
    str1 = ""
    while count <= k and j < len(s):
        if s[j] == "1":
            count += 1
        str1 += s[j]
        if count == k:
            ans.append(str1)
        j = j + 1
# ans.append("11100")
ans.sort(key=lambda a : len(a))
ans = [int(item) for item in ans]
ans.sort()
print(str(ans[0]))'''










'''target = "he"
ans = []
stack = []
stack.append("a")
for i in range(len(target)):
    count = 1
    while stack[-1] != target[i]:
        str1 = "".join(stack)
        ans.append(str1)
        stack.pop()
        chr1 = chr(97+count)
        stack.append(chr1)
        count += 1
    str1 = "".join(stack)
    ans.append(str1)
    stack.append("a")
print(ans)'''









'''num = "?6?6?000?3"
first_half = 0
second_half = 0
alice_count = 0
bob_count = 0
first_half_alice_count = 0
first_half_bob_count = 0
second_half_alice_count = 0
second_half_bob_count = 0
half = len(num) // 2
turn_check = 0
count_q_first_half = 0
count_q_second_half = 0
for i in range(len(num)):
    if num[i] == "?":
        if half > i:
            if turn_check % 2 == 0:
                first_half_alice_count += 1
            else:
                first_half_bob_count += 1
            # first_half_check += 1
            count_q_first_half += 1
        else:
            if turn_check % 2 == 0:
                second_half_alice_count += 1
            else:
                second_half_bob_count += 1
            # second_half_check += 1
            count_q_second_half += 1
    if num[i] == "?":
        if turn_check % 2 == 0:
            alice_count += 1
        else:
            bob_count += 1
        turn_check += 1
    else:
        if i < half:
            first_half += int(num[i])
        else:
            second_half += int(num[i])
if alice_count > bob_count:
    print(True)
elif alice_count < bob_count:
    print(False)
else:
    if count_q_first_half > count_q_second_half:
        if first_half_alice_count > first_half_bob_count:
            print(True)
            # if abs(first_half - second_half) == 9:
            #     print(False)
            # else:
            #     print(True)
        elif first_half_alice_count == first_half_bob_count:
            if abs(first_half-second_half) == 9:
                print(False)
            else:
                print(True)
            # a = second_half - 0
            # b = second_half - (first_half_bob_count * 9)
            # if 0 <= b <= a <= (first_half_bob_count * 9):
            #     print(False)
            # else:
            #     print(True)
            # if second_half == (first_half_bob_count * 9):
            #     print(False)
            # else:
            #     print(True,"hd")
        else:
            print(False)
    elif count_q_first_half < count_q_second_half:
        if second_half_alice_count > second_half_bob_count:
            print(True)
            # if abs(first_half - second_half) == 9:
            #     print(False)
            # else:
            #     print(True)
        elif second_half_alice_count == second_half_bob_count:
            if abs(first_half-second_half) == 9:
                print(False)
            else:
                print(True)
            # a = first_half - 0
            # b = first_half - (second_half_bob_count * 9)
            # if 0 <= b <= a <= (second_half_bob_count * 9):
            #     print(False)
            # else:
            #     print(True)
            # if first_half == (second_half_bob_count * 9):
            #     print(False)
            # else:
            #     print(True)
        else:
            print(False)
    else:
        if first_half == second_half:
            print(False)
        else:
            print(True)

print(second_half_alice_count,second_half_bob_count)
print(first_half,second_half)
print(count_q_first_half,count_q_second_half)
print(first_half_alice_count,first_half_bob_count)
print(alice_count,bob_count)'''







# class A:
#     def __init__(self,list1):
#         for item in list1:
#             print(item)
# list1 = ["ram","shyam"]
# obj1 = A(list1)



'''n = 99
str1 = str(n)
mul = 1
sum1 = 0
for item in str1:
    sum1 = sum1 + int(item)
    mul = mul * int(item)
print(sum1,mul)
add1 = sum1 + mul'''








'''grid = [[3,1,2,2],[1,4,4,5],[2,4,2,2],[2,4,2,2]]
ans = 0
for k in range(len(grid)):
    for i in range(len(grid)):
        for j in range(len(grid)):
            # print(grid[i][j],grid[j][i])
            if grid[k][j] == grid[j][i]:
                pass
            else:
                # print("nsk")
                break
        else:
            ans += 1
print(ans)
# return ans'''





'''coins = [6,5]
k = 1435065516
min1 = min(coins)
total = min1 * k
ans = 0
for i in range(len(coins)):
    if coins[i] == min1:
        pass
    else:
        half = k
        check = coins[i]
        while True:
            cal = check * half
            if cal > total:
                half = half // 2
            else:
                while (check * half) <= total:
                    # print(check,half)
                    check = check * half
                    if check % min1 != 0:
                        ans += 1
                    half += 1
                break
# print(ans)
print(min1*(k-ans))'''






'''coins = [1,4,10]
target = 19
coins.sort()
sum1 = 0
ans = 0
j = 0
while sum1 < target:
    if j < len(coins) and coins[j] <= sum1 + 1:
        sum1 += coins[j]
        j = j + 1
    else:
        sum1 += sum1 + 1
        ans += 1
        # j = j + 1
        # else:
            # ans += 1
            # sum1 += i
            # print(sum1,ans,i)
    # if j == len(coins):
    #     break
print(ans)
print(sum1)
'''










'''coins = [1,1,1]
target = 20
sum1 = 0
set1 = set(coins)
ans = 0
for i in range(1,target+1):
    if i in set1:
        sum1 += i
    else:
        if i <= sum1:
            sum1
            pass
        else:
            ans += 1
            sum1 += i
print(ans)'''







'''s = "111111111110010001"
group = []
i = 0
count_zero = 0
count_one = 0
while i < len(s):
    if s[i] == "0":
        count_zero += 1
        if count_one != 0:
            group.append(["1",count_one])
        count_one = 0
    elif s[i] == "1":
        count_one += 1
        if count_zero != 0:
            group.append(["0",count_zero])
        count_zero = 0
    i = i + 1
if count_zero != 0:
    group.append(["0",count_zero])
elif count_one != 0:
    group.append(["1",count_one])
print(group)
ans = 0
prev = False
for i in range(len(group)):
    if prev == False:
        prev = group[i]
    elif prev[1] % 2 != 0 and group[i][1] % 2 != 0:
        ans += 1
        prev = False
    elif prev[1] % 2 != 0 and group[i][1] % 2 == 0:
        ans += 1
        group[i][1] -= 1
        prev = group[i]
    elif prev[1] % 2 == 0 and group[i][1] % 2 != 0:
        prev = group[i]
print(ans)
'''













'''s = "111111111110010001"
group = []
i = 0
count_zero = 0
count_one = 0
while i < len(s):
    if s[i] == "0":
        count_zero += 1
        if count_one != 0:
            group.append(["1",count_one])
        count_one = 0
    elif s[i] == "1":
        count_one += 1
        if count_zero != 0:
            group.append(["0",count_zero])
        count_zero = 0
    i = i + 1
if count_zero != 0:
    group.append(["0",count_zero])
elif count_one != 0:
    group.append(["1",count_one])
print(group)
# print(group)
ans = 0
prev = False
for i in range(len(group)):
    # if group[i][1] % 2 != 0:
    if prev == False:
        prev = group[i]
    elif prev != False and prev[1] % 2 != 0 and group[i][1] % 2 != 0:
        prev[1] = prev[1] - 1
        group[i][1] += 1
        ans += 1
        prev = False
    elif prev != False and prev[1] % 2 != 0:
        if prev[0] == group[i][0]:
            prev[1] += group[i][1]
        elif prev[1] > group[i][1]:
            ans = ans + group[i][1]
            prev[1] = prev[1] + group[i][1]
        else:
            ans = ans + prev[1]
            prev[1] = prev[1] + group[i][1]
            prev[0] = group[i][0]
    else:
        if prev[1] % 2 == 0 and group[i][1] % 2 != 0:
            prev = group[i]
            prev[1] = prev[1] - 1
            if i < len(group) - 1:
                group[i+1][1] += 1
            ans += 1
        else:
            prev = False
print(ans)
'''











'''s = "10"
group = []
i = 0
count_zero = 0
count_one = 0
while i < len(s):
    if s[i] == "0":
        count_zero += 1
        if count_one != 0:
            group.append(count_one)
        count_one = 0
    elif s[i] == "1":
        count_one += 1
        if count_zero != 0:
            group.append(count_zero)
        count_zero = 0
    i = i + 1
if count_zero != 0:
    group.append(count_zero)
elif count_one != 0:
    group.append(count_one)
print(group)
ans = 0
i = 0
j = 1
flag = False
while j < len(group):
    if group[i] % 2 != 0 and group[j] % 2 != 0:
        group[j] = group[j] - 1
        if flag == True:
            # print(i,j)
            i = i + 1
            j = j + 1
        else:
            # print(i,j)
            i = i + 2
            j = j + 2
        flag = False
        ans += 1
    elif (group[i] % 2 != 0 and group[j] % 2 == 0) or (group[i] % 2 == 0 and group[j] % 2 != 0):
        group[j] = group[j] - 1
        i = i + 1
        j = j + 1
        flag = True
        ans += 1
    else:
        # print(i,j,ans)
        i = i + 2
        j = j + 2
print(group)
print(ans)
'''








'''nums = [8,1,5,6,9, 7,1,3,5,6,7,2]
left = []
min1 = float('inf')
right = []
min2 = float('inf')
j = len(nums) - 1
for i in range(len(nums)):
    min1 = min(min1,nums[i])
    min2 = min(min2,nums[j])
    left.append(min1)
    right.append(min2)
    j = j - 1
right.reverse()
min_triplet = float('inf')
flag = False
for i in range(len(nums)):
    if left[i] < nums[i] > right[i]:
        flag = True
        sum1 = left[i] + nums[i] + right[i]
        min_triplet = min(min_triplet,sum1)'''









'''nums = [2,3,2,1]
i = 0
j = 1
k = 2
max_sum = float('inf')
flag = False
while k < len(nums) and j < len(nums) - 1 and i < len(nums) - 2:
    if nums[i] < nums[j] > nums[k]:
        sum1 = nums[i] + nums[j] + nums[k]
        max_sum = min(max_sum,sum1)
        if flag == True:
            j = j + 1
        else:
            k = k + 1
    elif nums[i] > nums[j]:
        flag = False
        i = j
        j = j + 1
    elif nums[i] < nums[j] < nums[k]:
        if k == len(nums) - 1:
            j = j + 1
        else:
            k = k + 1
        flag = True
    elif nums[i] == nums[j]:
        j = j + 1
    if i == j:
        j = j + 1
    if j == k:
        k = k + 1
if type(max_sum) == float:
    print(-1)
else:
    print(max_sum)'''










'''n = 1
list1 = ["0"]
for i in range(1,n+1):
    bin1 = ""
    while i > 0:
        bin1 = str(i % 2) + bin1
        i = i // 2
    list1.append(bin1)
ans = []
for item in list1:
    a = int(item,2)
    ans.append(a)
print(ans)'''






'''nums = [0]
store = nums[0]
flag = False
count = 0
for i in range(1,len(nums)):
    store = store ^ nums[i]
    if store == 0:
        flag = True
    if nums[i] == 0:
        count += 1
# if (len(nums) == 2) and (nums[0] == nums[1]):
#     print(0)
print(count)
if count == len(nums):
    print(0)
else:
    if store == 0:
        print(len(nums) - 1)
    else:
        print(len(nums))'''


    # print(store)
# if store == 0:
#     for i in range(len(nums)):
#         bin1 = str(bin(nums[i]))[2:]
#         for item in bin1:
#             if item == "0":
#                 print(len(nums) - 1)
#                 flag = True
#                 break
#         if flag == True:
#             break
#     else:
#         print(0)
# else:
#     print(len(nums))










'''n = 3
matrix = [[0 for i in range(n)] for j in range(n)]
numbers = 1
count = 0
start = 0
if n % 2 != 0:
    start = 1
for i in range((n//2)+start):
    for j in range(count,n-count):
        matrix[i][j] = numbers
        numbers += 1
    for k in range(count+1, n-count):
        matrix[k][j] = numbers
        numbers += 1
    for l in range(n - (count + 2), count - 1, -1):
        matrix[k][l] = numbers
        numbers += 1
    for m in range(n-(count+2),count,-1):
        matrix[m][l] = numbers
        numbers += 1
    count += 1
print(matrix)'''





'''nums = [[7,2,1],[6,4,2],[6,5,3],[3,2,1]]
total = 0
for j in range(len(nums[0])):
    list1 = []
    for k in range(len(nums)):
        max1 = max(nums[k])
        list1.append(max1)
        nums[k].remove(max1)
    total += max(list1)
print(total)'''













'''n = 3
list2 = []
for i in range(n):
    list2.append("(")
for i in range(n):
    list2.append(")")
ans = ["".join(list2)]
count = 0
count1 = 1
while count1 < n:
    list1 = list(tuple(list2))
    i = (len(list2) // 2) - 1
    j = len(list2) // 2
    i = i - count
    j = j + count
    while i > 0:
        list1[i],list1[j] = list1[j],list1[i]
        i = i - 1
        j = j - 1
        str1 = "".join(list1)
        ans.append(str1)
    count += 1
    count1 += 1
count1 = 1
count = 0
while count1 < n:
    list1 = list(tuple(list2))
    i = (len(list2) // 2) - 1
    j = len(list2) // 2
    i = i + count
    j = j + count
    while j < len(list2) - 1:
        list1[i], list1[j] = list1[j], list1[i]
        i = i + 1
        j = j + 1
        str1 = "".join(list1)
        ans.append(str1)
    count += 1
    count1 += 1


print(list(set(ans)))'''












'''nums = [1,2,3,4]
freq = [0] * (max(nums) + 1)
for item in nums:
    freq[item] += 1
list1 = []
count = 0
while count < len(nums):
    list2 = []
    set1 = set()
    for i in range(len(nums)):
        if freq[nums[i]] != 0 and nums[i] not in set1:
            list2.append(nums[i])
            set1.add(nums[i])
            freq[nums[i]] -= 1
            count += 1
    list1.append(list2)
print(list1)
'''














'''nums = [3,4,5,1,12,14,13]
max_len = float('-inf')
max_sum = 0
count = 0
sum1 = 0
flag = False
for i in range(1,len(nums)):
    if (nums[i-1] + 1) == nums[i]:
        if flag == False:
            sum1 = sum1 + nums[i]
            sum1 = sum1 + nums[i-1]
            count += 2
            flag = True
        else:
            sum1 = sum1 + nums[i]
            count += 1
    else:
        if count > max_len:
            max_len = count
            max_sum = sum1
            count = 0
            sum1 = 0
        flag = False
if max_len < count:
    max_sum = sum1
set1 = set(nums)
while max_sum in set1:
    max_sum += 1
print(max_sum)'''











'''answerKey = "FFTFTTTFFTTTTFTTFFTFTTFTFTTFFFTTTTFFFTFFFFTTFTFTTFFFFTFTFTFTTFFTFFTFFFFFFTTFFTFFTFFTFFFFFTFTTFFTTFTT"
k = 10
i = 0
j = 0
count = 0
max1 = float('-inf')
while j < len(answerKey):
    if count <= k:
        if answerKey[j] == "F":
            count += 1
        j = j + 1
    else:
        if answerKey[i] == "F":
            count -= 1
        i = i + 1
        cal = j - i
        max1 = max(max1, cal)

cal = (j - i)
if count > k:
    cal -= 1
max1 = max(max1, cal)
i = 0
j = 0
count = 0
max2 = float('-inf')
while j < len(answerKey):
    if count <= k:
        if answerKey[j] == "T":
            count += 1
        j = j + 1
    else:
        if answerKey[i] == "T":
            count -= 1
        i = i + 1
        cal = j - i
        max2 = max(max2,cal)
cal = (j - i)
if count > k:
    cal -= 1
max2 = max(max2,cal)
ans = max(max1,max2)
print(ans)'''






'''import heapq
nums = [3,8,20]
heap = []
for i in range(len(nums)):
    heapq.heappush(heap,-nums[i])
# x = heapq.heappop(heap)
sum1 = sum(nums)
half = sum1 / 2
check1 = sum1
count = 0
while half < check1:
    x = heapq.heappop(heap)
    x1 = -x
    check1 = check1 - x1
    half1 = x1 / 2
    check1 = check1 + half1
    heapq.heappush(heap,-half1)
    count += 1
print(count)'''









'''nums = [1,2,3,4,5,6]
sum1 = sum(nums)
half = sum1 / 2
nums.sort()
i = len(nums) - 1
flag = False
check1 = sum1
count = 0
while i >= 0:
    check1 = check1 - nums[i]
    current_half = nums[i]
    while True:
        current_half = current_half / 2
        add = check1 + current_half
        count += 1
        if add > half:
            if current_half < nums[i-1]:
                check1 = check1 + current_half
                print(check1,current_half,nums[i])
                i = i - 1
                break
        else:
            flag = True
            break
    if flag == True:
        break
print(count)
print(check1)'''










'''word1 = "aaaaaa"
word2 = "aaabc"
list1 = [0] * len(word1)
suffix = 0
j = len(word2) - 1
for i in range(len(word1)-1,-1,-1):
    if j >= 0 and word2[j] == word1[i]:
        suffix += 1
        j = j - 1
    list1[i] = suffix
i = 0
j = 0
flag = False
ans = []
while i < len(word1) and j < len(word2):
    if word1[i] == word2[j]:
        ans.append(i)
        j = j + 1
    elif c flag == False and list1[i+1] >= (len(word2) - j - 1):
        ans.append(i)
        j = j + 1
        flag = True
    i = i + 1
print(ans)
print(list1)'''








'''nums = [2,-3]
count = 0
for i in range(len(nums)):
    set1 = set()
    sum1 = 0
    for j in range(i,len(nums)):
        set1.add(nums[j])
        sum1 = sum1 + nums[j]
        if sum1 in set1:
            count += 1
print(count)'''









'''word1 = "bacdc"
word2 = "abc    "
list1 = []
flag = False
i = 0
j = 0
while i < len(word1) and j < len(word2):
    if word1[i] != word2[j]:
        if flag == False:
            flag = True
            i = i + 1
            j = j + 1
        else:
            list1 = []
            flag = False
            j = 0
    else:
        list1.append(i)
        i = i + 1
        j = j + 1

print(list1)'''






'''nums = [1,1,1,1,2,3,5,1,2,3,5,8,13,21]
longest_fibo = 2
i = 0
j = 1
count = 0
flag = False
while j < len(nums) - 1:
    if (nums[i] + nums[j]) == nums[j+1]:
        if flag == False:
            count += 3
            flag = True
        else:
            count += 1
    else:
        longest_fibo = max(count,longest_fibo)
        count = 0
        flag = False
    i = i + 1
    j = j + 1
longest_fibo = max(count,longest_fibo)
print(longest_fibo)'''











'''n = 15
t = 3
while True:
    str1 = str(n)
    mul = 1
    for item in str1:
        mul = mul * int(item)
    if mul % t == 0:
        print(n)
        break
    n = n + 1'''











'''nums = [1,2,3,4,5,6,7,8,9,10,1,2]
nums.sort()
print(nums)
i = 0
j = len(nums) - 2
k = len(nums) - 1
total = 0
while i < j:
    total += nums[j]
    k = j - 1
    j = j - 2
    i = i + 1
print(total)
'''







'''s = "bababcc"
list1 = [0] * 26
for item in s:
    list1[ord(item)-97] += 1
str1 = ""
check = ""
for i in range(len(list1)):
    cal = list1[i] // 2
    if list1[i] % 2 != 0:
        check = check + chr(97 + i)
        list1[i] = list1[i] - (cal + 1)
    else:
        list1[i] = list1[i] - cal
    for j in range(cal):
        str1 = str1 + chr(97 + i)
str2 = ""
for i in range(len(list1)):
    cal = list1[i]
    list1[i] = list1[i]-cal
    for j in range(cal):
        str2 = chr(97 + i) + str2
ans = str1 + check + str2
print(ans)'''










'''s = "0101000011111000111001011"
array = []
count_zero = 0
count_one = 0
for i in range(len(s)):
    if s[i] == "0":
        if count_one != 0:
            list1 = ["1",count_one]
            array.append(list1)
            count_one = 0
        count_zero += 1
    elif s[i] == "1":
        if count_zero != 0:
            list1 = ["0",count_zero]
            array.append(list1)
            count_zero = 0
        count_one += 1
if count_zero != 0:
    array.append(["0",count_zero])
else:
    array.append(["1",count_one])
count = 0
ans = 0
for item in array:
    if item[0] == "1":
        g = item[1]
        count += g
ans = count
for i in range(len(array)):
    if array[i][0] == "1":
        a = 0
        if i-1 >= 0 and array[i-1][0] == "0":
            a = array[i-1][1]
        b = 0
        if i+1 < len(array) and array[i+1][0] == "0":
            b = array[i+1][1]
        ans = max(ans, count + a + b)

print(ans)
print(array)
print(len(s))'''













'''s = "110001001"
count_zero_before_one = 0
count_zero_after_one = 0
count_one = 0
found_one = False
max_ans = float('-inf')
for i in range(len(s)):
    if found_one == False:
        if s[i] == "0":
            count_zero_before_one += 1
        elif s[i] == "1":
            found_one = True
            count_one += 1
    elif found_one == True:
        if s[i] == "0":
            count_zero_after_one += 1
        elif s[i] == "1":
            if count_zero_after_one == 0:
                count_one += 1
            else:
                if count_zero_before_one > 0 and count_zero_after_one > 0:
                    cal = count_one + count_zero_after_one + count_zero_before_one
                    max_ans = max(cal,max_ans)
                else:
                    max_ans = max(max_ans,count_one)
                    count_one = 1
                count_zero_before_one = count_zero_after_one
                count_zero_after_one = 0
print(max_ans)
print(count_zero_before_one,count_zero_after_one)
'''






'''grid = [[3,8,1,9],[19,7,2,5],[4,6,11,10],[12,0,21,13]]
k = 4
list1 = []
for i in range(len(grid)):
    for j in range(len(grid[0])):
        list1.append(grid[i][j])
m = len(grid)
n = len(grid[0])
k = k % (m * n)
start = len(list1) - k

ans = []
ans2 = []
for i in range(start,(m*n)):
    ans2.append(list1[i])
    if len(ans2) == len(grid[0]):
        ans.append(ans2)
        ans2 = []
for i in range(0,start):
    ans2.append(list1[i])
    if len(ans2) == len(grid[0]):
        ans.append(ans2)
        ans2 = []
print(ans)'''












# m = len(grid)
# n = len(grid[0])
# actuall = k % (m * n)
# row = 0
# coloumn = 0
# for i in range(len(grid)-1,-1,-1):
#     for j in range(len(grid[0])-1,-1,-1):
#         actuall -= 1
#         if actuall == 0:
#             row = i
#             coloumn = j
# ans = []
# ans2 = []
# row1 = row
# coloumn1 = coloumn
# while row1 < len(grid):
#     while coloumn1 < len(grid[0]):
#         ans2.append(grid[row1][coloumn1])
#         if len(ans2) == len(grid[0]):
#             ans.append(ans2)
#             ans2 = []
#         coloumn1 += 1
#     coloumn1 = 0
#     row1 += 1
# for i in range(len(grid)):
#     for j in range(len(grid[0])):
#         if i == row and j == coloumn:
#             break
#         else:
#             ans2.append(grid[i][j])
#         if len(ans2) == len(grid[0]):
#             ans.append(ans2)
#             ans2 = []
# print(ans)








'''n = 2
count = 0
for i in range(n+1):
    bin1 = str(bin(i))[2:]
    for item in bin1:
        if item == "1":
            count += 1
print(count)'''






'''s = "accbb"
check1 = 0
temporary = ["z"]
ongoing = []
for i in range(len(s)):
    if check1 == 0 and s[i] < temporary[check1] :
        temporary = []
        temporary.append(s[i])
        check1 = 0
    elif (check1 < len(temporary)) and (s[i] == temporary[check1]):
        ongoing.append(s[i])
        check1 += 1
    elif (check1 < len(temporary)) and s[i] < temporary[check1]:
        ongoing.append(s[i])
        temporary = ongoing
        ongoing = []
    else:
        if len(temporary) == 1 and temporary[0] >= s[i]:
            temporary = []
        temporary.append(s[i])
        check1 = 0
ans = temporary
hash1 = {}
for item in ans:
    if item not in hash1:
        hash1[item] = 1
    else:
        hash1[item] += 1
print(ans)
i = 0
j = 1
common_set = set()
ans2 = ""
while i < len(ans) - 1 and j < len(ans):
    if ans[i] < ans[j]:
        if ans[i] not in common_set:
            ans2 += ans[i]
            common_set.add(ans[i])
        if j == len(ans) - 1:
            if ans[j] not in common_set:
                ans2 += ans[j]
                common_set.add(ans[j])
        i = j
        j = j + 1
    elif ans[i] > ans[j]:
        if hash1[ans[i]] > 1:
            hash1[ans[i]] -= 1
            i = j
            j = j + 1
        else:
            if ans[i] not in common_set:
                ans2 += ans[i]
            if j == len(ans) - 1:
                if ans[j] not in common_set:
                    ans2 += ans[j]
                    common_set.add(ans[j])
            common_set.add(ans[i])
            i = j
            j = j + 1
    elif ans[i] == ans[j]:
        if j == len(ans) - 1:
            if ans[j] not in common_set:
                ans2 += ans[j]
                common_set.add(ans[j])
        if hash1[ans[i]] > 1:
            hash1[ans[i]] -= 1
        j = j + 1
print(ans2)'''



'''s = "pvognvogdegwmfamvogsmvogvogldegwmfamvogvogjdegwmfamdegwmfamadegwmfamjzxivogfvogzxl"
a = "vog"
b = "degwmfam"
k = 58
list_a = []
list_b = []
for i in range(len(s)):
    for j in range(len(a)):
        if i+j < len(s) and s[i+j] == a[j]:
            pass
        else:
            break
    else:
        list_a.append(i)
for i in range(len(s)):
    for j in range(len(b)):
        if i + j < len(s) and s[i+j] == b[j]:
            pass
        else:
            break
    else:
        list_b.append(i)
print(list_a,list_b)
i = 0
j = 0
ans = []
while i < len(list_a) and j < len(list_b):
    cal = abs(list_a[i] - list_b[j])
    if cal > k:
        # j = j + 1
        if list_a[i] > list_b[j]:
            j = j + 1
        else:
            i = i + 1
    else:
        ans.append(list_a[i])
        i = i + 1
print(ans)
'''










'''nums = [2,5,6,9,10]
a = min(nums)
b = max(nums)
while b != 0:
    r = a % b
    a = b
    b = r
print(a)'''












'''nums = [2,3,4]
queries = [0,2,2]
factors = [0] * (max(nums) + 1)
for i in range(len(nums)):
    num = nums[i]
    j = 1
    while (j * j) <= num:
        if num % j == 0:
            factors[j] += 1
            if num//j != j:
                factors[num//j] += 1
        j = j + 1
pairwithgcd = [0] * (max(nums) + 1)
maxval = (max(nums)+1)
maxval1 = max(nums)
g = maxval1
while g >= 1:
    count = factors[g]
    pairwithgcd[g] = count * (count - 1)//2
    mul = 2 * g
    while mul <= maxval1:
        pairwithgcd[g] -= pairwithgcd[mul]
        mul += g
    g = g - 1
prefix_count_gcd = [0] * (max(nums) + 1)
g = 1
while g <= maxval1:
    prefix_count_gcd[g] = prefix_count_gcd[g-1] + pairwithgcd[g]
    g = g + 1

result = []
for item in queries:
    l = 1
    r = maxval1
    temp = 1
    while l <= r:
        mid_gcd = (l + r)//2
        if prefix_count_gcd[mid_gcd] > item:
            temp = mid_gcd
            r = mid_gcd - 1
        else:
            l = mid_gcd + 1
    result.append(temp)
print(result)'''










'''nums = [3,6,2,8]
import math
max1 = float('-inf')
gcd_prefix = []
for i in range(len(nums)):
    max1 = max(max1,nums[i])
    cal = math.gcd(nums[i], max1)
    gcd_prefix.append(cal)
gcd_prefix.sort()
i = 0
j = len(gcd_prefix) - 1
total = 0
while i < j:
    cal = math.gcd(gcd_prefix[i],gcd_prefix[j])
    total += cal
    i = i + 1
    j = j - 1
print(total)'''









'''nums1_u = [1,2,1,2,1,2,3,4,5,7,10,11]
nums2_u = [1,1,1,1,4,4,5,2,9,1,90,101]
set_nums1 = set(nums1_u)
set_nums2 = set(nums2_u)
print(set_nums1,set_nums2)
set1 = set()
# nums3 = nums1_u + nums2_u
def removal(nums,check_set,pair_check):
    hash1 = {}
    from collections import deque
    half_lenght = len(nums)//2
    for item in nums:
        if item not in hash1:
            hash1[item] = 1
        else:
            hash1[item] += 1
    list1 = []
    for item in hash1.items():
        list1.append(list(item))
    list1.sort(key=lambda a:a[1])
    list1 = deque(list1)
    count_lenght = 0
    record = []
    while count_lenght < half_lenght and list1:
        if list1[0][1] == 1:
            record.append(list1.popleft())
        else:
            count_lenght += 1
            list1[0][1] -= 1
    list1 = list(list1)
    whole = record + list1
    record2 = []
    while count_lenght < half_lenght and whole:
        check1 = whole.pop()
        if check1[0] in check_set:
            pair_check.remove(check1[0])
            count_lenght += 1
        else:
            record2.append(check1)
    print(count_lenght,"JBQLELQEK")
    # print(record2,count_lenght)
    whole2 = record2 + whole
    while count_lenght < half_lenght:
        whole2.pop()
        count_lenght += 1
    print(whole2)
    for i in range(len(whole2)):
        set1.add(whole2[i][0])
    # print(set1)
# removal(nums3)
# print(set1)
removal(nums1_u,set_nums2,set_nums1)
removal(nums2_u,set_nums1,set_nums2)
print(len(set1))'''



'''word1 = "horse"
word2 = "ros"
ans = 0
if len(word2) > len(word1):
    ans = ans + (len(word2) - len(word1))
hash_word1 = {}
hash_word2 = {}
for item in word1:
    if item not in hash_word1:
        hash_word1[item] = 1
    else:
        hash_word1[item] += 1
for item in word2:
    if item not in hash_word2:
        hash_word2[item] = 1
    else:
        hash_word2[item] += 1
print(hash_word1,hash_word2)
for key,value in hash_word2.items():
    if key not in hash_word1:
        ans = ans + value
    else:
        if value > hash_word1[key]:
            ans = ans + (value - hash_word1[key])
        hash_word1[key] = False
print(hash_word1)
for key,value in hash_word1.items():
    if value != False:
        ans = ans + value
print(ans)
'''





'''low = 8511
high = 23553
later = ""
for i in range(len(str(low))):
    later = later + str(i+1)
start = int(later)
ans = []
cal_len = len(str(start)) - 1
while start <= high:
    ans.append(start)
    if str(start)[-1] == "9":
        later = int(str(later) + str(int(str(later)[-1]) + 1))
        start = later
        cal_len = len(str(start)) - 1
    else:
        cal = str(start)[0] + ("0" * cal_len)
        start = start - int(cal)
        start = int(str(start) + str(int(str(start)[-1]) + 1))
ans1 = []
for i in range(len(ans)):
    if low <= ans[i] <= high:
        ans1.append(ans[i])
print(ans1)'''












'''s =  "2[abc]3[cd]ef"
stack1 = []
stack2 = []
int_deccode = ""
for i in range(len(s)):
    if "0" <= s[i] <= "9":
        int_deccode = int_deccode + s[i]
    else:
        if int_deccode != "":
            stack1.append(int(int_deccode))
            int_deccode = ""
        if s[i] == "]":
            ans = ""
            # j = len(stack2) - 1
            while True:
                if stack2[-1] == "[":
                    ans = ans * stack1[-1]
                    stack1.pop()
                    stack2.pop()
                    stack2.append(ans)
                    ans = ""
                    break
                else:
                    ans = stack2[-1] + ans
                    stack2.pop()
        else:
            stack2.append(s[i])
print(stack2)'''












'''arr = [40,10,20,30,30,40,20]
for i in range(len(arr)):
    arr[i] = [arr[i],i]
arr.sort()
ans = [0] * len(arr)
count = 1
for i in range(len(arr)-1):
    if arr[i][0] != arr[i+1][0]:
        ans[arr[i][1]] = count
        count += 1
    else:
        ans[arr[i][1]] = count
    if i == len(arr) - 2:
        ans[arr[i + 1][1]] = count
print(ans)'''











'''nums = [5,7,7,8,8,8,10]
target = 8
i = 0
j = len(nums)
lower = len(nums) - 1
upper = 0
while i < j:
    mid = (i + j)//2
    if nums[mid] < target:
        i = mid + 1
    elif nums[mid] > target:
        j = mid
    else:
        lower = min(mid,lower)
        j = mid
i = 0
j = len(nums)
while i < j:
    mid = (i + j)//2
    if nums[mid] < target:
        i = mid + 1
    elif nums[mid] > target:
        j = mid
    else:
        upper = max(mid,lower)
        i = mid + 1
print(lower)
print(upper)'''









'''s = "9876543210"
queries = [[0,9]]
prefix = [[0,0,0]]
sum1 = 0
str1 = 0
count = 0
for i in range(len(s)):
    if s[i] != "0":
        str1 = (str1 * 10) + int(s[i])
        sum1 = sum1 + int(s[i])
        count += 1
    prefix.append([str1,sum1,count])
print(prefix)
mod = ((10**9) + 7)
ans = []
for item in queries:
    if item[0] == item[1]:
        ans.append(int(s[item[0]]) * int(s[item[1]]))
        continue
    a = item[0]
    b = (item[1]) + 1
    check1 = 0
    if prefix[a][2] == 0:
        check1 = 0
    else:
        check1 = 10 ** (prefix[b][2] - prefix[a][2])
    cal = (prefix[a][0] * check1)
    cal1 = prefix[b][0] - cal
    cal2 = prefix[b][1] - prefix[a][1]
    ans1 = cal1 * cal2
    ans1 = ans1 % mod
    ans.append(ans1)
print(ans)'''









'''n = 10203004
sum1 = 0
x = ""
str1 = str(n)
for i in range(len(str1)):
    if str1[i] != "0":
        sum1 = sum1 + int(str1[i])
        x = x + str1[i]'''








'''intervals = [[1,2],[1,4],[3,4]]
coverd = 0
j = 0
intervals.sort()
for i in range(1,len(intervals)):
    a = intervals[j]
    b = intervals[i]
    if a[0] < b[0] and a[1] < b[1]:
        j = i
    else:
        if a[0] == b[0] or a[1] == b[1]:
            j = i
        coverd += 1
print(len(intervals)-coverd)
'''










'''x = 121
n = x
ans = 0
while n != 0:
    rem = n % 10
    ans = (ans * 10) + rem
    n = n // 10
print(ans)'''




'''nums = [1000000000,1000000000,1000000000,1000000000]
target = -294967296
nums.sort()
ans_sum = []
for k in range(len(nums)):
    for l in range(k+1,len(nums)):
        i = l + 1
        j = len(nums) - 1
        while i < j:
            cal = nums[k] + nums[l] + nums[i] + nums[j]
            if target > cal:
                i = i + 1
            elif target < cal:
                j = j - 1
            else:
                list1 = [nums[k],nums[l],nums[i],nums[j]]
                list1 = tuple(list1)
                ans_sum.append(list1)
                j = j - 1
set1 = set(ans_sum)
ans_sum = list(set1)
print(ans_sum)'''







'''
nums = [4,0,5,3,3,0,-4]
target = -2
nums.sort()
min_dis_from_target = float("inf")
ans_sum = 0
for k in range(len(nums)):
    i = k + 1
    j = len(nums) - 1
    while i < j:
        cal = nums[k] + nums[i] + nums[j]
        print(cal,nums[k],nums[i],nums[j])
        cal_min_distance = 0
        if cal < target:
            if cal <= 0 <= target:
                cal_min_distance = abs(cal)
                cal_min_distance += target
            else:
                cal_min_distance = abs(target - cal)
            i = i + 1
        else:
            if target <= 0 <= cal:
                cal_min_distance = abs(target)
                cal_min_distance += cal
            else:
                cal_min_distance = abs(cal-target)
            j = j - 1
        if min_dis_from_target > cal_min_distance:
            min_dis_from_target = cal_min_distance
            ans_sum = cal

print(ans_sum)
'''






'''s = "   -673"
int_found = False
ans = ""
neg_infi = 0
pos_infi = 0
for i in range(len(s)):
    if "0" <= s[i] <= "9":
        if int_found == False:
            int_found = True
        ans = ans + s[i]
    else:
        if int_found == False:
            if ans == "" and (s[i] == "+" or s[i] == "-"):
                ans = s[i]
            elif ans == "" and s[i] == " ":
                pass
            else:
                break
        else:
            break
    if ans and ("0" <= ans[-1] <= "9"):
        if int(ans) < 0:
            if -2 ** (31) >= int(ans):
                neg_infi = True
                break
        else:
            if ((2 ** 31) - 1) <= int(ans):
                pos_infi = True
                break
if ans and "0" <= ans[-1] <= "9":
    ans = int(ans)
    if pos_infi:
        while ((2 ** 31) - 1) != ans:
            ans -= 1
    elif neg_infi:
        while (-2 ** 31) != ans:
            ans += 1
    print(int(ans))
else:
    print(0)'''








'''s = "25525511135"
if len(s) > 12:
    print([])
else:'''






'''s = "abcabc"
hash1 = {}
ans = 0
start = 0
end = 0
flag = False
while end < len(s):
    if len(hash1) < 3:
        if s[end] not in hash1:
            hash1[s[end]] = 1
        else:
            hash1[s[end]] += 1
        end += 1
    else:
        # end -= 1
        if hash1[s[start]] >= 1:
            hash1[s[start]] -= 1
            if hash1[s[start]] == 0:
                del hash1[s[start]]
            ans = ans + (len(s) - (end))
            start += 1
        else:
            if s[end] not in hash1:
                hash1[s[end]] = 1
            else:
                hash1[s[end]] += 1
            end += 1
# end -= 1
print(ans)'''


'''s = "abbcc"
ans = 0
prev = 0
for i in range(len(s)-2):
    set1 = set()
    set1.add(s[i])
    set1.add(s[i+1])
    set1.add(s[i+2])
    if len(set1) == 3:
        cal = (i - prev) + 1
        ans += cal
        prev = i + 1
        cal = len(s) - (i+3)
        ans += cal
print(ans)
'''






'''
s = "abbbacc"
m = None
n = None
o = None
i = 0
set1 = set()
prev = 0
ans = 0
while i < len(s):
    if s[i] not in set1:
        if m is None:
            m = i
        elif n is None:
            n = i
        else:
            o = i
        set1.add(s[i])
    if len(set1) == 3:
        print(m,n,o)
        cal = m - prev
        ans += cal
        prev = m + 1
        # cal = (n - m) - 1
        # ans += cal
        # cal = (o - n) - 1
        # ans += cal
        cal = len(s) - o
        ans += cal
        m = n
        n = o
        i = i + 1
        o = i
    else:
        i = i + 1
print(ans)'''








'''patterns = ["a","a","iik"]
word = "iiik"
ans = 0
for i in range(len(patterns)):
    if len(patterns[i]) > len(word):
        pass
    else:
        flag = False
        j = 0
        k = 0
        count = 0
        while k < len(word) :
            if patterns[i][j] != word[k]:
                if flag == True:
                    j = 0
                    k = k - count + 1
                    count = 0
                    flag = False
                else:
                    k = k + 1
            else:
                if flag == False:
                    flag = True
                j = j + 1
                k = k + 1
                count += 1
            if j >= len(patterns[i]):
                break
        if j == len(patterns[i]):
            ans += 1
print(ans)'''



'''arr = [1,2,3,4,5]
arr.sort()
for i in range(1,len(arr)):
    if abs(arr[i-1]-arr[i]) <= 1:
        pass
    else:
        arr[i] = arr[i-1] + 1
print(arr)'''








'''nums = [48841,358801,28561,18974736,4356,221,358801,599,13,4356,66,48841,28561,815730721,13,815730721,18974736,66,169,599,169,221]
hash1 = {}
for i in range(len(nums)):
    if nums[i] not in hash1:
        hash1[nums[i]] = [1,True]
    else:
        hash1[nums[i]][0] += 1
print(hash1)
ans = 1
for i in range(len(nums)):
    cal = nums[i]
    if cal == 0:
        continue
    count = 0
    if cal in hash1:
        if hash1[cal][1] == False:
            print(cal)
            continue
    while True:
        if cal in hash1:
            if hash1[cal][0] > 1:
                count += 2
                hash1[cal][1] = False
            else:
                count += 1
                break
        else:
            count -= 1
            break
        cal = cal ** 2
    ans = max(ans,count)
print(ans)'''



'''nums = [4,2,2,3]
target = 1
validleft = 0
hash1 = {0:1}
ans = 0
cumsum = 0
for i in range(len(nums)):
    # print(validleft)
    if nums[i] == target:
        validleft += hash1[cumsum]
        cumsum += 1
    else:
        cumsum -= 1
        if cumsum >= 0:
            validleft-= hash1[cumsum]

    if cumsum not in hash1:
        hash1[cumsum] = 1
    else:
        hash1[cumsum] += 1
    ans += validleft
print(ans)
print(hash1)'''





'''nums = [1,1,1,1]
target = 1
ans = 0
for i in range(len(nums)):
    count_target = 0
    sub_arr_len = 0
    for j in range(i,len(nums)):
        sub_arr_len += 1
        if target == nums[j]:
            count_target += 1
        if (sub_arr_len//2) < count_target:
            ans += 1
print(ans)'''









'''arr = [[-6,-3,-1,1,2,2,2],[-10,-8,-6,-2,4],[-2],[-8,-4,-3,-3,-2,-1,1,2,3],[-8,-6,-5,-4,-2,-2,2,4]]
min1 = float('inf')
index_min = 0
max1 = float('-inf')
index_max = 0
min_for_max = 0
max_for_min = 0
for i in range(len(arr)):
    if arr[i][-1] >= max1:
        max1 = arr[i][-1]
        min_for_max = arr[i][0]
        index_max = i
for i in range(len(arr)):
    if arr[i][0] <= min1 and i != index_max:
        min1 = arr[i][0]
        max_for_min = arr[i][-1]
        index_min = i

a = abs(max1- min1)
print(max1,min1)
print(a)'''
# c = abs(max1 - min_for_max)
# d = abs(min_for_max - min1)
# print(max1,min_for_max)
# print(max_for_min,min_for_max)




# n = 10
# restrictions = [[5,3],[2,5],[7,4],[10,3]]
# if restrictions is None or restrictions[-1][0] != n:
#     restrictions.append([n,n-1])
# restrictions.append([1,0])
# for i in range(len(restrictions)):
#     if restrictions[i][0] <= restrictions[i][1]:
#         restrictions[i][1] = restrictions[i][0] - 1
# restrictions.sort()
# print(restrictions)
# for i in range(len(restrictions)-1,0,-1):
#     restrictions[i][1] = min(restrictions[i][1],restrictions[i-1][1]    )






'''costs = [10,6,8,7,7,8]
coins = 5
max1 = max(costs)
frequency = [0] * max1
for i in range(len(costs)):
    frequency[costs[i]-1] += 1
total = 0
for i in range(len(frequency)):
    cal = (frequency[i] * (i + 1))
    if cal <= coins:
        total += frequency[i]
        coins = coins - cal
    else:
        cal = (frequency[i])
        cal2 = 0
        while cal:
            if (cal * (i+1)) <= coins:
                coins = coins - (cal * (i+1))
                total += cal
                cal = cal2
            else:
                cal1 = cal//2
                cal2 = cal - cal1
                cal = cal1




print(total)'''









'''n = 5
restrictions = [[2,1],[4,1]]
if restrictions[-1][0] != n:
    restrictions.append([n,n-1])
restrictions.append([0,1])
restrictions.sort()
i = len(restrictions) - 1
count = 0
for k in range(restrictions[-1][0],0,-1):
    if k == restrictions[i][0]:
        if restrictions[i][1] >= k - 1:
            count += 1
        else:
    else:'''



















'''n = 5
restrictions = [[2,1],[4,1]]
if restrictions[-1][0] != n:
    restrictions.append([n,n-1])
restrictions.append([1,0])
restrictions.sort()
print(restrictions)
# [[2, 5], [5, 3], [7, 4], [10, 3]]
i = len(restrictions) -  2
prev = restrictions[-1][1]
max_height = prev
max_local = max_height
curr = 0
count = 0
flag = False
for k in range(restrictions[-1][0] - 1,0,-1):
    if restrictions[i][0] == k:
        if abs(max_local - restrictions[i][1]) <= 1:
            max_local = min(max_local,restrictions[i][1])
            if i == 0:
                flag = True
            count += 1

        else:
            if restrictions[i][1] > max_local:
                count += 1
                if i == 0:
                    flag = True
            else:
                curr = restrictions[i][1]
                min_point = min(curr, prev)
                cal = count // 2
                cal2 = min_point + cal
                max_height = min(cal2, max_height)
                max_local = curr
                prev = curr
                curr = 0
                count = 0
        i = i - 1
    else:
        max_local += 1
        count += 1
if abs(0 - max_local) > 1 and flag == False:
    curr = 0
    min_point = 0
    cal = count//2
    cal2 = min_point + cal
    max_height = min(cal2,max_height)
    max_local = 0
max_height = max(max_height,max_local)
print(max_height)'''

















'''nums = [1,2,3]
def backtrack(list1,i,nums,set1):
    if i >= len(nums):
        set1.add(tuple(list1))
        return
    else:
        list1.append(nums[i])
        set1.add(tuple(list1))
        backtrack(list1,i+1,nums,set1)
        print(list1,"before")
        list1.pop()
        print(list1,"after")
        backtrack(list1,i+1,nums,set1)
list1 = []
set1 = set()
backtrack(list1,0,nums,set1)
print(set1)'''







'''from collections import Counter
nums = [1,1,1,2,2,3]
k = 2
dict1 = {}
list1 = []
for item in nums:
    if item not in dict1:
        dict1[item] = 1
    else:
        dict1[item] += 1
for tuple1 in dict1.items():
    list1.append(tuple1)
# print(list1)
count = Counter(list1)
print(count.get)
heap = []
a = heapq.nlargest(k,count.keys(),key= count.get)
print(a)'''
import heapq











'''s = "cd%#*#"
k = 3
lenght = 0
for i in range(len(s)):
    if s[i] == "*":
        if lenght:
            lenght -= 1
    elif s[i] == "#":
        lenght *= 2
    else:
        lenght += 1
if k >= lenght:
    print(".")
for i in reversed(s):
    if i == "*":
        lenght += 1
    elif i == "#":
        lenght = lenght // 2
        if k >= lenght:
            k = k - lenght
    elif i == "%":
        k = lenght - k - 1

    else:
        lenght -= 1
    if k == lenght:
        print(i)
        break
else:
    print(".")'''














'''s = "fviefuro"
hash1 = {}
for item in s:
    if item not in hash1:
        hash1[item] = 1
    else:
        hash1[item] += 1
list1 = ["zero","one","two","three","four","five","six","seven","eight","nine"]
str1 = ""
# i = 0
print(hash1)
while True:
    count = 0
    for i in range(len(list1)):
        # print(hash1,"before")
        flag = False
        print(list1)
        for j in range(len(list1[i])):
            if list1[i][j] in hash1 and hash1[list1[i][j]] > 0:
                # print(i,j,"jhjjh")
                hash1[list1[i][j]] -= 1
            else:
                # print(j,"hjvv",i,list1[i][j],hash1)
                for k in range(0,j):
                    hash1[list1[i][k]] += 1
                # print(list1[i])
                list1.pop(i)
                count += 1
                flag = True
                break
        else:
            str1 = str1 + str(count)
            count += 1
        if flag == True:
            break
        # print(hash1)3
    count_freq = 0
    # print(hash1)
    for item in hash1.values():
        if item > 0:
            count_freq += 1
    if count_freq > 0:
        pass
    else:
        break
ans = [0] * 10
for item in str1:
    print(item)
    ans[int(item)] += 1
str1 = ""
for i in range(len(ans)):
    str1 = str1 + (str(i) * ans[i])
print(str1)'''










'''s = "fviefuro"
hash1 = {}
for i in range(len(s)):
    if s[i] not in hash1:
        hash1[s[i]] = 1
    else:
        hash1[s[i]] += 1
list1 = ["zero","one","two","three","four","five","six","seven","eight","nine"]
list_ans = []
for item in list1:
    dict1 = {}
    for j in item:
        if j not in dict1:
            dict1[j] = 1
        else:
            dict1[j] += 1
    list_ans.append(dict1)
str1 = ""
count = 0
for i in range(len(list_ans)):
    sam = list_ans[i]
    for key in sam.keys():
        # print(key,list_ans[i])
        if key in hash1:
            if hash1[key] >= sam[key]:
                hash1[key] -= 1
            else:
                break
        else:
            break
    else:
        str1 = str1 + str(count)
    count += 1
print(str1)
'''







'''words = ["abcw","baz","foo","bar","xtfn","abcdef"]

max1 = float('-inf')
max2 = float('-inf')

for i in range(len(words)):
    #external
    alph = [0] * 26
    for k in range(len(words[i])):
        cal1 = ord(words[i][k]) - 97
        if alph[cal1] != 0:
            break
        else:
            alph[cal1] = 1
    for j in range(i+1, len(words)):
        alph2 = [0] * 26
        for l in range(len(words[j])):
            cal2 = ord(words[j][l]) - 97
            if alph2[cal2] != 0:
                break
            else:
                alph2[cal2] = 1


'''













'''import heapq
arr =[3,2,1,5,6,4,12,14,9]
k = 4
heap = []
for item in arr:
    heapq.heappush(heap,item)
    if len(heap) > k:
        heapq.heappop(heap)
print(heap)'''






'''ans_list = []
def insert(value):
    ans_list.append(value)
    current = len(ans_list) - 1
    while current > 0:
        parent = (current - 1)//2
        # print(current,parent,ans_list)
        if ans_list[current] < ans_list[parent]:
            ans_list[current],ans_list[parent] = ans_list[parent],ans_list[current]
            current = parent
        else:
            break
def pop():
    if len(ans_list) == 0:
            return None
    print(ans_list)
    root = ans_list[0]
    ans_list[0] = ans_list[-1]
    ans_list.pop()
    current = 0
    while True:
        left = (2 * current) + 1
        right = (2 * current) + 2
        smallest = current
        if left < len(ans_list) and ans_list[left] < ans_list[smallest]:
            smallest = left
        if right < len(ans_list) and ans_list[right] < ans_list[smallest]:
            smallest = right
        if smallest == current:
            break
        ans_list[smallest],ans_list[current] = ans_list[current],ans_list[smallest]
        current = smallest
    return root


arr =[3,2,1,5,6,4,12,14,9]
k = 4
def kth_largest(arr):
    global ans_list
    ans_list = []
    for item in arr:
        insert(item)
        if k < len(ans_list):
            pop()
kth_largest(arr)
print(ans_list)'''





# nums = [9,12,5,10,14,3,10]
# pivot = 10
# list1 = [0] * len(nums)
# j = len(nums) - 1
# for i in range(len(nums)):







'''nums = [2,2]
nums.sort()
window = (len(nums)//3)
ans = []
i = 0
j = window
last = ""
while j < len(nums):
    print(i,j)
    if nums[i] == nums[j] and nums[i] != last:
        last = nums[i]
        ans.append(nums[i])
        i = i + window + 1
        j = j + window + 1
    else:
        i = i + 1
        j = j + 1
print(ans)'''


















'''nums = [1]
sum1 = 0
list1 = []
for i in range(len(nums)):
    list1.append(sum1)
    sum1 += nums[i]
sum1 = 0
for i in range(len(nums)-1,-1,-1):
    abs1 = abs(list1[i] - sum1)
    list1[i] = abs1
    sum1 += nums[i]
print(list1)'''









'''# matrix = [[1,3,5,7],
#           [10,11,16,20],
#           [23,30,34,60],
#           [70,72,81,89]]
matrix = [[1,3,5]]
target = 1
i = 0
j = len(matrix) - 1
print(i,j)
while i <= j:
    mid = (i+j)//2
    if target >= matrix[mid][0] and target <= matrix[mid][-1]:
        mid_arr = matrix[mid]
        a = 0
        b = len(mid_arr) - 1
        flag = False
        while a <= b:
            mid1 = (a + b)//2
            if target == mid_arr[mid1]:
                flag = True
                print(True)
                break
            elif target < mid_arr[mid1]:
                print()
                b = mid1 - 1
                print(a,b)
            elif target > mid_arr[mid1]:
                a = mid1 + 1
        else:
            print(False)
            break
        if flag == True:
            break
    elif target < matrix[mid][0]:
        j = mid - 1
    elif target > matrix[mid][0] and target > matrix[mid][-1]:
        i = mid + 1
'''




'''nums = [1,3,4,2,2]
i = 0
while i < len(nums):
    find = nums[i] - 1

    if nums[i] != nums[find]:
        nums[i],nums[find] = nums[find],nums[i]
    else:
        if i != find:
            print(nums[i])
            break
        else:
            # print(nums[i])
            i = i + 1'''




'''num1 = 4848
num2 = 4848
count = 0
for i in range(num1,num2+1):
    str1 = str(i)
    for k in range(1,len(str1)-1):
        if int(str1[k-1]) < int(str1[k]) > int(str1[k+1]) or int(str1[k-1]) > int(str1[k]) < int(str1[k+1]):
            count += 1
print(count)'''







'''landStartTime = [99]
landDuration = [59]
waterStartTime = [99,54]
waterDuration = [85,20]
land_arr = []
for i in range(len(landStartTime)):
    check1 = landStartTime[i] + landDuration[i]
    land_arr.append(check1)
land_arr.sort()
min1 = float('inf')
for i in range(len(waterStartTime)):
    check1 = waterStartTime[i] + waterDuration[i]
    a = 0
    b = len(land_arr) - 1
    while a <= b:
        mid = (a + b)//2
        if land_arr[mid] > waterStartTime[i]:
            total = land_arr[mid] + waterDuration[i]
            min1 = min(min1,total)
            b = mid -1
        else:
            min1 = min(min1,check1)
            a = mid + 1

water_arr = []
for i in range(len(waterStartTime)):
    check1 = waterStartTime[i] + waterDuration[i]
    water_arr.append(check1)
water_arr.sort()
for i in range(len(landStartTime)):
    check1 = landStartTime[i] + landDuration[i]
    a = 0
    b = len(water_arr) - 1
    while a <= b:
        mid = (a+b)//2
        if water_arr[mid] > landStartTime[i]:
            total = water_arr[mid] + landDuration[i]
            min1 = min(min1,total)
            b = mid - 1
        else:
            min1 = min(min1,check1)
            a = mid + 1
print(min1)'''





# copy_watestartime = waterStartTime.copy()
# copy_waterduration = waterDuration.copy()
#
# print(land_arr)



















'''nums = [0,0,2,0,0,0,2,0,1,2,1,2,2,2,1,2,0,2,0,1,0,0,2,0,2,0,1,1,1,1,1,1,0,1,1,0,1,2,0,0,1,2,0,1,2,2,0,2,2,1,1,2,2,1]
i = 0
j = len(nums) - 1
while i < j:
    if nums[i] == 0:
        i = i + 1
    if nums[j] == 0:
        nums[i],nums[j] = nums[j],nums[i]
        i = i + 1
    else:
        # flag = True
        j = j - 1
print(nums)
print(nums[i+1])
print(i,j)
j = len(nums) - 1
while i < j:
    if nums[i] == 1:
        i = i + 1
    # if nums[i] == 0 and i+1 == j and nums[j] ==  1:
    #     i = i + 1
    #     j = j - 1
    if nums[j] == 1:
        nums[i], nums[j] = nums[j], nums[i]
        i = i + 1
    else:
        j = j - 1
    # print(nums)
print(nums)'''

















'''nums = [1,2,3,2,-9,12]
max_sum = float('-inf')
toatl_sum1 =  0
main_list1 = []
list1 = []
for i in range(len(nums)):
    toatl_sum1 = toatl_sum1 + nums[i]
    list1.append(nums[i])
    if toatl_sum1 < 0:
        if max_sum < toatl_sum1:
            main_list1 = list1
        max_sum = max(max_sum,toatl_sum1)
        toatl_sum1 = 0
        list1 = []
    else:
        if toatl_sum1 > max_sum:
            main_list1 = list1
        max_sum = max(max_sum,toatl_sum1)
print(max_sum)
print(main_list1)
'''















'''landStartTime = [5]
landDuration = [3]
waterStartTime = [1]
waterDuration = [10]


min1 = float('inf')
for i in range(len(landStartTime)):
    a = landStartTime[i]
    b = landDuration[i]
    check1 = a+b
    for j in range(len(waterStartTime)):
        a = waterStartTime[j]
        b = waterDuration[j]
        if check1 > a:
            total = check1 + b
            min1 = min(min1,total)
        else:
            total = a + b
            min1 = min(min1,total)
for i in range(len(waterStartTime)):
    a = waterStartTime[i]
    b = waterDuration[i]
    print(a, b)
    check1 = a + b
    for j in range(len(landStartTime)):
        a = landStartTime[j]
        b = landDuration[j]
        if check1 > a:
            total = check1 + b
            print(total)
            min1 = min(min1,total)
        else:
            total = a + b
            min1 = min(min1,total)
print(min1)
'''













# nums = [1,1,5,1,1]
# str1 = ""
# for i in nums:
#     str1 = str1 + str(i)
# int1 = int(str1)
# i = 0
# j = len(nums) - 1
# while i <= j:
#     if nums[i] < nums[j]:
#         if i+1 == j:
#             nums[i], nums[j] = nums[j], nums[i]
#             i = i + 1
#         else:
#             # nums[i], nums[j] = nums[j], nums[i]
#             i = i + 1
#             # j = j - 1
#     elif nums[i] == nums[j]:
#         j = j - 1
#     else:
#         i = i + 1
#         # j = j - 1
#     str2 = ""
#     int2 = 0
#     for item in nums:
#         str2 = str2 + str(item)
#         int2 = int(str2)
#     if int1 < int2:
#         print(nums)
#         break
# else:
#     print(nums)








'''numRows = 5
def rec(n):
    if n == 0 or n == 1:
        return 1
    return rec(n-1) + rec(n-2)'''







'''matrix = [[1,2,3,4],
          [5,0,7,8],
          [0,10,11,12],
          [13,14,15,0]]
list1_row = []
list2_col = []
for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        if matrix[i][j] == 0:
            list1_row.append(i)
            list2_col.append(j)
while list1_row:
    last = list1_row.pop()
    for i in range(len(matrix[0])):
        matrix[last][i] = 0
while list2_col:
    last = list2_col.pop()
    for i in range(len(matrix)):
        matrix[i][last] = 0
print(matrix)'''











'''mass = 1
asteroids = [1,2,3,4,5,6,7,8]
asteroids.sort()
print(asteroids)
stack = []
for i in range(len(asteroids)):
    if mass > asteroids[i]:
        mass = mass + asteroids[i]
    else:
        stack.append(asteroids[i])
print(stack)
while stack:
    last_one = stack.pop()
    if mass >= last_one:
        mass = mass + last_one
    else:
        print(False)
        break
else:
    print(True)'''








# sum1 = sum(asteroids)
# for i in range(len(asteroids)-1,-1,-1):
#     check1 = asteroids[i]
#     cal1 = sum1 - check1
#     cal = cal1 + mass
#     if cal < check1:
#         print(False)
#         break
# else:
#     print(True)







'''s ="PAYPALISHIRING"
numRows = 2
count = 0
flag = True
list1 = []
list2 = [""] * numRows
i = 0
while i < len(s):
    if count == 0:
        if flag == True:
            # sample1 = [""] * numRows
            # if list2 != sample1:
            #     list1.append(list2)
            flag = False
            list2 = [""] * numRows
        else:
            flag = True
    elif count == numRows:
        list1.append(list2)
        list2 = [""] * numRows
        flag = True
        count -= 2
    if flag == False:
        list2[count] = s[i]
        count += 1
    else:
        # sample1 = [""] * numRows
        # if sample1 != list2:
        #     list1.append(list2)
        list2 = [""] * numRows
        list2[count] = s[i]
        list1.append(list2)
        list2 = [""] * numRows
        count -= 1
    i = i + 1
if list2 != ([""] * numRows):
    print("df")
    list1.append(list2)
# print(list1)
str1 = ""
for i in range(len(list1[0])):
    for j in range(len(list1)):
        if list1[j][i] != "":
            str1 = str1 + list1[j][i]

print(str1)
'''







#
# s = "PAYPALISHIRING"
# numRows = 4
# count = 0
# list1 = []
# i = 0
# flag = False
# list2 = []
# while i < len(s):
#     if count == 0:
#         list2 = [""] * numRows
#         flag = False
#     if flag == False:
#         list2[count] = s[i]
#         i = i + 1
#         count += 1
#     else:
#         list1.append(list2)
#         list2 = [""] * numRows
#         count = count - 1
#         list2[count] = s[i]
#         i = i + 1
#     if count == numRows-1:
#         # count = count - 1
#         if i < len(s):
#             list2[count] = s[i]
#         i = i + 1
#         count -= 1
#         list1.append(list2)
#         flag = True
#         # count = count - 1
#         list2 = [""] * numRows
#         if i < len(s):
#             list2[count] = s[i]
#         i = i + 1
# sample1 = [""] * numRows
# if list2 != sample1:
#     list1.append(list2)
# print(list1)














'''
    # def longestPalindrome(self, s: str) -> str:
s = "fkwwkkf"
max_length = 0
max_str1 = ""
set1 = set()
for i in range(len(s)):
    j = i
    k = i + 1
    str1 = ""
    flag = False
    while j > -1 and k < len(s):
        if s[j] == s[k]:
            str1 = s[j] + str1
            str1 = str1 + s[k]
            j = j - 1
            k = k + 1
        else:
            if str1 != "":
                if s[j + 1] == s[k] and flag == False and s[j+2] == s[k-1]:
                    str1 = str1 + s[k]
                    flag = True
                    k = k + 1
                    # break
                elif s[j] == s[k - 1] and flag == False and s[k-2] == s[j+1]:
                    str1 = s[j] + str1
                    flag = True
                    j = j - 1
                    # break
                else:
                    break
            elif str1 == "":
                if flag == False:
                    str1 = str1 + s[k]
                    k = k + 1
                    flag = True
                else:
                    break
    if j == -1 and k < len(s) and flag == False:
        j = 0
        if s[j] == s[k]:
            str1 = s[j] + str1
    elif k == len(s) and j > -1 and flag == False:
        k = len(s) - 1
        if s[j] == s[k]:
            str1 = str1 + s[k]

    if max_length < len(str1):
        max_length = len(str1)
        max_str1 = str1
print(max_str1)
'''

'''nums = [1,2,3,4,5,6,7,8]
k = 2
check1 = k % len(nums)
k = check1
flag = False
if len(nums) // 2 <= k:
    i = 0
    j = len(nums) - 1
    for _ in range(len(nums)//2):
        nums[i],nums[j] = nums[j],nums[i]
        i = i + 1
        j = j - 1
    flag = True
else:
    i = 0
    j = len(nums) - 1
    for _ in range(k):
        nums[i],nums[j] = nums[j],nums[i]
        i = i + 1
        j = j - 1
i = 0
j = k - 1
for _ in range(k//2):
    nums[i],nums[j] = nums[j],nums[i]
    i = i + 1
    j = j - 1
if flag == True:
    i = k
    j = len(nums) - 1
    while j > i:
        nums[i],nums[j] = nums[j],nums[i]
        i = i + 1
        j = j - 1
else:
    print(nums)
    j = (len(nums) - 1) - k
    i = k
    while j > i:
        nums[i],nums[j] = nums[j],nums[i]
        i = i + 1
        j = j - 1
    i = k
    j = len(nums)-1
    while j > i:
        nums[i],nums[j] = nums[j],nums[i]
        i = i + 1
        j = j - 1'''
    # j = len(nums) - 1
    # i = (len(nums) - 1) - k
    # print(nums)
    # print(i,j)
    # while i > k:
    #     nums[i],nums[j] = nums[j],nums[i]
    #     i = i - 1
    #     j = j - 1
    # print(i,j,nums)
    # while j > i:
    #     nums[i],nums[j] = nums[j],nums[i]
    #     i = i + 1
    #     j = j - 1
    # print(nums)


'''    # print(nums)
    # i = len(nums) - k
    # j = len(nums) - 1
    # while j > i:
    #     nums[i],nums[j] = nums[j],nums[i]
    #     i = i + 1
    #     j = j - 1'''



'''cost = [5,3,4,1,3,2]
min1 = float('inf')
arr = []
for i in range(len(cost)):
    min1 = min(cost[i],min1)
    arr.append(min1)
print(arr)'''








'''hash1 = {}
str2 = "abcdefghijklmnopqrstuvwxyz"
str3 = ""
j = 0
k = 2

for i in range(len(str2)):
    str3 = str3 + str2[i]
    if k == 7 or k == 9:
        if j == 3:
            hash1[str(k)] = str3
            j = 0
            k = k + 1
            str3 = ""
        else:
            j = j + 1
    else:
        if j == 2:
            hash1[str(k)] = str3
            k = k + 1
            j = 0
            str3 = ""
        else:
            j = j + 1

digits = "23"
lenght = 0
list1 = []
str1 = ""
ans = []
def backtracking(lenght,list1,ans):
    if lenght == len(digits):
        ans.append("".join(list1))
        return

    key = hash1[digits[lenght]]
    for i in range(len(key)):
        list1.append(key[i])
        print(backtracking(lenght+1,list1,ans))
        list1.pop()

backtracking(lenght,list1,ans)

print(ans)'''



'''nums = [10,12,13,14]
min1 = float('inf')
for i in range(len(nums)):
    str1 = str(nums[i])
    sum1 = 0
    for j in range(len(str1)):
        sum1 = sum1 + int(str1[j])
    min1 = min(min1,sum1)
print(min1)'''







'''nums = [1,3,2]
flag = False
max1 = nums[0]
for i in range(len(nums)-1):
    if nums[i] > nums[i+1]:
        if flag == False:
            if nums[i+1] <= max1:
                flag = True
            else:
                print(False)
                break
        elif flag == True:
            print(False)
            break
    elif nums[i] < nums[i+1]:
        if flag == True:
            if max1 >= nums[i+1]:
                pass
            else:
                print(False)
                break
else:
    print(True)
'''










'''class TrieNode:
    def __init__(self):
        self.children = {}
        self.End_of_word = False
root = TrieNode()
def insert(word):
    node = root
    for key in word:
        if key not in node.children:
            node.children[key] = TrieNode()
        node = node.children[key]
    node.End_of_word = True
def prefix(word):
    node = root
    count = 0
    for key in word:
        # print(root.children["1"].children)
        if key not in node.children:
            break
            # return count
        else:
            count += 1
        node = node.children[key]
    return count


arr1 = [1,10,100]
arr2 = [1000]
for item in arr2:
    item = str(item)
    insert(item)
max1 = 0
for item in arr1:
    item = str(item)
    a = prefix(item)
    max1 = max(max1,a)
print(max1)'''












'''a = [2,3,1]
b = [3,1,2]
set1 = set()
set2 = set()
list1 = []
pre = 0
for i in range(len(a)):
    if a[i] not in set2:
        set1.add(a[i])
    else:
        pre += 1
    if b[i] not in set1:
        set2.add(b[i])
    else:
        pre += 1
    list1.append(pre)
print(list1)
'''







'''x = 1534236469
flag = False
if x < 0:
    x = 0 - (x)
    flag = True
ans = 0
while x != 0:
    rem = x % 10
    ans = (ans*10) + rem
    x = x // 10
if flag == True:
    ans = 0 - ans
if ans >= -2147483648 and ans <=  2147483647:
    print(ans)
else:
    print(0)'''






'''words = ["abcd"]
weights = [7,5,3,4,3,5,4,9,4,2,2,7,10,2,5,10,6,1,2,2,4,1,3,4,4,5]
hash1 = {}
str1 = "abcdefghijklmnopqrstuvwxyz"
j = 25
for i in range(len(str1)):
    hash1[i] = str1[j]
    j = j - 1
str1 = ""
for item in words:
    total = 0
    for j in item:
        cal = ord(j) - 97
        total += weights[cal]
    check1 = total % 26
    str1 = str1 + hash1[check1]
print(str1)'''









'''import requests
from bs4 import BeautifulSoup

def diagram(tokens):
    entries = []
    i = 0
    while i < len(tokens) - 2:
        try:
            x = int(tokens[i])
            char = tokens[i + 1]
            y = int(tokens[i + 2])
            entries.append((x, y, char))
            i += 3
        except Exception as e:
            i += 1
    max_x = max(x1 for x1, a,b in entries)
    max_y = max(y1 for a, y1, b in entries)

    grid = [[" " for _ in range(max_x + 1)] for _ in range(max_y + 1)]
    for x, y, char in entries:
        grid[y][x] = char
    for row in grid:
        def print1(row):
            return ("".join(row))
        print(print1(row))
def decode(doc_url):
    response = requests.get(doc_url)
    soup = BeautifulSoup(response.text, "html.parser")
    text = soup.get_text(" ")
    tokens = text.split()
    diagram(tokens)

link = "https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub"
decode(link)'''





# import requests
# from bs4 import BeautifulSoup
#
#
# def decode_secret_message(doc_url):
#     # Fetch document HTML
#     response = requests.get(doc_url)
#     response.raise_for_status()
#
#     soup = BeautifulSoup(response.text, "html.parser")
#     text = soup.get_text(" ")
#     print(text)
#
#     # Extract rows containing: x y character
#     entries = []
#
#     for line in text.splitlines():
#         parts = line.strip().split()
#         print(parts)
#
#         # Expect format: x y char
#         if len(parts) >= 3:
#             try:
#                 x = int(parts[0])
#                 y = int(parts[1])
#                 char = parts[2]
#
#                 entries.append((x, y, char))
#             except ValueError:
#                 continue
#     if not entries:
#         print("No valid data found.")
#         return
#
#     # Find grid size
#     max_x = max(x for x, _, _ in entries)
#     max_y = max(y for _, y, _ in entries)
#
#     # Create empty grid
#     grid = [[" " for _ in range(max_x + 1)] for _ in range(max_y + 1)]
#
#     # Fill grid
#     for x, y, char in entries:
#         grid[y][x] = char
#
#     # Print correctly oriented letters
#     for row in grid:
#         print("".join(row))
#
#
# # Example usage
# decode_secret_message("https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub")
#



'''nums = [6,1,4]
k = 5
min_arr = [0] * len(nums)
min1 = float('inf')
for i in range(len(nums)-1,-1,-1):
    if nums[i] < min1:
        min1 = nums[i]
    min_arr[i] = min1
max_arr = [0] * len(nums)
max1 = 0
for i in range(len(nums)):
    if nums[i] > max1:
        max1 = nums[i]
    max_arr[i] = max1
cal1 = float('inf')
index_min = float('inf')
for i in range(len(min_arr)):
    cal2 = max_arr[i] - min_arr[i]
    if cal1 >= cal2:
        if cal2 <= k:
            if index_min >= i:
                cal1 = cal2
                index_min = i
print(index_min)'''








'''nums = [2,0,1,2,2,2,2,2]
start = 0
end = len(nums)-1
while start < end:
    if'''

















'''nums =  [2,0,0,1,0,0,2]
i = 0
j = 0
min_abs = float('inf')
while i < len(nums) and j < len(nums):
    if nums[i] == 1 and  nums[j] == 2:
        check1 = abs(i - j)
        min_abs = min(min_abs,check1)
        if i > j:
            j = j + 1
        else:
            i = i + 1
    if nums[i] == 1:
        pass
    else:
        i = i + 1
    if nums[j] == 2:
        pass
    else:
        j = j + 1
print(min_abs)'''









'''nums = [2,3,2,4,5,6,2]
def func(i):
    if i == -1:
        return nums[-1]
    elif i < -1:
        return 0
    return max(func(i-1), nums[i] + func(i-2))
print(func(len(nums)-1))'''



'''nums = [11,13,15,17]
start = 0
end = len(nums)-1
last = nums[-1]
while start < end:
    mid = (start + end)//2
    if nums[mid] > last:
        start = mid+1
    else:
        end = mid
        last = nums[mid]
print(last)'''














'''nums = [20744,7642,19090,9992,2457,16848,3458,15721]
limit = 22891
list1 = []
j = len(nums) - 1
for i in range(len(nums)//2):
    list1.append((nums[i],nums[j]))
    j = j - 1
ans = float('inf')
for i in range(2,(limit*2)+1):
    count = 0
    for a,b in list1:
        if i == (a+b):
            continue
        elif 1 <= i-a <= limit or 1 <= i-b <= limit:
            count += 1
        else:
            count += 2
    ans = min(ans,count)
print(ans)'''




'''nums = [20744,7642,19090,9992,2457,16848,3458,15721]
limit = 22891
count_less_limit = 0
count_more_limit = 0
hash1_less_limit = {}
hash1_more_limit = {}
max_less_limit = 0
min_more_limit = float('inf')
j = len(nums) - 1
for i in range(len(nums)//2):
    cal = nums[i] + nums[j]
    if cal > limit:
        if cal not in hash1_more_limit:
            hash1_more_limit[cal] = 1
        else:
            hash1_more_limit[cal] += 1
        count_more_limit += 1
        min_more_limit = min(min_more_limit,cal)
    else:
        if cal not in hash1_less_limit:
            hash1_less_limit[cal] = 1
        else:
            hash1_less_limit[cal] += 1
        count_less_limit += 1
        max_less_limit = max(max_less_limit,cal)
    j = j - 1
dict1 = {}
value1 = 1
rounding = 0
print(hash1_more_limit,hash1_less_limit)
if count_less_limit < count_more_limit:
    dict1 = hash1_more_limit
    rounding = min_more_limit
else:
    dict1 = hash1_less_limit
    rounding = max_less_limit
flag = False
for key, value in dict1.items():
    if value > value1:
        flag = True
        value1 = value
        rounding = key
if flag == False:
    print(len(nums)//2)
ans = 0
print(rounding)
j = len(nums)- 1
for i in range(len(nums)//2):
    cal = nums[i] + nums[j]
    if cal == rounding:
        pass
    else:
        if cal > rounding:
            print(cal, nums[i], nums[j])
            max2 = max(nums[i],nums[j])
            cal2 = abs(cal - rounding)
            max2 = max2 - cal2
            if max2 <= 0:
                print("vhd")
                ans += 2
            else:
                ans += 1
        elif cal < rounding:
            # print(cal,nums[i],nums[j])
            min2 = min(nums[i],nums[j])
            cal2 = abs(rounding - cal)
            min2 = min2 + cal2
            if min2 > limit:
                print("uururu")
                ans += 2
            else:
                ans += 1
    j = j - 1
print(ans)'''












'''capacity = [1,5,3,7]
itemSize = 3
min1 = -1
capacity_box = float('inf')
for i in range(len(capacity)):
    if capacity[i] >= itemSize:
        if capacity_box > capacity[i]:
            min1 = i
            capacity_box = capacity[i]
print(min1)'''




'''nums = [28,50,76,80,64,30,32,84,53,8]
limit = 84
half = limit//2
hash1 = {}
j = len(nums)-1
sum1 = 0
for i in range(len(nums)//2):
    cal = nums[i] + nums[j]
    if cal not in hash1:
        hash1[cal] = 1
    else:
        hash1[cal] += 1
    j = j - 1
if limit %  2 != 0:
    half += 1
max1 = 0
value1 = 0
for key, value in hash1.items():
    # sum1 = sum1 + key
    # sum1 = sum1 + nums[j]
    if value > value1:
        max1 = key
        value1 = value
max1 = 36
ans = 0
j = len(nums) - 1
for i in range(len(nums)//2):
    cal = nums[i] + nums[j]
    min1 = min(nums[i],nums[j])
    max2 = max(nums[i],nums[j])
    if cal == max1:
        pass
    else:
        if cal > max1:
            if min1 > max1:
                ans += 2
            else:
                ans += 1
        elif cal < max1:
            if max2 < max1:
                ans += 2
            else:
                ans += 1


    j = j - 1
print(ans)
print(hash1)
print(max1)''











'''
'''nums = [2, 1, 1, 2]
dp = [0] * (len(nums) + 1)
for i in range(len(nums)):
    cal1 = dp[i]
    cal2 = nums[i]
    if i > 0:
        cal2 = nums[i] + dp[i-1]
    dp[i+1] = max(cal1,cal2)
print(dp[-1])'''


'''nums = [1, 2, 3]
dp = [-1] * len(nums)
i = len(nums) - 1
def func(i):
    print(i)
    if i == 0:
        dp[i] = nums[i]
        return dp[i]
    elif i < 0:
        return 0
    if dp[i] != -1:
        return dp[i]
    dp[i] =  max(func(i-1), (nums[i] + func(i-2)))
    return dp[i]
print(func(i))'''




'''nums = [1, 2, 3, 2, 1, 4,5,6,7]
def func(i):
    if i == 0 or i == 1:
        return nums[i]
    elif i == 2:
        return nums[i] + nums[i-2]
    check1 = func(i-2)
    check2 = func(i-3)
    a = nums[i] + max(func(i-2),func(i-3))
    list1.append(a)
    i = i - 1
    if i == 3:
        b = nums[i] + max(func(i - 2), func(i - 3))
        list1.append(b)
        return b
    return (a)

list1 = []
print(func(len(nums)-1))
print(list1)'''

# nums = [1, 2, 3, 2, 1, 4,5,6,7]


# def func(i):
#     if i == 0:
#         return nums[i]







'''nums = [1, 1, 2, 2]
hash1 = {}
for i in range(len(nums)):
    if nums[i] not in hash1:
        hash1[nums[i]] = 1
    else:
        hash1[nums[i]] += 1
find_num = float('inf')
freq = 0
for key, value in hash1.items():
    if key < find_num:
        find_num = key
        freq = value
second_num = float('inf')
for key, value in hash1.items():
    if freq != value:
        if second_num > key > find_num:
            second_num = key
print(find_num,second_num)'''





'''grid = [[40,10],[30,20]]
k1 = 1

# [[3,4,8,12],
# [2,11,10,16],
# [1,7,6,15],
# [5,9,13,14]]

# k1 = 2
m = len(grid)
n = len(grid[0])
div = 0
if m < n:
    div = m // 2
else:
    div = n//2
matrix = [[0 for i in range(len(grid[0]))] for j in range(len(grid))]
matrix2 = []
count = 0
while count < div:
    list1 = []
    for j in range(count,len(grid[0])-count):
        list1.append(grid[count][j])
    for k in range(count+1,len(grid) - count):
        list1.append(grid[k][len(grid[0])-1-count])
    for k in range((len(grid[0])-1)-count-1, count-1,-1):
        list1.append(grid[(len(grid)-1)-count][k])
    for k in range((len(grid)-1)-count-1,count-1+1,-1):
        list1.append(grid[k][count])
    count += 1
    matrix2.append(list1)
count = 0
l = 0
while l < div:
    len_inner_list= len(matrix2[l])
    rem = k1 % len_inner_list
    start = rem
    for j in range(count,len(grid[0])-count):
        matrix[count][j] = matrix2[l][start]
        print(matrix,start)
        # print(matrix2[l][start])
        start += 1
        if start == len_inner_list:
            start = 0
    for k in range(count+1,len(grid) - count):
        matrix[k][len(grid[0])-1-count] = matrix2[l][start]
        start += 1
        if start == len_inner_list:
            start = 0
    for k in range((len(grid[0])-1)-count-1, count-1,-1):
        matrix[(len(grid)-1)-count][k] = matrix2[l][start]
        start += 1
        if start == len_inner_list:
            start = 0
    for k in range((len(grid)-1)-count-1,count-1+1,-1):
        matrix[k][count] = matrix2[l][start]
        start += 1
        if start == len_inner_list:
            start = 0
    l = l + 1
    count += 1
print(matrix)'''











'''bulbs = [100,100]
hash1 = {}
for i in range(len(bulbs)):
    if bulbs[i] not in hash1:
        hash1[bulbs[i]] = 1
    else:
        hash1[bulbs[i]] += 1
list1 = []
for key, value in hash1.items():
    if value % 2 != 0:
        list1.append(key)
print(list1)'''






'''words =["abcd","def","xyz"]
weights = [5,3,12,14,1,2,3,2,10,6,6,9,7,8,7,10,8,9,6,9,9,8,3,7,7,2]
str1 = "abcdefghijklmnopqrstuvwxyz"
# print(len(str1))
count = 0
hash1 = {}
for i in range(len(str1) -1,-1,-1):
    hash1[count] = str1[i]
    count += 1
k = 0
str_ans = ""
for i in range(len(words)):
    sum1 = 0
    for j in range(len(words[i])):
        print(weights[k])
        sum1 += weights[k]
        k = k + 1
    cal = sum1 % 26
    # print(sum1)
    str_ans += hash1[cal]
print(str_ans)
print(hash1)'''







# grid = [[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]]
# k = 2
# matrix = [[0 for i in range(len(grid[0]))] for j in range(len(grid))]
# list1 = []








'''nums = [4,1,2]
numb = len(nums)
sum1 = sum(nums)
count = 0
for i in range(len(nums)-1):
    sum1 = sum1 - nums[i]
    numb = numb - 1
    ave = (sum1//numb)
    if nums[i] > ave:
        count += 1
print(count)'''









'''from collections import deque
sequence = "bababa"
word = "aba"
list1 = [0] * (len(sequence) + 1)
word_freq = deque()
for i in word:
    word_freq.append(i)
window_freq = deque()
i = 0
max1 = 0
for j in range(len(sequence)):
    if j < len(word):
        window_freq.append(sequence[j])
    else:
        window_freq.popleft()
        window_freq.append(sequence[j])
        i = i + 1
    if window_freq == word_freq:
        i = i + 1
        j = j + 1
        ith_index = list1[i-1]
        list1[j] = ith_index + 1
        max1 = max(max1,list1[j])
        i = i - 1
        j = j - 1
print(list1)
print(max1)'''






'''
from collections import deque
sequence = "aaaabab"
word = "aa"
list1 = [0] * len(sequence)
set1 = set(list(sequence))
set2 = set(list(word))
if len(set1) == 1 and set1 == set2:
    cal = len(sequence)// len(word)
    print(cal)
word_freq = deque()
for i in word:
    word_freq.append(i)
window_freq = deque()
i = 0
boudry = 0
count = 0
max1 = 0
for j in range(len(sequence)):
    if j < len(word):
        window_freq.append(sequence[j])
    else:
        window_freq.popleft()
        window_freq.append(sequence[j])
        i = i + 1
    if window_freq == word_freq:
        if boudry > i:
            max1 = max(max1,count)
            count = 0
            count += 1
            boudry = j+1
        elif boudry < i:
            max1 = max(max1, count)
            count = 0
            count += 1
            boudry = j+1
        elif boudry == i:
            count += 1
            boudry = j+1
max1 = max(max1,count)
print(max1)'''















'''boxGrid = [["#","#","*",".","*","."],
              ["#","#","#","*",".","."],
              ["#","#","#",".","#","."]]

for i in range(len(boxGrid)):
    count = 0
    for j in range(len(boxGrid[i])):
        if boxGrid[i][j] == "*":
            boxGrid[i][j] = count
            count = 0
        elif boxGrid[i][j] == "#":
            count += 1
    boxGrid[i].append(count)
for i in range(len(boxGrid)-1,-1,-1):
    check1 = 0
    for j in range(len(boxGrid[i])-1,-1,-1):
        if boxGrid[i][j] != "." and boxGrid[i][j] != "#":
            check1 = boxGrid[i][j]
            boxGrid[i][j] = "*"
        elif check1 > 0:
            boxGrid[i][j] = "#"
            check1 -= 1
        else:
            boxGrid[i][j] = "."
    boxGrid[i].pop()
main_lsit1 = []
for i in range(len(boxGrid[0])):
    list1 = []
    for j in range(len(boxGrid)-1,-1,-1):
        list1.append(boxGrid[j][i])
    main_lsit1.append(list1)
print(main_lsit1)'''










# s = ""
# max1 = 0
# i = 0
# j = 0
# count1 = 0
# list1 = [-1] * 256
# while j < len(s):
#     cal = ord(s[j]) - 97
#     list1[cal] += 1
#     set1 = set(list1)
#     if len(set1) == 2 and 0 in set1 and -1 in set1:
#         count1 += 1
#         j = j + 1
#     else:
#         cal = ord(s[i]) - 97
#         list1[cal] -= 1
#         i = i + 1
#         j = j + 1
#     max1 = max(max1, count1)
#     if count1 < 0:
#         count1 = 0
# print(max1)







# list1_alphabet = []
# str1 = ""
# for i in range(len(s)):
#     if "a"<= s[i] <= "z":
#         str1 += s[i]
#     else:
#         list1_alphabet.append(str1)
#         str1 = ""
# if str1 != "":
#     list1_alphabet.append(str1)
#
# max1 = 0
# for item in list1_alphabet:
#     s = item


'''n = 4
dp = [-1] * (n+1)
def stair(dp,n):
    print(dp)
    if n <= 2:
        return n
    if dp[n] != -1:
        return dp[n]
    dp[n] = stair(dp,n-1) + stair(dp,n-2)
    return dp[n]
print(stair(dp,n))
print(dp)

n = 7
def fibo(dp,n):
    print(dp)
    if n <= 1:
        return n
    if dp[n] != -1:
        return dp[n]
    dp[n] = fibo(dp,n-1) + fibo(dp,n-2)
    return dp[n]
dp = [-1] * (n+1)
print(fibo(dp,n))
print(dp)'''





'''str1 = "ABCABC"
str2 = "ABC"
set1 = set(list(str1))
set2 = set(list(str2))

int_str1 = 0
int_str2 = 0
hash1 = {}
list1 = ""
for i in str1:
    cal = ord(i) - 64
    int_str1 = (int_str1 * 10) + cal
    list1 = list1 + i
    hash1[int_str1] = list1
for i in str2:
    cal = ord(i) - 64
    int_str2 = (int_str2 * 10) + cal
# print(int_str1,int_str2)
divide = 0
larget = 0
for i in range(len(str1)):
    cal = ord(str1[i]) - 64
    divide = (divide * 10) + cal
    if int_str1 % divide == 0 and int_str2 % divide == 0:
        larget = divide
check1 = ""
if larget in hash1:
    alph = hash1[larget]

    alphh_list = set(list(alph))
    if len(alphh_list) == 1:
        if len(set1) == 1 and len(set2) == 1:
            print(alph)
        else:
            print("")
    else:
        check1 = alph
else:
    print("")
list1 = list(set1)
list2 = list(set2)
hash1 = {}
hash2 = {}
for item in list1:
    hash1[item] = False
for item in list2:
    hash2[item] = False
for item in check1:
    if item in hash1:
        hash1[item] = True
    if item in hash2:
        hash2[item] = True
for value in hash1.values():
    if value == False:
        print("")
        break
for value in hash2.values():
    if value == False:
        print("")
        break
print(check1)'''

'''matrix = [[1,2,3],
          [4,5,6],
          [7,8,9]]
m = len(matrix)
n = len(matrix[0])
dp = [["false" for i in range(n)] for j in range(m)]
k = 0
count = 0
ans = []
while k < m*n:
    for i in range(count, n - count):
        if dp[count][i] != "false":
            count += 1
            break
        else:
            ans.append(matrix[count][i])
            dp[count][i] = True
            k = k + 1

    for i in range(count + 1, m - count):
        if dp[i][n - count - 1] != "false":
            count += 1
            break
        else:
            ans.append(matrix[i][n - count - 1])
            dp[i][n - count - 1] = True
            k = k + 1
    for i in range((n - count - 2), count - 1, -1):
        print(i)
        if dp[m - count - 1][i] != "false":
            count += 1
            break
        else:
            ans.append(matrix[m - count - 1][i])
            dp[m - count - 1][i] = True
            k = k + 1

    for i in range((m - count - 2), count - 1, -1):
        if dp[i][count] != "false":
            count += 1
            break
        else:
            ans.append(matrix[i][count])
            dp[i][count] = True
            k = k + 1

print(dp,ans)'''








# matrix = [[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]
# k = len(matrix) - 1
# inre = 0
# if len(matrix) % 2 != 0:
#     inre += 1
# for i in range((len(matrix)//2)):
#     l = len(matrix[i]) - 1
#     for j in range((len(matrix[i])//2)+inre):
#         matrix[i][j],matrix[j][k],matrix[k][l],matrix[l][i] = matrix[l][i], matrix[i][j],matrix[j][k],matrix[k][l]
#         l = l - 1
#     k = k - 1
# print(matrix)

# a = matrix[i][j]
# b = matrix[j][k]
# c = matrix[k][l]
# d = matrix[l][i]
# print(a,b,c,d)
# matrix[j][k] = a
# matrix[k][l] = b
# matrix[l][i] = c
# matrix[i][j] = d


# matrix[i][j],matrix[i][l],matrix[k][l],matrix[l][i] = matrix[l][i],matrix[i][j],matrix[i][l],matrix[i][j]



'''from collections import deque
s = "defdefdefabcabc"
goal = "defdefabcabcdef" 
if len(s) == len(goal):
    pass
else:
    print(False)
list1 = []
queue1 = deque()
for i in range(len(s)):
    queue1.append(s[i])
    list1.append(goal[i])
if list1 == list(queue1):
    print(True)
print(list1,queue1)
for i in range(len(s)):
    pop1 = queue1.popleft()
    queue1.append(pop1)
    if list(queue1) == list1:
        print(True)
        break
else:
    print(False)

print(list1,queue1)'''










'''name = "zlexya"
typed = "aazlllllllllllllleexxxxxxxxxxxxxxxya"
if len(name) <= len(typed):
    pass
else:
    print(False)
i = 0
j = 0
flag = False
last = 0
rev = ""
forw = ""
while j < len(typed) and i < len(name):
    if name[i] == typed[j]:
        i = i + 1
        j = j + 1
        flag = True
    elif name[i] != typed[j]:
        if i > 0:
            if name[i-1] == typed[j]:
                pass
            else:
                print(name[i-1],typed[j])
                print(False)
                break
        j = j + 1
if j < len(typed):
    hold = typed[j-1]
    for k in range(j,len(typed)):
        if typed[k] == hold:
            pass
        else:
            print(False)
            break
if i == len(name):
    print(True)
else:
    print(False)
print(i,j)'''


# name_arr = [0] * 26
# typed_arr = [0] * 26
# for i in range(len(name)):
#     cal = ord(name[i]) - 97
#     name_arr[cal] += 1
# for i in range(len(typed)):
#     cal = ord(typed[i]) - 97
#     typed_arr[cal] += 1
# for i in range(len(name_arr)):
#     if name_arr[i] <= typed_arr[i]:
#
#         pass
#     else:
#         print(False)
#         break
# else:
#     print(True)




'''sequence = "ababc"
word = "ab"
list1 = [0] * 26
for item in word:
    index = 97 - ord(item)
    list1[index] += 1
i = 0
j = 0
while j < len(sequence):'''








# n = 23
# list1 = set()
# count = 0
# for i in range(1,n+1):
#     str1 = str(i)
#     ans = ""
#     flag = False
#     for j in range(len(str1)):
#         if str1[j] == "2":
#             ans += "5"
#         elif str1[j] == "5":
#             ans += "2"
#         elif str1[j] == "6":
#             ans += "9"
#         elif str1[j] == "9":
#             ans += "6"
#         else:
#             if str1[j] == "3" and str1[]
#             # if str1[j] != "0":
#             #     print(i)
#             #     flag = True
#             ans += str1[j]
#     # if flag == False:
#     if i != int(ans):
#         # list1.add(int(ans))
#         list1.add(i)
#         count += 1
# print(count)
# print(list1)
# print(len(list1))





'''num = 7
str1 = ""
while num:
    cal = num % 7
    str1 = str(cal) + str1
    num = num//7
    print(num)
print(str1)'''


'''nums = [4,3,2,6]
f = 0
numsum = sum(nums)
for i in range(len(nums)):
    f = f + (i * nums[i])
# print(f)
res = f
for i in range(len(nums)-1,0,-1):
    # print(numsum - (len(nums)*nums[i]))
    # print(f)
    f = f + (numsum - (len(nums)*nums[i]))
    print(f)
    # print(f)'''










'''num = 342003
k = 3
num2 = str(num)
sub = ""
for i in range(k):
    sub += num2[i]
sub = int(sub)
total = 0
i = 0
j = k
while j < len(num2):
    if sub and num % sub == 0:
        total += 1
    sub = sub - int(num2[i])*(10 **(k-1))
    sub = (sub * 10) + int(num2[j])
    j = j + 1
    i = i + 1
if sub and num % sub == 0:
    total += 1

print(total)
'''



# for i in range((len(num2)-k)+1):
#     str1 = ""
#     for j in range(i, i + k):
#         str1 += num2[j]
#     cal = int(str1)
#     if cal and num % cal == 0:
#         total += 1
# print(total)










'''sequence ="aaabaaaabaaabaaaabaaaabaaaabaaaaba"
word = "aaaba"
if len(word) > len(sequence):
    print(False)
i = 0
j = 0
k = 0
# flag = False
count = 0
max1 = 0
while j < len(sequence):
    if word[k] == sequence[j]:
        k = k + 1
        count += 1
        # flag = True
    else:
        print(j)
        i = j + 1
        # flag = False
        cal = count//len(word)
        max1 = max(max1,cal)
        k = 0
        count = 0
    if k == len(word):
        i = j + 1
        k = 0
    j = j + 1
cal = count // len(word)
max1 = max(max1,cal)
print(max1)'''








'''# grid = [[596,904,960,232,120,932,176],[372,792,288,848,960,960,764],[652,92,904,120,680,904,120],[372,960,92,680,876,624,904],[176,652,64,344,316,764,316],[820,624,848,596,960,960,372],[708,120,456,92,484,932,540]]
grid = [[980,476,644,56],[644,140,812,308],[812,812,896,560],[728,476,56,812]]
x = 84
list1 = []
for i in range(len(grid)):
    for j in range(len(grid[i])):
        list1.append(grid[i][j])
list1.sort()
mid_int = 0
mid_values = []
if len(list1) % 2 == 0:
    mid = len(list1) // 2
    mid_int = (list1[mid-1] + list1[mid])//2
    for i in range(len(list1)):
        if list1[i] == mid_int:
            mid_values.append(mid_int)
            break
    else:
        mid_int = list1[mid-1]
        mid_int1 = list1[mid]
        mid_values.append(mid_int)
        mid_values.append(mid_int1)
else:
    mid = len(list1) // 2
    mid_int = list1[mid]
    for i in range(len(list1)):
        if list1[i] == mid_int:
            mid_values.append(mid_int)
            break
    else:
        mid_int = list1[mid]
        mid_int1 = list1[mid + 1]
        mid_values.append(mid_int)
        mid_values.append(mid_int1)
if len(list1) == 1:
    print(0)
min1 = float('inf')
total = 0
for mid_int in mid_values:
    for j in range(len(list1)):
        now = abs(list1[j] - mid_int)
        if now == 0:
            pass
        if now % x == 0:
            count = now // x
            total += count
        else:
            total = 0
            break
    else:
        min1 = min(min1, total)
    if type(min1) == float:
        print(-1)
print(min1)
print(mid_values)
'''




'''s = "pfpfgi"
hash1 = {}
for item in s:
    if item in hash1:
        hash1[item] += 1
    else:
        hash1[item] = 1
hash2 = {}
for key,value in hash1.items():
    if value not in hash2:
        hash2[value] = key
    else:
        hash2[value] += key
max_group_len = 0
max_group = ""
max_freq = ""
for key,value in hash2.items():
    if len(value) > max_group_len:
        max_group_len = len(value)
        max_freq = key
        max_group = value
    elif len(value) == max_group_len:
        if key > max_freq:
            max_group = value
            max_freq = key
print(max_group)'''






'''import math
str1 = "TAUXXTAUXXTAUXXTAUXXTAUXX"
str2 = "TAUXXTAUXXTAUXXTAUXXTAUXXTAUXXTAUXXTAUXXTAUXX"
# len_str1 = len(str1)
# len_str2 = len(str2)
# root_val = math.ceil(math.sqrt(len_str1)) + 1
# gcd = 0
# for i in range(2,root_val+1):
#     if len_str2 % i == 0 and len_str1 % i == 0:
#         gcd = i
# print(gcd)





list2 = []
max1 = ""
min1 = ""
if len(str1) > len(str2):
    max1 = str1
    min1 = str2
else:
    max1 = str2
    min1 = str1
list1 = []
list2 = []
for i in range(len(min1)):
    list2.append(min1[i])
i = 0
count = 1
min_count = 0
while i < len(max1):
    if min_count == len(min1):
        min_count = 0
        if list1 == list2:
            list1 = []
        else:
            print("")
            break
    else:
        list1.append(max1[i])
        i = i + 1
        min_count += 1
if len(list1) == len(list2):
    if list1 == list2:
        ans = "".join(list1)
        print(ans)
    else:
        print("")

else:
    str_ans = "".join(list1)
    len_str = len(str_ans)
    print(len_str)'''









'''str1 = "AAAAAB"
str2 = "AAA"
str1_int = ""
str2_int = ""
for item in str1:
    cal = ord(item) - 64
    str1_int += str(cal)
for item in str2:
    cal = ord(item) - 64
    str2_int += str(cal)
max1 = ""
min1 = ""
if len(str1_int) > len(str2_int):
    max1 = str1_int
    min1 = str2_int
else:
    max1 = str2_int
    min1 = str1_int
cal = int(max1) % int(min1)
if cal == 0:
    print(min1)
else:
    if int(min1) % cal == 0:
        print(cal)
    else:
        print("")'''







'''command = "(al)G(al)()()G"
stack = []
ans = ""
for i in range(len(command)):
    if command[i] == "G":
        ans += command[i]
        stack.append("G")
    else:
        if command[i] == "(":
            stack.append(command[i])
        elif command[i] == "l":
            stack.append("al")
            ans += "al"
        elif command[i] == ")":
            if stack and stack[-1] == "(":
                stack.pop()
                ans += "o"
print(ans)'''








'''str1 = "TAUXXTAUXXTAUXXTAUXXTAUXX"
str2 = "TAUXXTAUXXTAUXXTAUXXTAUXXTAUXXTAUXXTAUXXTAUXX"
max1 = ""
min1 = ""
if len(str1) > len(str2):
    max1 = str1
    min1 = str2
else:
    max1 = str2
    min1 = str1
# i = 0
# j = 0
# while i < len(max1):
#     if max1[i] == min1[j]:
#         pass
#     else:
#         print(False)
#         break
#     i = i + 1
#     j = j + 1
#     if j == len(min1):
#         j = 0
# if i == len(max1) and j < len(min1):
#     print(i ,j)
#     print(False)
hash1 = set()
ans_list1 = []
temp_list = []
for item in min1:
    if item not in hash1:
        hash1.add(item)
        ans_list1.extend(temp_list)
        temp_list = []
        ans_list1.append(item)
    else:
        temp_list.append(item)
join1 = "".join(ans_list1)
print(ans_list1)
ans = ""
while len(ans) < len(max1):
    ans +=join1
print(ans,max1)
if ans == max1:
    print(join1)
else:
    print("")'''



'''s = "a0bcd33"
list1 = []
list2 = []
for item in s:
    if "a" <= item <= "z":
        list1.append(item)
    else:
        list2.append(item)
ans = ""
i = 0
j = 0
diff1 = abs(len(list1) - len(list2))
if diff1 <= 1:
    max1 = ""
    min1 = ""
    if len(list1) > len(list2):
        max1 = list1
        min1 = list2
    else:
        max1 = list2
        min1 = list1
    i = 0
    j = 0
    flag = False
    while True:
        if flag == False:
            ans += max1[i]
            i = i + 1
            flag = True
        else:
            ans += min1[j]
            j = j + 1
            flag = False
        if i == len(max1) and j == len(min1):
            break
print(ans)'''




'''str1 = "AAAAAB"
str2 = "AAA"
str3 = ""
str4 = ""
for item in str1:
    cal = ord(item) - 64
    str3 += str(cal)
for item in str2:
    cal = ord(item) - 64
    str4 += str(cal)
str3 = int(str3)
str4 = int(str4)
max1 = max(str3,str4)
min1 = min(str3,str4)
cal = max1 % min1
hash1 = set()
min1 = str(min1)
ans_list1 = []
temp_list = []
for item in min1:
    if item not in hash1:
        hash1.add(item)
        ans_list1.extend(temp_list)
        temp_list = []
        ans_list1.append(item)
    else:
        temp_list.append(item)
print(ans_list1)'''











'''s = "Test1ng-Leet=code-Q!"
alph = ""
for i in range(len(s)):
    if "a" <= s[i] <= "z" or "A" <= s[i] <=  "Z":
        alph += s[i]
j = len(alph) - 1
ans = ""
for i in range(len(s)):
    if "a" <= s[i] <= "z" or "A" <= s[i] <=  "Z":
        ans += alph[j]
        j = j - 1
    else:
        ans += s[i]
print(ans)'''







'''moves = "_R__LL_"
count_l = 0
count_r = 0
count_space = 0
for i in range(len(moves)):
    if moves[i] == "R":
        count_r += 1
    elif moves[i] == "L":
        count_l += 1
    else:
        count_space += 1
sum1 = 0
if count_r > count_l:
    sum1 = sum1 + (count_r - count_l) + count_space
else:
    sum1 = sum1 + (count_l - count_r) + count_space
print(sum1)'''






'''nums = [1,4,6,8,10]
rightsum = sum(nums)
leftsum = 0
result = [0] * len(nums)
for i in range(len(nums)):
    rightsum = rightsum - nums[i]
    left_cal = i * nums[i]
    right_cal = ((len(nums) - 1) - i) * nums[i]
    cal1 = abs(leftsum - left_cal)
    cal2 = abs(rightsum - right_cal)
    leftsum = leftsum + nums[i]
    ans = cal2 + cal1
    result[i] = ans
print(result)
'''












'''from  collections import  defaultdict
nums = [1,3,1,1,2]
hash1 = defaultdict(list)
for i in range(len(nums)):
    hash1[nums[i]].append(i)
ans = [0] * len(nums)
for value in hash1.values():
    prefix = 0
    total = sum(value)
    size = len(value)
    for j in range(len(value)):
        ans[value[j]] = total - prefix * 2 + value[j] * (2 * j - size)
        prefix += value[j]
print(ans)
'''


'''n = 4
str1 = ""
while n > 0:
    rem = n % 2
    str1 = str(rem) + str1
    n = n // 2
print(str1)'''




'''num = "4206"
str1 = []
str2 = []
index = ""
for i in range(len(num)):
    if int(num[i]) % 2 != 0:
        str2.append(num[i])
        # str1 = str1 + str2
        index = i

    else:
        str2.append(num[i])
if index == "":
    print("")
print("".join(str2[:index+1]))'''









# list1 = []
# for i in range(len(num)-1,-1,-1):
#     list1.append(num[i])
# str1 = "".join(list1)
# int1 = int(str1)
# print(list1)
# # while int1 > 0:
# #     pass




# num = "35427"
# int1 = int(num)
# prev = 0
# max1 = 0
# while int1 > 0:
#     if int1 % 2 != 0:
#         max1 = max(max1,int1)
#     if prev % 2 != 0:
#         max1 = max(max1,prev)
#     rem = int1 % 10
#     prev = (prev * 10) + rem
#     int1 = int1 // 10
# if max1 == 0:
#     print(0)
# else:
#     print(str(max1))




'''words = ["caaaaa","aaaaaaaaa","a","bbb","bbbbbbbbb","bbb","cc","cccccccccccc","ccccccc","ccccccc","cc","cccc","c","cccccccc","c"]
hash1 = {}
for i in range(len(words)):
    for j in range(len(words[i])):
        if words[i][j] not in hash1:
            hash1[words[i][j]] = 1
        else:
            hash1[words[i][j]] += 1
print(hash1)
check1 = 0
str1 = ""
for key, value in hash1.items():
    if check1 == 0:
        check1 = value
        str1 = key
    elif value != check1:
        print(False)
        break
    elif value == check1:
        if value == 1:
            if key == str1:
                pass
            else:
                print(False)
                break
else:
    print(True)'''









'''nums = [0,1]
check1 = nums[0]
max1 = 0
for i in range(len(nums)-1,0,-1):
    if nums[i] != check1:
        cal = abs(i - 0)
        max1 = max(max1,cal)
check2 = nums[-1]
for i in range(len(nums)-1):
    if nums[i] != check2:
        cal = abs(i - (len(nums)-1))
        max1 = max(max1,cal)
print(max1)'''





# list1 = []
# main_list1 = []
# i = 0
# j = 0
# max1 = 0
# prev = nums[0]
# while j < len(nums):
#     if nums[i] == nums[j]:
#         if list1 == []:
#             list1 = [nums[i],i,j]
#         else:
#             list1[2] += 1
#         j = j + 1
#     else:
#         main_list1.append(list1)
#         i = j
#         list1 = []
# if list1 != []:
#     main_list1.append(list1)
# print(main_list1)

# max_diff = 0
# for item in





'''nums1 = [2]
nums2 = [2,2,1]
i = len(nums1) - 1
j = len(nums2) - 1
start = -1
end = -1
max1 = 0
count = 0
while i >= 0 and j >= 0:
    if i > j:
        i = i - 1
    elif nums1[i] <= nums2[j]:
        if end == -1:
            end = j
            start = i
        else:
            start = i
        i = i - 1
    else:
        if start != -1 and end != -1:
            cal = end - start
            max1 = max(max1,cal)
        start = -1
        end = -1
        max1 = max(max1,count)
        j = j - 1

if start != -1 and end != -1:
    cal = end - start
    max1 = max(max1,cal)
print(max1)'''









'''s = "xyzzaz"
count = 0
for i in range(len(s) - 2):
    a = s[i]
    b = s[i+1]
    c = s[i+2]
    print(a,b,c)
    if a != b != c != a:
        count += 1
print(count)
'''





'''nums = [12,21,45,33,54]
hash1 = {}
min1 = float('inf')
for i in range(len(nums)):
    if nums[i] in hash1:
        cal = i - hash1[nums[i]]
        min1 = min(min1,cal)
    n = nums[i]
    int1 = 0
    while n > 0:
        rem = n % 10
        int1 = (int1 * 10) + rem
        n = n // 10
    hash1[int1] = i
print(min1)'''








# nums =  [21,120]
# hash1 = {}
# for i in range(len(nums)):
#     if nums[i] not in hash1:
#         hash1[nums[i]] = [i]
#     else:
#         hash1[nums[i]].append(i)
# list1 = []
# for i in range(len(nums)):
#     n = nums[i]
#     int1 = 0
#     while n > 0:
#         rem = n % 10
#         int1 = (int1 * 10) + rem
#         n = n // 10
#     list1.append(int1)
# min1 = float('inf')
# for i in range(len(list1)):
#     if list1[i] in hash1:
#         list2 = hash1[list1[i]]
#         if len(list2) == 1:
#             if list2[0] > i:
#                 cal = abs(list2[0] - i)
#                 min1 = min(min1, cal)
#         else:
#             left = 0
#             right = len(list2)-1
#             while left < right:
#                 mid = (left + right) // 2
#                 print(mid,list2)
#                 if mid > 0:
#                     if list2[mid] > i:
#                         right = mid
#                     elif list2[mid] > i and list2[mid - 1] <= i:
#                         cal = abs(list2[mid] - i)
#                         min1 = min(min1, cal)
#                         break
#                     else:
#                         left = mid + 1
#                 elif mid == 0 and len(list2) == 2:
#                     if list2[mid] > i:
#                         cal = abs(list2[mid] - i)
#                         min1 = min(min1, cal)
#                     elif list2[mid+1] > i:
#                         cal = abs(list2[mid+1] - i)
#                         min1 = min(min1,cal)
#                     break
#
# print(min1)





# print(hash1)
# min1 = float('inf')
# for i in range(len(nums)):
#     if nums[i] in hash1:
#         list1 = hash1[nums[i]]
#         for j in range(len(list1)):
#             if list1[j] != i:
#                 cal = abs(list1[j] - i)
#                 min1 = min(min1, cal)
# print(min1)








'''nums = [1,2,3,4]
queries = [0,1,2,3]
hash1 = {}
hash2 = {}
for i in queries:
    hash1[nums[i]] = []
    hash2[i] = nums[i]
for i in range(len(nums)):
    if nums[i] in hash1:
        hash1[nums[i]].append(i)
for value in hash1.values():
    value.append(0)
print(hash1)
ans = [-1] * len(queries)
index = 0
for key, value in hash2.items():
    if value in hash1:
        if len(hash1[value]) == 1:
            pass
        else:
            min1 = float('inf')
            for j in range(len(hash1[value])):
                if hash1[value][j] == key:
                    if j == 0:
                        prev = (len(nums) - hash1[value][j-1]) + hash1[value][j]
                        next = abs(hash1[value][j] - hash1[value][j+1])
                        min1 = min(min1,prev,next)
                    elif j == len(hash1[value]) - 1:
                        prev = abs(hash1[value][j-1] - hash1[value][j])
                        next = hash1[value][0] + (len(nums) - hash1[value][j])
                        min1 = min(min1,prev,next)
                    else:
                        prev = abs(hash1[value][j] - hash1[value][j-1])
                        next = abs(hash1[value][j] - hash1[value][j+1])
                        min1 = min(min1, prev, next)
            ans[index] = min1
    index += 1
print(ans)'''



# index = 0
# for key, value in hash1.items():
#     if len(value) == 1:
#         ans[index] = -1
#     else:
#         min1 = float('inf')
#         for j in range(len(value)-1):
#             prev = value[j] + (len(nums) - value[j-1])
#             next = abs(value[j] - value[j+1])
#             min1 = min(min1,prev,next)
#         ans[index] = min1
#     index += 1
# print(ans)





'''s =  "1"
list1 = [[0,0] for i in range(len(s))]
max1 = 0
max0 = 0
if s[0] == "0":
    list1[0][1] = 1
    max0 = 1
else:
    list1[0][0] = 1
    max1 = 1
for i in range(1,len(s)):
    if s[i] == "1":
        cal = list1[i-1][0] + 1
        list1[i][0] = cal
        max1 = max(max1,cal)
    else:
        cal = list1[i-1][1] + 1
        list1[i][1] = cal
        max0 = max(max0,cal)
if max0 >= max1:
    print(False)
else:
    print(True)'''





#
# words = ["ibkgecmeyx","jsdkekkjsb","gdjgdtjtrs","jsdkekkjsb","jsdkekkjsb","jsdkekkjsb","gdjgdtjtrs","msjlfpawbx","pbgjhutcwb","gdjgdtjtrs"]
# target ="pbgjhutcwb"
# startIndex = 0
# min1 = float('inf')
# next = startIndex
# prev = startIndex - 1
# if words[next] == target:
#     print(0)
# elif words[prev] == target:
#     print(1)
# next_count = 0
# prev_count = 0
# for i in range(len(words)):
#     next_count += 1
#     prev_count += 1
#     if words[prev] == target:
#         print(min(prev_count,next_count))
#         break
#     if words[next] == target:
#         print(min(prev_count, next_count))
#         break
#     prev -= 1
#     next += 1
#     if prev == -1:
#         prev = len(words) - 1
#     if next == len(words):
#         next = 0
# else:
#     print(min1)










'''s = "is2 sentence4 This1 a3"
list1 = s.split(" ")
hash1 = {}
for item in list1:rds = ["hello","i","am","leetcode","hello"], target = "hello", startIndex = 1
    num = int(item[-1])
    hash1[num] = item
list2 = []
for item in hash1.items():
    list2.append(item)
list2.sort(key=lambda x:x[0])
print(list2)
str2 = ""
for item in range(len(list2)):
    # print(list2[item][1])
    sam = list2[item][1][:len(list2[item][1])-1]
    if item < len(list2) - 1:
        str2 = str2 + sam + " "
    else:
        str2 = str2 + sam
print(str2)'''














'''s = "a1b2c3d4e"
list1 = list(s)
for i in range(1,len(list1),2):
    cal = ord(s[i-1]) + int(s[i])
    ch1 = chr(cal)
    list1[i] = ch1
print(list1)
'''






# nums = [1,1,1,1,1,1,1,1,1,1]
# target = 1
# start = 0
# min1 = float('inf')
# for i in range(len(nums)):
#     if nums[i] == target:
#         min2 = abs(i - start)
#         min1 = min(min2,min1)
# print(min1)




'''str1 = "1900-01-01"
list1 = str1.split("-")
str2 = ""
for item in range(len(list1)):
    bin1 = str(bin(int(list1[item])))[2:]
    if item < 2:
        str2 = str2 + bin1 + "-"
    else:
        str2 += bin1
print(str2)
'''


'''import math
nums = [1,1,1]
queries = [[0,2,1,4]]
chunk = math.ceil(len(nums) ** (1/2))
hash1 = {}
m = (10 ** 9 + 7)
for item in queries:
    l = item[0]
    r = item[1]
    k = item[2]
    v = item[3]
    if chunk <= k:
        i = l
        while i <= r:
            nums[i] = (nums[i] * v) % m
            i = i + k
    else:
        if k not in hash1:
            hash1[k] = [item]
        else:
            hash1[k].append(item)
for key, value in hash1.items():
    diff = [1] * len(nums)
    for j in range(len(value)):
        l = value[j][0]
        r = value[j][1]
        v = value[j][3]
        diff[l] = (diff[l] * v) % m
        steps = (r - l) // key
        next = (l + (steps + 1) * key)
        inv_v = pow(v, m - 2, m)
        if next < len(nums):
            # if diff[next] > 1:
            diff[next] = (diff[next] * inv_v) % m
        print(diff)
    for i in range(len(diff)):
        if (i - key) >= 0:
            diff[i] = (diff[i] * diff[i-key]) % m
    for i in range(len(nums)):
        nums[i] = (nums[i] * diff[i]) % m
result = 0
for item in nums:
    result = result ^ item
print(result)'''





'''s = "abcd"
k = 2
str1 = ""
for i in range(k):
    str1 = s[i] + str1
for i in range(k,len(s)):
    str1 = str1 + s[i]
print(str1)'''





'''s = "bbbb"
max1 = 1
flag = False
diff_ch = 0
for i in range(len(s)-1):
    if s[i] != s[i+1]:
        if flag == False:
            diff_ch += 2
            flag = True
        else:
            diff_ch += 1
        a = diff_ch % 3
        if diff_ch == a:
            max1 += 1
print(max1)'''













'''s = "1112"
list1 = []
for item in s:
    list1.append(item)
for i in range(len(list1)):
    a = list1[-1]
    if int(a) % 2 == 0:
        pass
    else:
        list1.pop()
print(list1)'''








# print(2%6)


'''commands = [6,-1,-1,6]
obstacles = [[0,0]]
hash1 = {}
pair = [0,0]
max1 = 0
problem = False
problem_direction = "Y"
for item in obstacles:
    tuple1 = tuple(item)
    hash1[tuple1] = 1
directions = "+Y"
for item in commands:
    if  item == -1 or item == -2:
        if directions == "+Y":
            if item == -1:
                directions = "+X"
            elif item == -2:
                directions = "-X"
        elif directions == "+X":
            if item == -1:
                directions = "-Y"
            elif item == -2:
                directions = "+Y"
        elif directions == "-X":
            if item == -1:
                directions = "+Y"
            elif item == -2:
                directions = "-Y"
        elif directions == "-Y":
            if item == -1:
                directions = "-X"
            elif item == -2:
                directions = "+X"
        if problem == True and problem_direction == directions:
            pass
        else:
            problem = False
    else:
        for j in range(item):
            if  problem == False:
                if directions == "+Y" or directions == "-Y":
                    if directions == "+Y":
                        pair[1] += 1
                        if tuple(pair) in hash1:
                            problem = True
                            problem_direction = directions
                            pair[1] -= 1
                    else:
                        pair[1] -= 1
                        if tuple(pair) in hash1:
                            problem = True
                            problem_direction = directions
                            pair[1] += 1
                    cal = (pair[0] * pair[0]) + (pair[1] * pair[1])
                    max1 = max(max1, cal)
                elif directions == "+X" or directions == "-X":
                    if directions == "+X":
                        pair[0] += 1
                        if tuple(pair) in hash1:
                            problem = True
                            problem_direction = directions
                            pair[0] -= 1
                    else:
                        pair[0]-= 1
                        if tuple(pair) in hash1:
                            problem = True
                            problem_direction = directions
                            pair[0] += 1
                    cal = (pair[0] * pair[0]) + (pair[1] * pair[1])
                    max1 = max(max1, cal)
print(max1)'''












'''s = "au 123"
set1 = {"a","e","i","o","u"}
count_v = 0
count_c = 0
for item in s:
    if "a" <= item <= "z":
        if item in set1:
            count_v += 1
        else:
            count_c += 1
if count_c > 0:
    print(count_v // count_c)
print(0)'''




'''moves = "UD"
side1 = 0
side2 = 0
for item in moves:
    if item == "U":
        side1 += 1
    elif item == "D":
        side1 -= 1
    elif item == "R":
        side2 += 1
    elif item == "L":
        side2 -= 1
print(side1,side2)'''




'''encodedText = "ch   ie   pr"
rows = 3
cells_count = len(encodedText)
coloumn = cells_count // rows
matrix = []
k = 0
for i in range(rows):
    list1 = []
    for j in range(coloumn):
        list1.append(encodedText[k])
        k = k + 1
    matrix.append(list1)
print(matrix)
print(coloumn,rows)
main_ans = ""
start = 0
flag = False
for i in range(coloumn):
    m = 0
    n = i
    for j in range(start,rows):
        text = matrix[m][n]
        main_ans += text
        m = m + 1
        n = n + 1
        if m == rows and n == coloumn:
            flag = True
        elif n == coloumn:
            break
    if flag == True:
        start += 1
    print(main_ans)
list1 = []
for i in range(len(main_ans)):
    list1.append(main_ans[i])
for j in range(len(list1)-1,-1,-1):
    if list1[j] != " ":
        break
    else:
        list1.pop()
print(list1)'''









'''def check1(s):
    total_a = 0
    for item in s:
       if item == "a":
           total_a += 1
    limit = 0
    if total_a % 3 == 0:
        limit = total_a // 3
    else:
        return 0
    list1 = []
    for i in range(len(s)):
        if s[i] == "a":
            list1.append(i)
    count_a = 1
    total = 1
    print(list1)
    for i in range(len(list1)-1):
        if count_a == limit:
            total = total *  (list1[i+1] - list1[i])
            count_a = 1
        else:
            count_a += 1
    return total
s = "babaa"
print(check1(s))'''

# list1 = [limit]
# count_a = 0
# total = 0
# flag = False
# for i in range(len(s)):
#     if s[i] == "a":
#         count_a += 1
#     if list1[-1] == count_a and count_b > 0:
#         flag = True
#         total += 1
#     elif list1[-1] < count_a:
#         if flag == True:
#             list1.append(1)
#             count_a -= 1
#             flag = False
#         else:
#             list1[-1] += 1
#             count_a -= 1
#         if list1[-1] == count_a and count_b > 0:
#             total += 1
#     if s[i] == "b":
#         if list1[-1] == count_a:
#             total += 1
#         count_b -= 1
# return total

'''s = "z"
special = []
word = []
for item in s:
    if "a" <= item <= "z":
        word.append(item)
    else:
        special.append(item)
i = len(special) - 1
j = len(word) - 1
list1 = []
for k in range(len(s)):
    if "a" <= s[k] <= "z":
        list1.append(word[j])
        j = j - 1
    else:
        list1.append(special[i])
        i = i - 1
print(list1)'''





'''grid = [[0,10,-1],[1,-2,-3],[2,-3,-4]]
mat = [[(0,0) for i in range(len(grid[0]))]for j in range(len(grid))]
if grid[0][0] < 0:
    mat[0][0] = (0,1)
else:
    mat[0][0] = (grid[0][0], 0)
for i in range(1,len(grid[0])):
    if grid[0][i] >= 0:
        add = mat[0][i-1][0] + grid[0][i]
        mat[0][i] = (add,mat[0][i-1][1])
    else:
        if mat[0][i-1][1] >= 2:
            cal = mat[0][i-1][0] - abs(grid[0][i])
            mat[0][i] = (cal,mat[0][i-1][1]+1)
        else:
            mat[0][i] = (mat[0][i-1][0], mat[0][i-1][1]+1)
for i in range(1,len(grid)):
    if grid[i][0] >= 0:
        add = mat[i-1][0][0] + grid[i][0]
        mat[i][0] = (add,mat[i-1][0][1])
    else:
        if mat[i-1][0][1] >= 2:
            cal = mat[i-1][0][0] - abs(grid[i][0])
            mat[i][0] = (cal, mat[i - 1][0][1] + 1)
        else:
            mat[i][0] = (mat[i-1][0][0], mat[i-1][0][1] + 1)
for i in range(1,len(grid)):
    for j in range(1,len(grid[0])):
        if grid[i][j] < 0:
            #left
            minus_count_left = mat[i][j-1][1] + 1
            current_val_left = mat[i][j-1][0]
            # print(current_val_left,"vh")
            if minus_count_left > 2:
                current_val_left = current_val_left - abs(grid[i][j])
            #right
            minus_count_right = mat[i-1][j][1] + 1
            current_val_right = mat[i-1][j][0]
            if minus_count_right > 2:
                current_val_right = current_val_right - abs(grid[i][j])
                # print(current_val_right,minus_count_right)

            if current_val_left > current_val_right:
                mat[i][j] = (current_val_left,minus_count_left)
            elif current_val_left < current_val_right:
                mat[i][j] = (current_val_right,minus_count_right)
            else:
                # print(current_val_left,current_val_right)/
                if minus_count_left < minus_count_right:
                    mat[i][j] = (current_val_left,minus_count_left)
                else:
                    mat[i][j] = (current_val_right,minus_count_right)
        else:
            left_val = mat[i][j-1][0]
            left_val += grid[i][j]
            right_val = mat[i-1][j][0]
            right_val += grid[i][j]
            if left_val > right_val:
                mat[i][j] = (left_val,mat[i][j-1][1])
            elif left_val < right_val:
                mat[i][j] = (right_val,mat[i-1][j][1])
            else:
                if mat[i][j-1][1] < mat[i-1][j][1]:
                    mat[i][j] = (left_val, mat[i][j-1][1])
                else:
                    mat[i][j] = (right_val, mat[i-1][j][1])
print(mat)'''







'''positions = [1,2,5,6]
healths = [10,10,11,11]
directions = "RLRL"
ans = ["false1"] * len(positions)
tuple1 = []
for i in range(len(positions)):
    tuple1.append((positions[i],i))
tuple1.sort()
checking = []
for i in range(len(positions)):
    checking.append((positions[i],healths[i],directions[i]))
checking.sort(key=lambda x:x[0])
healths = []
directions = []
for item in checking:
    a = item[1]
    b = item[2]
    healths.append(a)
    directions.append(b)
directions_stack = []
positions_stack = []
for i in range(len(tuple1)):
    if directions[i] == "L":
        while directions_stack:
            if positions_stack[-1][0] < healths[i]:
                positions_stack.pop()
                directions_stack.pop()
                healths[i] = healths[i] - 1
            elif positions_stack[-1][0] > healths[i]:
                positions_stack[-1][0] = positions_stack[-1][0] - 1
                break
            elif positions_stack[-1][0] == healths[i]:
                positions_stack.pop()
                directions_stack.pop()
                break
        else:
            ans[tuple1[i][1]] = healths[i]
    elif directions[i] == "R":
        directions_stack.append("R")
        positions_stack.append([healths[i],tuple1[i][1]])
for item in positions_stack:
    a = item[1]
    if ans[a] == "false1":
        ans[a] = item[0]
list1 = []
for item in ans:
    if item != "false1":
        list1.append(item)
print(list1)'''






'''from collections import  deque
class Node:
    def __init__(self,val):
        self.val = val
        self.left = None
        self.right = None

arr = [3,5,1,6,2,0,8,7,4]
def tree(root,val):
    list1 = deque([root])
    while list1:
        pop1 = list1.popleft()
        if pop1.left is not None:
            list1.append(pop1.left)
        elif pop1.left is None:
            pop1.left = Node(val)
            return root
        if pop1.right is not None:
            list1.append(pop1.right)
        elif pop1.right is None:
            pop1.right = Node(val)
            return root

root = Node(arr[0])

for i in range(1,len(arr)):
    root = tree(root,arr[i])
print(root.left.left.right.val)'''


# def tree(root,val):
#     if p
#
# root = Node(arr[0])
# for i in range(1, len(arr)):
#     root = tree(root, arr[i])
