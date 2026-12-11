#this is one is if I were to impoert the built in functions from deque
#from collections import deque
#mystack=deque()
#print(dir(mystack))#prints all the methods available for a deque list r python element

#class Stack:
#    def __init__(self):
#        self.container= deque()
#    def push(self,value):
#        self.container.append(value)
#    def pop(self):
#        return self.container.pop()
#    def peek(self):
#        return self.container[-1]
#    def is_empty(self):
#        return len(self.container)==0
#    def size(self):
#        return len (self.container)
#    def reverse(self):
#        return list(reversed(self.container))
#    def __str__(self):#this function allows print to display the stck contents cleanly
#        return str(list(self.container))

#def is_match(ch1,ch2):
#    match_dict={
#        ']':'[',
#        ')':'(',
#        '}':'{'
#    }
#    return match_dict[ch1]==ch2

#def is_balanced(s):
#    stack=Stack()
#    for ch in s:
#        if ch=='(' or ch=='{' or ch=='[':
#            stack.push(ch)
#        if ch==')' or ch=='}' or ch=="]":
#            if stack.size()==0:
#                return False
#            if not is_match(ch, stack.pop()):
#                return False
#    if stack.size()==0:   
#        print("The file is balanced")
#        return True
#    return False
            


#if __name__=='__main__': 
#    a=Stack()
#    a.push("h")
#    a.push("i")
#    print(a)
#    print(a.reverse())
#    s='(((' # also try it with empty, valid and invalid intries of s
#    print(is_balanced(s))
    
    
#this one is with out the built in functions from deque
#class Stack:
#    def __init__(self):
#        self.container= []
#    def push(self,value):
#        self.container.append(value)
#    def pop(self):
#        if self.is_empty():
#            return None
#        return self.container.pop()
#    def peek(self):
#        if self.is_empty():
#            return None
#        return self.container[-1]
#    def is_empty(self):
#        return len(self.container)==0
#    def size(self):
#        return len (self.container)
#    def reverse(self):
#        return self.container[::-1]#try [-1::]- it would return only the last element as a list
#    def __str__(self):#this function allows print to display the stck contents cleanly
#        return str(self.container)

#def is_match(ch1,ch2):
#    match_dict={
#        ']':'[',
#        ')':'(',
#        '}':'{'
#    }
#    return match_dict[ch1]==ch2

#def is_balanced(s):
#    stack=Stack()
#    for ch in s:
#        if ch=='(' or ch=='{' or ch=='[':
#            stack.push(ch)
#        if ch==')' or ch=='}' or ch=="]":
#            if stack.size()==0:
#                return False
#            if not is_match(ch, stack.pop()):
#                return False
#    if stack.size()==0:   
#        print("The file is balanced")
#        return True
#    return False
            


#if __name__=='__main__': 
#    a=Stack()
#    a.push("h")
#    a.push("i")
#    print(a)
#    print(a.reverse())
#    s='((('
#    print(is_balanced(s))

#having the html taker
import sys #to have the system run with the file we will be giving when we call it in the terminal using python stack.py index.html(sys.argv) and also exit when we want to terminate the program(sys.exit)
class Stack:
    def __init__(self):
        self.container= []
    def push(self,tag_name, line):
        self.container.append(tag_name, line)
    def pop(self):
        if self.is_empty():
            return None
        return self.container.pop()
    def peek(self):
        if self.is_empty():
            return None
        return self.container[-1]
    def is_empty(self):
        return len(self.container)==0
    def size(self):
        return len (self.container)
    def reverse(self):
        return self.container[::-1]#try [-1::]- it would return only the last element as a list
    def __str__(self):#this function allows print to display the stck contents cleanly
        return str(self.container)
    
def valid_attribute(attribute_name, line, tag_name):
    index = 0
    n = len(attribute_name)

    while index < n:
        # 1. Skip leading spaces
        while index < n and attribute_name[index].isspace():
            index += 1
        if index >= n:
            break

        # 2. Read the full attribute name
        before = index
        while index < n and (attribute_name[index].isalnum() or attribute_name[index] in "-_:"):
            index += 1
        if index == before:
            return f"Line {line}: Malformed attribute in <{tag_name}>."

        # 3. Skip spaces between name and '='
        while index < n and attribute_name[index].isspace():
            index += 1

        # 4. Verify '=' and step past it
        if index >= n or attribute_name[index] != "=":
            return f"Line {line}: Attribute in <{tag_name}> is expecting '=' after the attribute name."
        index += 1

        # 5. Skip spaces between '=' and quote
        while index < n and attribute_name[index].isspace():
            index += 1

        # 6. Verify opening quote (' or ")
        if index >= n or attribute_name[index] not in ('"', "'"):
            return f"Line {line}: Error at line {line}, attribute value expects quotations."

        # 7. Save opening quote, step past it, and scan for closing quote
        quotation = attribute_name[index]
        index += 1
        while index < n and attribute_name[index] != quotation:
            index += 1

        # 8. If we hit the end without finding the closing quote, report error
        if index >= n:
            return f"Line {line}: Unfinished attribute in <{tag_name}>."

        # 9. Step past the closing quote before checking the next attribute
        index += 1

    return None
         
                    

def is_match(ch1,ch2):
    match_dict={
        ']':'[',
        ')':'(',
        '}':'{'
    }
    return match_dict[ch1]==ch2

def is_balanced(s):
    stack=Stack()
    for ch in s:
        if ch=='(' or ch=='{' or ch=='[':
            stack.push(ch)
        if ch==')' or ch=='}' or ch=="]":
            if stack.size()==0:
                return False
            if not is_match(ch, stack.pop()):
                return False
    if stack.size()==0:   
        print("The file is balanced")
        return True
    return False
            


if __name__=='__main__': 
    a=Stack()
    a.push("h")
    a.push("i")
    print(a)
    print(a.reverse())
    s='((('
    print(is_balanced(s))