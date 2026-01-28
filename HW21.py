start = int(input("Enter the starting number"))
end = int(input("Enter the ending number"))
square = [x ** 2 for x in range(start,end+1)]
print (square)
evensquare = [sq for sq in square if sq%2 == 0]
oddsquare = [sq for sq in square if sq%2 != 0]
print (evensquare)
print (oddsquare)