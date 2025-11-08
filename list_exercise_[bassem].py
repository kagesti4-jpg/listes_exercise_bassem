math=["charlie","kevin","alise","bob","leo"]
physique=["jack","paolo","alex","bob","charlie"]
math.append(input("new math student :"))
physique.insert(2,input("new physique student :"))
math.sort()
physique.sort()

nom=input("student who will remove from physique class is :")
if nom in physique:
    physique.remove(nom)
print("newMath:",math)
print("newPhysique:",physique)



