class mother:
    def mother(self):
        print("Mai maa hu")
class father(mother):
    def father(self):
        print("Mai baap hu")
class kid(father):
    def kid(self):
        print("Mai baccha hu")

k = kid()
k.mother()
k.father()
k.kid()