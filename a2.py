def tailrec(a,num):
  if(a>num):
      return
  
  tailrec(a+1,num)
  print(a)
n=int(input("Enter n to print 1 ot n :"))
tailrec(1,n)