def tailrec(n):
  if(n==0):
      return
  print(n)
  tailrec(n-1)
  
n=int(input("Enter n to print 1 to n :"))
tailrec(n)