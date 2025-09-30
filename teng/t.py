#1
son=int(input("son kiriting: "))
son2=int(input("son kiriting 2: "))
if son<=son2:
    print("katta son: ")
elif son>=son2:
    print("kichik son: ")

elif son==son2:
    print("sonlar teng: ")
else:
    print("xato")
#2
yosh=int(input("yoshingiz nechida: "))
if yosh>=18:
    print("voyaga yetgansiz")
elif yosh<=18:
    print("voyaga yetmagansiz")\




#4
ism=input("ismingiz nima: ")
a_yosh=int(input("yoshingiz nechida: "))
if a_yosh>=18 and ism=="ali":
    print("xush kelibsiz")
#5
s1=int(input("1-sonni kiriting: "))
s2=int(input("2-sonni kiriting: "))
s3=int(input("3-sonni kiriting: "))
print(int((s1+s2+s3)/3))