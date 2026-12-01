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


            
    
        
            
#This is the test block(below)
#when we do import this class and its methods to another file, the actions done within it like the ones that got printed wil get printed there, even if we want just the class structure and the methods to borrow to avoid this we do protect this file with the following line:
if __name__=='__main__':#in other files the name would be the name of the specific class if we want to run it, but in the direct file wehre it got defined the name is defined as __main__, so if we use that instead of running all the things run at the previous file it will just borrow the classes it want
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