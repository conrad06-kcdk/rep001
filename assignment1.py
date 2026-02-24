
price= 6300
amountpaid= 10000
change= amountpaid - price
coin1000= change//1000
remainder1= change - coin1000*1000
coin500= remainder1//500
remainder2= change-(coin1000*1000)-(coin500*500)
coin200= remainder2//200
remainder3= change-(coin1000*1000)-(coin500*500)-(coin200*200)
coin100= remainder3//100
print("Your item costs, shs.",price)
print("your change is, shs.",change)
print("This is how you will receive change of the fewest coins;")
print("shs.1000:", coin1000)
print("shs.500:", coin500)
print("shs.200:", coin200)
print("shs.100:",coin100)

