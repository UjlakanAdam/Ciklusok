"""írjuk ki a számokat 1-től 10-ig"""
"""valmilyen utasítások ismétlésére használunk ciklusokat"""
"""kell egy ciklusváltozó"""

def szamok_1_10ig():
    cv=1
    while (cv<=10):
    
        """ciklus mag"""
        if (cv==9):
            print(cv,end=" ")
        else:
            print(cv,end=", ")
        cv+=1
    print("\n")
    print('itt a ciklus vége')

szamok_1_10ig()


def visszafele_10_tol_minusz2():
    cv=10
    while (cv<=-2):
    
        """ciklus mag"""
        if (cv==-2):
            print(cv,end=" ")
        else:
            print(cv,end=", ")
        cv-=1
    print("\n")
    print('itt a ciklus vége')

visszafele_10_tol_minusz2()

def szamok_a_b_ig_egyesevel(a:int,b:int):
    cv=a
    while (cv<=b):
    
        """ciklus mag"""
        if (cv==b):
            print(cv,end=" ")
        else:
            print(cv,end=", ")
        cv+=1
    print("\n")
    print('itt a ciklus vége')

def ketszam_kozott_paros_szam(a:int, b:int):
    cv=a
    while (cv<=b):
        if (cv%2==0):
            if (cv>=b-1):
                print(cv,end=" ")
            else:
                print(cv,end=", ")        
        cv+=1                         
    print("\n")
    print('itt a ciklus vége')

ketszam_kozott_paros_szam(1, 20)


def negyzetszam(a:int, b:int):
    cv=a
    while (cv<=b):
        if int(cv**0.5)==cv**0.5:
            if (cv>=b-1):
                print(cv,end=" ")
            else:
                print(cv,end=", ")        
        cv+=1                         
    print("\n")
    print('itt a ciklus vége')

negyzetszam(1, 50)

def szam_osztoi():
    szam=int(input("egész szám "))
    cv=1
    while (cv<=szam):
        if (szam%cv==0):
                print(cv,end=", ")        
        cv+=1                         
    print("\n")
    print('szám osztói')

szam_osztoi()

def prime_e(szam:int):
    print("prim-e")
    """itt ellenőrizni kell, hogy a szám értéke csak pozitív lehet szam>1"""
    oszto_db=0
    cv=1
    while (cv<=szam):
        if (szam%cv==0):
            oszto_db+=1
        cv+=1                     
    print("\n")
    print("az osztók száma", oszto_db)
    if oszto_db==2:
        return True
    else:
        return False
    
eredmeny=prime_e(7)
print(eredmeny)

def primek(n:int):
    cv=1
    while cv<n:
        if(prime_e(cv)):
            print(cv, end=", ")
        cv+=1




