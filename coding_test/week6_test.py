class Node():               #클래스 정의
    def __init__ (self):    #클래스 생성자 함수
        self.data = None    #클래스 속성(멤버)
        self.link = None

def printNodes(start):
    current = start
    if current == None:
        return
    print(current.data,end = ' ')
    while current.link != None:
        current = current.link
        print(current.data,end=' ')
    print()

memory = []
head,current,pre, = None,None,None
dataArray = ["다현","정연","쯔위","사나","지효"]

if __name__ =="__main__":

    node = Node()
    node.data = dataArray[0]
    head = node
    memory.append(node)

    for data in dataArray[1:]:
        pre = node
        node = Node()
        pre.link = node
        memory.append(node)
    printNodes(head)
