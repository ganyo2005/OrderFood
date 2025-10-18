import sys
class Order:      
    def __init__(self,Sellers):
            self.OrderName=[]
            self.food=[]
            self.order=[]
            self.location=[]
            self.managers=("GANYO","PRINCE")      
    def takeOrder(self):            
         while True: 
             print("\n \n ")
             print("1.Login As a seller:")
             print ("2.Want to buy food:")
             print("3.Exit")
             print("4.Admin")
             my_take=input("How can we help you ")                                                          
             if my_take=="1":   
               self.addfood()         
             elif my_take=="2": 
               self.CustomerInfo()  
             elif my_take=="3":                     
              print("Exiting......")
              sys.exit()
             elif my_take=="4":
              self.Manager()
    def Manager(self):
            take_Username=input("Enter your username:").upper()
            if take_Username not in self.managers:
                   print(f"Access Denied for {take_Username}")
                   self.takeOrder()
            else:  
                  for _ in range(3): 
                    take_password=input("Enter Password:")    
                    if take_password=="man123":
                     print("Sucessful")
                     self.navigate()                             
                    else:
                     print("Wrong Password")
    def CustomerInfo(self):
            if self.food ==[]:
                   print("No food avaliable yet")
                   self.takeOrder()          
            else:
             print(" ")
             print("Menu")
             for i in range(len(self.food)):
                 print((f'{1+i}')+(f".{self.food[i]}"))
             order=int(input("Hello what will you like to order to day"))
             name=input("Enter your name ")
             address=input("Enter your location ")
             phone=input("Enter your phone number ")
             print("Your order is on the way 😊")
             print("Thanks for ordering from Auntie Maggie's Resturant")
             self.OrderName.append(name) 
             self.order.append(self.food[order-1])
             self.location.append(address)
             self.takeOrder()
      
    def addfood(self):
      count=(input("Enter the number of foods you are addding today:"))                                                                        
      try:
         count=int(count)
         for i  in range(count): 
             my_take=input("Add foods here:") .lower()  
             if my_take in self.food:
                 print(f"{my_take} is already in stock")
             elif my_take not in self.food:   
              self.food.append(my_take) 
         print("Menu Updated")
         for i in range(len(self.food)):
               print((f'{1+i}')+(f".{self.food[i]}"))
      except:                     
          print("invalid input")
          print("Enter numbers only")   
    def navigate(self):
      while True:  
       print("Welcome Manager")
       print("1.Check Stock")
       print("2.Add to Stock")
       print("3.Remove food")
       print("4.Check customer Order")
       print("5.Back")    
       take_option=input("\n \n What will you like to do today:")
       if take_option=="1":
            if self.food==[]:
             print("Stock is empty for now")
            else:           
             print("In Stock")
            for i in range(len(self.food)): 
                  print(self.food[i])
       elif take_option=="2":  
            self.addfood()
       elif take_option=="3":
            self.loopThrough()
            take_remove=int(input("\n What will you like to remove:"))
            self.food.remove(self.food[take_remove-1])
            print("removed sucessfully ")
            for i in range(len(self.food)):
             print((f'{1+i}')+(f".{self.food[i]}"))        
       elif take_option=="4":
          if self.order==[]:
           print("No orders yet ") 
          else:
             combine=list(zip(self.order,self.OrderName,self.location))
             print("| Order   | Name | Location |")
             for i in range(len(self.order)):
              print((f'{1+i}')+(f".{combine[i]}"))       
         
       elif take_option=="5":
            self.takeOrder()              
       else:
            print("Wrong input:")
    def loopThrough(self):
                for i in range(len(self.food)):
                  print((f'{1+i}')+(f".{self.food[i]}"))                       
    def runAll(self):            
              self.takeOrder()
if __name__=="__main__":                         
      user=Order("Maggie")
      user.runAll()








