class Node:
    def __init__(self, data=None, next=None):
        self.data=data
        self.next=next
class linkedList:
    def __init__(self):
        self.head=None

    def insert_at_beginning(self,data):
        node=Node(data, self.head)
        self.head=node
    
    def insert_at_end(self,data):
        if self.head==None:
            self.head= Node(data,None)
            return
        itr=self.head
        while itr.next:
            itr=itr.next
        itr.next=Node(data,None)
        
    def insert_values(self,data_list):
        self.head=None #to have brand new list from a list of data, if we want to append the datas to the end of an already existing one, we would omit this line
        for i in range (len(data_list)):
            self.insert_at_end(data_list[i])
#u may see that we are not returning anything in the functions where we change some features on the linkedlist like insert a data, thats because these methods' job is to change sth not to give or return a calculated value
 
    def get_length(self):
            count=0 
            itr=self.head 
            while itr:
                count+=1
                itr=itr.next
            return count
        
    def remove_at(self,index):
        if index<0 or index>=self.get_length():
            raise Exception("invalid index")
        elif index==0:
            self.head=self.head.next
            return
        count=0 
        itr=self.head
        while itr:
            if count==index-1:
                itr.next=itr.next.next
                break
            count+=1
            itr=itr.next
    
    def insert_at(self,index,data):
        if index<0 or index>self.get_length():
            raise Exception("invalid index")
        if index==0:
            self.insert_at_beginning(data)
            return
        count=0 
        itr=self.head
        while itr:
            if count==index-1:
                node=Node(data, itr.next)
                itr.next=node
                break
            itr=itr.next
            count+=1
            
    def insert_after_value(self,data_after, data_insert):
        itr=self.head
        while itr:
            if itr.data==data_after:#to compare a node object with a random variable or value first we should access the data inside it using .data
                itr.next=Node(data_insert, itr.next)#google ai told me that toavoid the other data besides the one we want to enter a data after, first create the object separately like node=Node(data, itr.next) then itr.next=node like the one I did at the function insert_at()
                break
            itr=itr.next
            
    def remove_by_value(self, data):
        itr=self.head
        
        if self.head.data==data:
            self.head=self.head.next
            return
        while itr:
            if itr.next.data==data:
                itr.next=itr.next.next 
                break
            itr=itr.next
            
    def reverse_list(self):
        if self.head==None:
            return None
        if self.get_length()==1:
            return self
        prev=None
        current=self.head
        self.tail=self.head
        while current: 
            nxt=current.next
            current.next=prev
            prev=current
            current=nxt
        self.head=prev#if we didn't do this one, the headis still the old head and it doesnt know hwich one to take as a head or it doesnt know the new head so the other elements would point backwards(the arrow would flip) but the head is still the old one and the next for the old one is set as None, so it will just print self.head(old)--> but when we show the new head it will set its value there and the arrows are fliped so it will be reversed
    
    def print(self):
        if self.head==None:
            print("my linkedList is empty")
            return
        itr=self.head
        llstr=''
        while itr:
            llstr+=str(itr.data)+"-->"
            itr=itr.next
        print(llstr)

class DoublyNode:
    def __init__(self,data=None,next=None,prev=None):
        self.data=data
        self.next=next
        self.prev=prev

class DoublyLinkedList:
    def __init__(self):
        self.head=None 
        self.tail=None

    def print_forward(self):
        if self.head==None:
            print("The list is empty")
            return
        itr=self.head
        dllstr=''
        while  itr:
            dllstr+=str(itr.data) + "<-->"
            itr=itr.next
        print(dllstr)
    def print_backward(self):
        if self.tail==None:
            print("The list is empty")
            return
        itr=self.tail
        dllstr=''
        while itr:
            dllstr+=str(itr.data)+"<-->"
            itr=itr.prev 
        print(dllstr)
        
    def reverse_list(self):#to actually enable even print_forward print the reversed version, infact print_backward doesnt make the list reversed, the tail is the tail and the head is the ead it is just the display method, but reverse is making tail=head and head=tail
        if self.head==None:
            return None
        if self.get_length()==1:
            return self
        current=self.head
        while current:
            current.next,current.prev=current.prev,current.next
            current=current.prev#cause the previous is already set to the next we are refering the next value here, then set the next values prev and next values to the next and prev values respectively.
        self.head, self.tail=self.tail,self.head#here we should specify the head and tail as we should specify the head on the singly and the tail.next at the circular linked list
        

    def insert_at_beginning(self, data):
        node=DoublyNode(data, next=self.head)
        if self.head is not None:
            self.head.prev=node
        self.head=node
        if self.tail==None:
            self.tail=node
            
    def insert_at_end(self,data):
        node=DoublyNode(data, prev=self.tail)
        if self.tail is not None:
            self.tail.next=node
        self.tail=node
        if self.head==None:
            self.head=node
            
    def insert_values(self, data_list):#if we want to create a whole new doubly linked list from the list of values, we can un comment the commented two lines below
        #self.head=None
        #self.tail=None
        for i in data_list:
            self.insert_at_beginning(i)
            #self.insert_at_end(i) #if we want to add at the ending or create a list without disrupting the order given 
        return
    def get_length(self):
        if self.head==None:
            return 0
        itr=self.head
        count=0 
        while itr:
            count+=1
            itr=itr.next
        #print("Length: ",count) #it is possible but since we want to use its value in other methods lke remove_at we dont do this
        return count 
        
    def remove_at(self, index):
        if index<0 or index>=self.get_length():
            raise Exception("invalid index!!!")
        if index==0:
            self.head.next.prev=None
            self.head=self.head.next
            return
        if index==self.get_length()-1:
            self.tail.prev.next=None
            self.tail=self.tail.prev
        if self.head==self.tail:
            return
        count=0
        itr=self.head
        while itr:
            if count==index:
                itr.prev.next=itr.next
                itr.next.prev=itr.prev
                return
            count+=1
            itr=itr.next
    
    def insert_at(self,index,data):
        count=0 
        itr=self.head
        if index<0 or index>self.get_length():
            raise Exception("invalid index!!!")
        if index==0:
            self.insert_at_beginning(data) 
            return
        if index==self.get_length():
            self.insert_at_end(data) 
            return
        while itr:
            if count==index:
                node=DoublyNode(data, next=itr, prev=itr.prev)
                itr.prev.next=node
                itr.prev=node
                return
            count+=1
            itr=itr.next
            
    def insert_after_value(self, data_after,data_insert):
        itr=self.head
        count=0
        while itr:
            if itr.data==data_after:
                if count==self.get_length()-1:
                    node=DoublyNode(data_insert,prev=self.tail)
                    self.tail.next=node#order matters when we do such kind of assignments, in this case for example, first we should do the old self.tail.next=node then do self,tail=node,  but if we do the reverse we set self.tail=node then when we do self.tail.next=node we are making it self as the next of it self(node)                  
                    self.tail=node                
                    return
                node=DoublyNode(data_insert, next=itr.next, prev=itr)
                itr.next=node
                itr.next.prev=node
                return
            count+=1
            itr=itr.next
    def remove_by_value(self, data):
        itr=self.head
        count=0 
        while itr:
            if itr.data==data:
                if itr==self.head:
                    itr.next.prev=None
                    self.head=itr.next
                    return
                if itr==self.tail:
                    itr.prev.next=None
                    self.tail=itr.prev
                    return
                itr.next.prev=itr.prev
                itr.prev.next=itr.next
                return
            itr=itr.next
            
class CircularNode:
    def __init__(self, data=None, next=None):
        self.data=data
        self.next=next
class CircularLinkedList:
    def __init__(self):#we can do __init__(self, head=None, tail=None) and then do, self.head=head and self.tail=tail which would have the same effect but the one already used is already cleaner
        self.head=None
        self.tail=None

        
    def insert_at_beginning(self, data):
        if self.head==None:
            node=CircularNode(data,next=None)
            self.head=node
            self.tail=self.head
            self.tail.next=self.head
            return
        node=CircularNode(data, next=self.head)
        self.tail.next=node
        self.head=node
        
        
    def insert_at_end(self,data):
            if self.head==None:
                node=CircularNode(data)
                self.head=node
                self.tail=self.head #self.tail=node #also do the same
                self.tail.next=self.head #or else I can do node=CircularNode(data,self.head) and omit this line of code
                return
            node=CircularNode(data, self.head)
            self.tail.next=node
            self.tail=node
            
    def insert_values(self, data_list):
        #self.head=None #to form a whole new cicular linkeddlist
        for i in data_list:
            self.insert_at_end(i)#if we want to reverse the order of our data list, use insert_beginning
    
    def get_length(self):
        count=0 
        itr=self.head
        while itr:
            count+=1
            itr=itr.next
            if itr==self.head:
                break
        return count
    
    def remove_at(self, index):
        if index<0 or index>=self.get_length():
            raise Exception("invalid index!")
        if index==0 and self.get_length()==1:
            self.head=self.tail=None
            return
        if index==0:
            self.tail.next=self.head.next
            self.head=self.head.next
            return
        count=0 
        itr=self.head
        while itr:
            if count+1==index:
                if itr.next==self.tail:
                    itr.next=self.head
                    self.tail=itr
                    return
                itr.next=itr.next.next
                return
            count+=1
            itr=itr.next
            
    def insert_at(self,index,data):
        if index<0 or index>self.get_length():
            raise Exception("invalid index!!!")
        if self.head==None:
            self.insert_at_beginning(data) 
            return
        if index==0:
            node=CircularNode(data, next=self.head)
            self.head=node
            self.tail.next=node
            return
        count=0 
        itr=self.head
        while itr:
            if count+1==index:
                if itr==self.tail:
                    #node=CircularNode(data, next=self.head)
                    #self.tail.next=node
                    #self.tail=node
                    self.insert_at_end(data)#we can do the above three lines instead but the DRY(dont repeat ur self) rule would be violated
                    return
                node=CircularNode(data, next=itr.next)
                itr.next=node
                return
            count+=1
            itr=itr.next
    
    def insert_after_value(self, data_after, data_insert):
        count=0 
        itr=self.head
        while itr:
            if itr.data==data_after:
                if itr==self.tail:
                    self.insert_at_end(data_insert)
                    return
                node=CircularNode(data_insert, next=itr.next)
                itr.next=node
                return
            itr=itr.next
    
    def remove_by_value(self, data):
        if self.head==None:
            return
        if self.head.data==data and self.get_length()==1:
            self.head=self.tail=None
        itr=self.head
        if self.head.data==data:
            self.tail.next=self.head.next
            self.head=self.head.next
            return
        while itr:
            if itr.next.data==data:
                if itr.next==self.tail:
                    itr.next=self.head
                    self.tail=itr
                    return
                itr.next=itr.next.next
                return
            itr=itr.next
            
    def get_next(self, data):
        itr=self.head
        while itr:
            if itr.data==data:
                return itr.next.data
            itr=itr.next
        return None
    
    def reverse_list(self):
        if self.head==None:
            return None
        if self.get_length()==1:
            return self
        prev=None
        current=self.head
        self.tail=self.head
        while current: 
            nxt=current.next
            current.next=prev
            prev=current
            current=nxt
            if current==self.head:
                break
        self.head=prev
        self.tail.next=self.head
          
    def print(self):
        if self.head==None:
            print("the list is empty!!!")
            return
        crstr=''
        itr=self.head
        while itr:
            crstr+=str(itr.data)+"-->"
            if itr==self.tail:
                #print (crstr) #if wee had this instead of the break statement below, it would never stop iterating the value we entered again and again 
                break#with this setup if we dont have a break statement(having the print statement outside the loop), since the loop never stops running the print statement will never be reached so instead of iterating through all this when we get to the tail braking it with showing that the tail.next=self.head would be the best option
            #even for a music player once it finishes a lap(gets to the last music), it should notify the user, but unlike singly linked lists, the last would point to the first music, so if the user hits next it will automatically start displaying the musics starting from the head
            itr=itr.next
        print (crstr+"(head)")
        
        #in the code below, the second way can be used (as the while block) for the function print(), but since it just prints the head after the tail, it creates ambiguity to the users whether there were two same values in a list or what as a non technical random user
        #while itr.next:
            #crstr+=str(itr.data)+"-->"
            #itr=itr.next----first way--this is just the way of displaying it, because mostly we want the list loook like singly linked while displaying or printing values, we dont have to explain to the user that is circular list, instead we would use its cicularity in the method "next" where unlike singly linked lists tail with its next value as None,we will have the next value for the tail in circular list as the head 
            #if itr==self.head:
                #break  
            #itr=itr.next----second way
        #print(crstr)
        
            
#This is the test block(below)
#when we do import this class and its methods to another file, the actions done within it like the ones that got printed wil get printed there, even if we want just the class structure and the methods to borrow to avoid this we do protect this file with the following line:
if __name__=='__main__':#in other files the name would be the name of the specific class if we want to run it, but in the direct file wehre it got defined the name is defined as __main__, so if we use that instead of running all the things run at the previous file it will just borrow the classes it want
    print("singly linkedlist")
    ll=linkedList()
    ll.insert_at_beginning(5)
    ll.insert_at_beginning(6)
    ll.print()
    ll.insert_at_end(7)
    ll.print()
    ll.insert_values([1,2,3,4])
    ll.print()
    ll.insert_values(["banana","orange","grapes"])
    ll.print()
    print("Length: ", ll.get_length())
    ll.remove_at(2)
    ll.print()
    ll.insert_at(1,"figs")
    ll.print()
    ll.insert_after_value("figs", "biscuit")
    ll.print()
    ll.remove_by_value("orange")
    ll.print()
    ll.reverse_list()
    ll.print()
    
    print("doubly linkedlist")
    dll=DoublyLinkedList() 
    dll.print_forward()
    dll.print_backward()
    dll.insert_at_beginning(5)
    dll.print_forward()
    dll.insert_at_end(6)
    dll.print_forward()
    dll.print_backward() 
    dll.insert_values([1,2,3,4])
    dll.print_forward()
    print("Length: ",dll.get_length())
    dll.remove_at(2)
    dll.print_forward()
    dll.remove_at(4)
    dll.print_forward()
    dll.insert_at(2, 7)
    dll.print_forward()
    dll.insert_at(4,9)
    dll.print_forward()
    dll.insert_at(6,"small")#we can put different data types in one
    dll.print_forward()
    dll.insert_after_value("small",8)
    dll.print_forward()
    dll.remove_by_value("small")
    dll.print_forward() 
    dll.reverse_list() 
    dll.print_forward()
    dll.print_backward()
    
    print("circular linkedlist")
    cll=CircularLinkedList() 
    cll.insert_at_beginning(5)
    cll.print()   
    cll.insert_at_end(7)   
    cll.print()
    cll.insert_at_beginning(4)
    cll.print() 
    cll.insert_values([1,2,3,4])  
    cll.print()
    dll=CircularLinkedList()
    print("Length: ",dll.get_length())
    print("Length: ",cll.get_length())
    cll.remove_at(6)
    cll.print()
    cll.insert_at(6,10)
    cll.print()
    cll.insert_after_value(10,98)
    cll.print()
    cll.remove_by_value(98)
    cll.print()
    print(cll.get_next(10))
    cll.reverse_list() 
    cll.print()
    

    

    