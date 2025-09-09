#   recusion 
#  when a function calls itslef repeatedly 
 
# it work like a loop 

# recursive function 

# def show(n):
#     if(n==0):
#         return
#     print(n)
#     show(n-1) #5, n-1=4,n-2=3,n-3=2,n-4=1


# show(5)

# =====================================
#    call stack work
# =====================================
# def show(n):
#     if(n==0):
#         return
#     print(n)
#     show(n-1) #5, n-1=4,n-2=3,n-3=2,n-4=1
# show(5)


# def fac(n):
#     if(n==1 or n==0):
#         return 1
#     return fac(n-1) * n
# print(fac(4))

# ==================================================================
#    write a recurcive function to caluculate the sum of nAtural nmber
# ====================================================================

# def cal_sum(n):
#     if(n==0):
#         return 0
#     return cal_sum(n-1) + 1
# sum = cal_sum(5)
# print(sum)

# write a recurcive function  to print all element in a list 
# hint: use list & index as parameter

# def print_list(list,idx=0):
#     if(idx == len(list)):
#         return
#     print(list[idx])
#     print_list(list, idx + 1)
#     cities = ["lhr","khr" , "shk"]
#     print_list(cities)