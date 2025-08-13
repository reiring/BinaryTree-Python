# -*- coding: utf-8 -*-
"""
Created on Wed Apr 28 21:59:06 2021

@author: reiring
"""
"""

 Nečesaný Ondřej

"""

class Tree_Node:            #Třída na vytváření uzlů ( používám verzi jedním průchodem, tedy bez parentů) s nepovinným parametrem leaf pro zjištění listu      
    def __init__(self, leaf=False):
        self.n = 0
        self.leaf = leaf
        self.keys = []
        self.child = []




class BTree:            #Třída na vytváření samotného stromu
    def __init__(self, t):
        self.root = Tree_Node(True)
        self.t = t


    def insert(self, k):        #Funkce stromu na insert, dle Slajdů pana Osičky.
        root = self.root
        if root.n == (2 * self.t) - 1:
            s = Tree_Node()
            self.root = s
            s.child.insert(0,root)
            self.split_child(s, 0)
            self.insert_non_full(s, k)
        else:
            self.insert_non_full(root, k)


    def insert_non_full(self, x, k):        #Funkce stromu na insert non full, dle Slajdů pana Osičky.
        i = x.n - 1
        if x.leaf:
            x.keys.append(None)
            while i >= 0 and k < x.keys[i]:
                x.keys[i + 1] = x.keys[i]
                i = i - 1
            x.keys[i + 1] = k
            x.n = x.n + 1
        else:
            while i >= 0 and k < x.keys[i]:
                i = i - 1
            i = i + 1
            if x.child[i].n == (2 * self.t) - 1:
                self.split_child(x, i)
                if k > x.keys[i]:
                    i = i + 1
            self.insert_non_full(x.child[i], k)


    def split_child(self, x, i):    #Funkce stromu na split child, dle Slajdů pana Osičky.
        t = self.t
        y = x.child[i]
        z = Tree_Node(y.leaf)
        z.leaf = y.leaf
        z.n = t - 1
        y.n = t - 1
        
        for j in range(t-1):
            z.keys.append(y.keys[j + t]) 
            
        if not y.leaf:
            for j in range(t):
                z.child.append(y.child[j + t])
        
        x.child.insert(i + 1, z)
        x.keys.insert(i, y.keys[t - 1])
        
        x.n = x.n + 1

    
        
        
def RotationRight(x, i):            #Rotace do prava pro delete, tedy pro balancovaní
        x.child[i].keys.append(x.keys[i])
        x.keys[i] = x.child[i+1].keys[0]
        x.child[i+1].keys.pop(0)
        x.child[i+1].n -= 1
        x.child[i].n += 1
        
        if not x.child[i+1].leaf:
            x.child[i].child.append(x.child[i+1].child[0])
            x.child[i+1].child.pop(0)

def RotationLeft(x, i):         #Rotace do leva pro delete, tedy pro balancovaní
    x.child[i].keys.insert(0, x.keys[i-1])
    x.keys[i-1] = x.child[i-1].keys[x.child[i-1].n-1]
    x.child[i-1].keys.pop(x.child[i-1].n-1)
    x.child[i-1].n -= 1
    x.child[i].n += 1
    
    if not x.child[i-1].leaf:
        x.child[i].child.insert(0, x.child[i-1].child[x.child[i-1].n-1])
        x.child[i-1].child.pop(x.child[i-1].n-1)

def MergeLeft(x, i):        #Funkce merge do levého uzlu.
    x.child[i].keys.append(x.keys[i])
    x.child[i].n += 1
    
    for j in range(x.child[i+1].n):         #ošetření pro více klíčů a tedy více potomků
        x.child[i].keys.append(x.child[i+1].keys[j])
        x.child[i].n += 1
        
        if not x.child[i].leaf:         
            x.child[i].child.append(x.child[i+1].child[j])
            
    if not x.child[i].leaf:         #přidání posledního potomka, protože je i+1 nemůžu jej přidávat v for cyklu
        x.child[i].child.append(x.child[i+1].child[x.child[i+1].n])

    

    x.keys.pop(i)
    x.n -= 1
    x.child.pop(i+1)


    if x.n == 0:
        x.root = x.child[i]

def MergeRight(x, i):           #Stejný merge akorát do pravého uzlu, místo appendu používám insert pro správné indexování
    x.child[i].keys.insert(0,x.keys[i-1])
    x.child[i].n += 1
    
    for j in range(x.child[i-1].n):
        x.child[i].keys.insert(j, x.child[i-1].keys[j])
        x.child[i].n += 1
        
        if not x.child[i].leaf:
            x.child[i].child.insert(j, x.child[i-1].child[j])
            
    if not x.child[i].leaf:
         x.child[i].child.insert(i, x.child[i-1].child[x.child[i-1].n])
         
    x.keys.pop(i-1)
    x.n -= 1
    x.child.pop(i-1)
    if x.n == 0:
        x.root = x.child[i-1]

        
def Delete(tree, k, x = False):     #Samotná funkce delete
    
    if not x:
        x = tree.root
    
    t = tree.t

    i = 0
    while i < x.n and k > x.keys[i]:        #Hledám prvek který hodlám mazat
        i += 1
        
    if i < x.n and k == x.keys[i]:
        if x.leaf and x.n > t-1: # pokud je v listu který není minimální tak mažu
            x.keys.pop(i)
            x.n -= 1
        else:
            if x.child[i].n == t-1: # pokud ne, tak ho nejdříve zkouším rebalancovat tak jestli se dostane do listu
                
                if x.child[i].n == t-1 and x.child[i+1].n > t-1 and not i ==x.n:
                    RotationRight(x, i)
                    return Delete(tree, k, x.child[i])
                elif x.child[i].n == t-1 and not i == 0 and x.child[i-1].n > t-1:
                    RotationLeft(x, i)
                    return Delete(tree, k, x.child[i])
                        
                elif x.child[i].n == t-1 and x.child[i+1].n == t-1 and i == 0:
                    MergeLeft(x, i)
                    return Delete(tree, k, x.child[i])
                        
                elif x.child[i].n == t-1 and x.child[i-1].n == t-1 and i == x.n:
                    MergeRight(x, i)
                    return Delete(tree, k, x.child[i])
                        
                elif x.child[i].n == t-1 and x.child[i+1].n == t-1 and x.child[i-1].n == t-1:
                    MergeLeft(x, i)
                    return Delete(tree, k, x.child[i])
                
            if x.child[i].leaf and x.child[i].n > t-1:      #Pokud se nedostane do listu, ale jeho potomek je list a není minimální tak nahrazuji předchůdcem
                x.keys[i] = x.child[i].keys[x.child[i].n-1]
                x.child[i].keys.pop(x.child[i].n-1)
                x.child[i].n -= 1
            else:       #Pokud nejsou jeho potomci listy tak prohledávám dokud nenajdu předchůdce, pokud je v minimálním listu tak rebalancuji
                Z = x
                TempChild = x.child[i]
                while not TempChild.leaf:
                    
                    if len(TempChild.child[len(TempChild.keys)].keys) == t - 1:
                        MergeLeft(TempChild, TempChild.n-1)

                                                              
                    if not TempChild.child[len(TempChild.keys)].leaf:       
                        TempChild = TempChild.child[len(TempChild.keys)]
                    else:
                        TempChild = TempChild.child[len(TempChild.keys)]

                Z.keys[i] = TempChild.keys[len(TempChild.keys)-1]
                TempChild.keys.pop(len(TempChild.keys)-1)
                TempChild.n -= 1

                                
                            
    # Rebalancující funkce pro hledání prvku na smazání, až potom co ho najdeme nastává mazání        
    elif x.leaf: 
        return False
    
    elif x.child[i].n == t-1  and not i ==x.n and x.child[i+1].n > t-1:
        RotationRight(x, i)
        return Delete(tree, k, x.child[i])
            
    elif x.child[i].n == t-1 and not i == 0 and x.child[i-1].n > t-1:
        RotationLeft(x, i)
        return Delete(tree, k, x.child[i])
            
    elif x.child[i].n == t-1 and i == 0 and x.child[i+1].n == t-1:
        MergeLeft(x, i)
        return Delete(tree, k, x.child[i])
            
    elif x.child[i].n == t-1 and i == x.n and x.child[i-1].n == t-1:
        MergeRight(x, i)
        return Delete(tree, k, x.child[i-1])
            
    elif x.child[i].n == t-1 and x.child[i+1].n == t-1 and x.child[i-1].n == t-1:
        MergeLeft(x, i)
        return Delete(tree, k, x.child[i])
            
    else:
        return Delete(tree, k, x.child[i])                


def PrintBtree(x, l=0): #Funkce na zobrazení stromu, Bere uzly zleva doprava a připisuje k nim jejich výšku ve stromu
        block = []
        for i in range(x.n):
            block.append(x.keys[i])
        print("height", l, block)
        print("-----------")
        if not x.leaf:
            for i in range(0, x.n + 1):
                PrintBtree(x.child[i],l = l+1) 


def BtreeSearch(x, k): #Funkce na hledání ve stromu ze slajdů
    i = 0
    while i < x.n and k > x.keys[i]:
        i += 1
    if i < x.n and k == x.keys[i]:
        return x, i
    elif x.leaf:
        return False
    else:
        return BtreeSearch(x.child[i], k)



    
    
        
        
def RemoveSurplus(x): # při posouvání pro insert se v seznamu tvoří nepotřebné prvky "None". tato funkce upravuje strom tak aby toto neobsahoval.
    if len(x.keys) != x.n:
        for i in range(len(x.keys) - x.n):
            x.keys.pop()
    if not x.leaf:
        if len(x.child) != x.n + 1:
            for i in range(len(x.child) - (x.n + 1)):
                x.child.pop()

        for i in range(0, x.n + 1):
            RemoveSurplus(x.child[i])        


def InsertMain(x, i):   #Hlavní funkce na vkládání čísel, které zároveň odstraňuje přebytečné prvky
    x.insert(i)
    RemoveSurplus(x.root)
    

def main(): #Hlavní funkce na vklad čísel, tedy zde si navolíme jaké klíče se budou vkládat a volám zde i mazání.
    B = BTree(2)
    Insert_list = [5,10,15,20,25,28,30,31,33,35,40,45,50,55,60,65]
    for i in range(len(Insert_list)):
        InsertMain(B, Insert_list[i])
        
  
    print("Zde je původní strom, který se vložil")
    print("-------------------------------------")
    PrintBtree(B.root)
    print("-------------------------------------")
    print("Zde následně mažu další čísla tak, abych ukázal veškeré možnosti mazání")
    Delete(B, 31)
    PrintBtree(B.root)
    print("-------------------------------------")
    Delete(B, 35)
    PrintBtree(B.root)
    print("-------------------------------------")
    Delete(B, 33)
    PrintBtree(B.root)
    print("-------------------------------------")
    Delete(B, 45)
    PrintBtree(B.root)
    print("-------------------------------------")
    Delete(B, 20)
    PrintBtree(B.root)
    print("-------------------------------------")
    Delete(B, 28)
    PrintBtree(B.root)
    print("-------------------------------------")
    Delete(B, 40)
    PrintBtree(B.root)
    print("-------------------------------------")
    Delete(B, 30)
    PrintBtree(B.root)
    print("-------------------------------------")
    Deleted_numbers = [31,35,33,45,20,28,40,30]
    for i in range(len(Deleted_numbers)):
        InsertMain(B, Deleted_numbers[i])
    print("v posledním příkladu vkládám zpět všechny smazaná čísla, pro ukázku insertu na neprázdný strom")
    print("-------------------------------------")
    PrintBtree(B.root)

main()
