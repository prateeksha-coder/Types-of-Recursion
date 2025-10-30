def headrec(n):
  if(n==0):
      return

  headrec(n-1)
  print(n)
n=int(input("Enter n to print 1 to n :"))
headrec(n)