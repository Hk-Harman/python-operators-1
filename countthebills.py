amount=int(input("enter the amount u need to withdraw"))

bill_1=amount//100
bill_2=(amount%100)//50
bill_3=((amount%100)%50)//20
bill_4=(((amount%100)%50)%20)//10

print ("100 dollar bills",bill_1)
print ("50 dollar bills",bill_2)
print ("20 dollar bills",bill_3)
print ("10 dollar bills",bill_4)