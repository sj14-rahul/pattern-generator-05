class pattern():
    def righttri(self,r):
        print("---right angle triangle---\n")
        for i in range(r):
            for j in range(i+1):
                print("*",end=" ")
            print()
        return(" ")
    def reversetri(sef,n):
        print("---reverse right angle triangle---\n")
        for i in range(n):
            for j in range(i,n):
                print("*",end=" ")
            print()
        return(" ")
    def revlefttri(self,o):
        print("---reverse left angle triangle---\n")
        for i in range(o):
            for j in range(i+1):
                print(" ",end=" ")
            for j in range(i,o):
                print("*",end=" ")
            print()
        return(" ")
    def lefttri(self,l):
        print("---left angle trianle---\n")
        for i in range(l):
            for j in range(i,l):
                print(" ",end=" ")
            for j in range(i+1):
                print("*",end=" ")
            print()
        return(" ")
    def pyramid(self,p):
        print("---pyramid triangle---\n")
        for i in range(p):
            for j in range(i,p):
                print(" ",end=" ")
            for j in range(i+1):
                print("*",end=" ")
            for j in range(i):
                print("*",end=" ")
            print()
        return(" ")
    def revpyramid(self,x):
        print("---reverse pyramid---\n")
        for i in range(x):
            for j in range(i+1):
                print(" ",end=" ")
            for j in range(i,x):
                print("*",end=" ")
            for j in range(i,x-1):
                print("*",end=" ")
            print()
        return(" ")
    def diamound(self,y):
        print("---diamound pattern---\n")
        for i in range(y-1):
            for j in range(i,y):
                print(" ",end=" ")
            for j in range(i+1):
                print("*",end=" ")
            for j in range(i):
                print("*",end=" ")
            print()
        for i in range(y):
            for j in range(i+1):
                print(" ",end=" ")
            for j in range(i,y):
                print("*",end=" ")
            for j in range(i,y-1):
                print("*",end=" ")
            print()
        return(" ")
ac=pattern()
try:
    tri_name=str(input("pattern name:"))
    e=int(input("Enter a Size:"))
except ValueError as e:
    print("Value error:",e)
    print("input value not match")
finally:
    print("sucessfully  done")
if tri_name=="rat":
    ac.righttri(e)
elif tri_name=="rrat":
    ac.reversetri(e)
elif tri_name=="rlat":
    ac.revlefttri(e)
elif tri_name=="lat":
    ac.lefttri(e)
elif tri_name=="pyd":
    ac.pyramid(e)
elif tri_name=="rpyd":
    ac.revpyramid(e)
elif tri_name=="dm":
    ac.diamound(e)
elif tri_name=="all":
    ac.righttri(e)
    ac.reversetri(e)
    ac.revlefttri(e)
    ac.lefttri(e)
    ac.pyramid(e)
    ac.revpyramid(e)
    ac.diamound(e)
else:
    print("something wrong")


    





