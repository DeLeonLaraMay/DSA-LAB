class Node:
    def  __init__(self, data):
         self.data = data 
         self.next = None 

head = None

def insertNodeAtTheBeginning(data):
    global head 
    newNode = Node(data)
    
    if(head == None):
        head  = newNode 
    else:
        newNode.next = head
        head = newNode
 
def traverseLinkedList():
    current = head
    while(current):
        print(current.data, end=" -> ")
        current = current.next

def insertNodeAtTheEnd(data):
   global head
   newNode = Node(data)
    
   if(head == None):
        head = newNode
   else:
        current = head
        while(current.next != None):
            current = current.next
        current.next = newNode
        
def insertNodeAfterGivenNode(data, node):
    global head
    newNode = Node(data)
    
    if(head == None):
        head = newNode
    else:
        current = head.next
        prev = head
        while(prev.data != node):
            prev = current
            current = current.next
            
            if(prev == None):
                print('The node does not exist')
                return
            
    newNode.next = current
    prev.next = newNode
    
insertNodeAtTheBeginning('all this time by Tiffany ')
insertNodeAtTheBeginning('crazy for you by Madonna')
insertNodeAtTheBeginning('multo by cup Joe')

insertNodeAtTheEnd('breathless by the cor')
insertNodeAtTheEnd('you be in my heart by niki')

insertNodeAfterGivenNode('tahanan by El Manu', 'breathless by the cor')
insertNodeAfterGivenNode('Louder by Charice', 'tahanan by El Manu')

traverseLinkedList()
