def change (bill, paid):
    change=paid-bill
    return change
print (change)

while True:
    bill = int(input("Total bill: "))
    paid = int(input("total paid: "))

    print ("£"+str(change(bill,paid))+" to return")

    note1=(change(bill,paid))//50
    note2=((change(bill,paid))%50)//20
    note3=(((change(bill,paid))%50)%20)//10
    note4=((((change(bill,paid))%50)%20)%10)//5
    note5=(((((change(bill,paid))%50)%20)%10)%5)//1

    if note1>0:
        print(str(note1)+" £50 notes")
    if note2>0:
        print(str(note2)+" £20 notes")
    if note3>0:
        print(str(note3)+" £10 notes")
    if note4>0:
        print(str(note4)+" £5 notes")
    if note5>0:
        print(str(note5)+" £1 coins")