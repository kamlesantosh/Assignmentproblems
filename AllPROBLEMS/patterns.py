# *****
# *****
# *****
# *****
# *****
# for i in range(5):                
#     starts=""
#     for j in range(5):
#         starts=starts+"*"
#     print(starts) 
# =======================================
#  * * * * *
#  * * * *
#  * * *
#  * *
#  *
# for i in range(5):
#     starts=""
#     for j in range(5-i):
#         starts=starts+" *"
#     print(starts)
# =======================================
#  *
#  * *
#  * * *
#  * * * *
#  * * * * *
# for i in range(5):
#     starts=""
#     for j in range(i+1):
#         starts=starts+" *"
#     print(starts)
# ======================================
# * * * * *
#   * * * *
#     * * *
#       * *
#         *
# for i in range(5):
#     starts=" "
#     for k in range(5+i):
#         starts+="  "
#     for j in range(5-i):
#         starts+=" *"
#     print(starts)
# ================================
#         * 
#       * * 
#     * * * 
#   * * * * 
# * * * * * 
# for i in range(5):
#     starts=""
#     for k in range(4-i):
#         starts+="  "
#     for j in range(i+1):
#         starts+="* "
#     print(starts)
# =================================
#  * * * * *
#   * * * *
#    * * *
#     * *
#      *
# for i in range(5):
#     starts=" "
#     for k in range(5+i):
#         starts+=" "
#     for j in range(5-i):
#         starts+=" *"
#     print(starts)
# ====================================
#     * 
#    * * 
#   * * * 
#  * * * * 
# * * * * * 
# for i in range(5):
#     starts=""
#     for k in range(4-i):
#         starts+=" "
#     for j in range(i+1):
#         starts+="* "
#     print(starts)
# ====================================
#     * 
#    * * 
#   * * * 
#  * * * * 
# * * * * * 
# * * * * * 
#  * * * * 
#   * * * 
#    * * 
#     * 
# for i in range(5):
#     starts=""
#     for k in range(4-i):
#         starts+=" "
#     for j in range(i+1):
#         starts+="* "
#     print(starts)
# for i in range(5):
#     starts=""
#     for k in range(i):
#         starts+=" "
#     for j in range(5-i):
#         starts+="* "
#     print(starts)
# ======================================
# 1 
# 1 2 
# 1 2 3 
# 1 2 3 4
# for i in range(5):
#     for j in range(1,i+1):
#         print(j,end=" ")
#     print()
# =============================
# 1 
# 2 2 
# 3 3 3 
# 4 4 4 4 
# for i in range(5):
#     for j in range(1,i+1):
#         print(i,end=" ")
#     print()
# ==========================
# 1 2 3 4 5 
# 1 2 3 4 
# 1 2 3 
# 1 2 
# 1
# for i in range(5):
#     for j in range(1,5-i+1):
#         print(j, end=" ")
#     print()
# ==============================
# 0 0 0 0 0 
# 1 1 1 1 
# 2 2 2 
# 3 3 
# 4 
# for i in range(5):
#     for j in range(1,5-i+1):
#         print(i, end=" ")
#     print()
# =============================
# 1 0 1 0 1 
# 0 1 0 1 0 
# 1 0 1 0 1 
# 0 1 0 1 0 
# 1 0 1 0 1 
# for i in range(5):
#     for j in range(5):
#         if (i+j)%2==0:
#             print(1,end=" ")
#         else:
#             print(0,end=" ")
#     print()
# ==================================
# 1 
# 0 1 
# 1 0 1 
# 0 1 0 1 
# 1 0 1 0 1 
# for i  in range(5):
#     for j in range(i+1):
#         if (i+j)%2==0:
#             print('1',end=" ")
#         else:
#             print('0',end=" ")
#     print()
# ============================================
# 1 
# 2 3 
# 4 5 6 
# 7 8 9 10 
# num=0
# for i in range(5):
#     for j in range(1,i+1):
#         num+=1
#         print(num, end=" ")
#     print()
# =================================
# A 
# A B 
# A B C 
# A B C D 
# A B C D E 
# for i in range(5):
#     for j in range(i+1):
#         print(chr(65+j),end=" ")
#     print()
# =====================================
# A 
# B B 
# C C C 
# D D D D 
# E E E E E 
# for i in range(5):
#     for j in range(i+1):
#         print(chr(65+i),end=" ")
#     print()
# =======================
# A B C D E 
# A B C D 
# A B C 
# A B 
# A 
# for i in range(5):
#     for j in range(5-i):
#         print(chr(65+j),end=" ")
#     print()
# =============================================
#         A 
#       A B A 
#     A B C B A 
#   A B C D C B A 
# A B C D E D C B A 
# for i in range(5):
#     for k in range(5-i-1):
#         print(" ",end=" ")
#     for j in range(i+1):
#         print(chr(65+j),end=" ")
#     for j in range(i-1,-1,-1):
#         print(chr(65+j),end=" ")
#     print()
# ==========================================
# E 
# D E 
# C D E 
# B C D E 
# A B C D E 
# for i in range(5):
#     for j in range(i+1):
#         print(chr(64+(5-i)+j),end=" ")
#     print()
# =====================================
#   3 3 3 3 3
#   3 2 2 2 3
#   3 2 1 2 3
#   3 2 2 2 3
#   3 3 3 3 3
# n=3
# size=(2*n)-1
# for i in range(size):
#     starts=" "
#     for j in range(size):
#         min_val=min(i,j)
#         max_val=max(i,j)
#         f1=n-min_val
#         f2=n+max_val-(size-1)
#         pick_val=max(f1,f2)
#         starts=starts+" "+str(pick_val)
#     print(starts)
# ========================================
#  * * * * *
#  *       *
#  *       *
#  *       *
#  * * * * *
# for i in range(5):
#     stars=""
#     for j in range(5):
#         if(i==0 or j==0 or i==4 or j==4):
#             stars+=" *"
#         else:
#             stars+="  "
#     print(stars)
# ===================================
# ***    ***
# **      **
# *        *
# *        *
# **      **
# ***    ***
# ****  ****
# for i in range(4):
#     stars=''
#     for k in range(4-i):
#         stars=stars+"*"
#     for j in range(1+i):
#         stars=stars+"  "
#     for k in range(4-i):
#         stars=stars+"*"
#     print(stars)
# for i in range(1,5):
#     stars=''
#     for k in range(0+i):
#         stars=stars+"*"
#     for j in range(5-i):
#         stars=stars+"  "
#     for k in range(0+i):
#         stars=stars+"*"
#     print(stars)

# ==================================
# **********
# ****  ****
# ***    ***
# **      **
# *        *
# *        *
# **      **
# ***    ***
# ****  ****
# **********
# print(5*2*"*")
# for i in range(4):
#     stars=''
#     for k in range(4-i):
#         stars=stars+"*"
#     for j in range(1+i):
#         stars=stars+"  "
#     for k in range(4-i):
#         stars=stars+"*"
#     print(stars)

# for i in range(1,5):
#     stars=''
#     for k in range(0+i):
#         stars=stars+"*"
#     for j in range(5-i):
#         stars=stars+"  "
#     for k in range(0+i):
#         stars=stars+"*"
#     print(stars)
# print(5*2*"*")
# ==============================


