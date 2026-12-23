from sys import getsizeof
def main():

    a = input("enter a value :")

    print ("data type :",type(a))
    print("memory address :",id(a))
    print("size  :",getsizeof(a))
   



if __name__ =="__main__":
    main()
