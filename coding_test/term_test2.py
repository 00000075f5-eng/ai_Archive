a = ["다현","수현","정연"]

a.insert(1,"mon")
print(a)

###선형리스트 생성함수
katok = []

def add_data(friend):

    katok.append(None)
    klen = len(katok)
    katok[klen-1] = friend

add_data('다현')
add_data('정연')
add_data('쯔위')
add_data('사나')
add_data('지효')

print(katok)


def insert_data(position,friend):

    if position < 0 or position >len(katok):
        print("입력한 범위를 넘어섰습니다.")
        return

    katok.append(None)
    klen = len(katok)

    for i in range(klen-1,position,-1):
        katok[i] = katok[i-1]
        katok[i-1] = None

    katok[position] = friend

insert_data(2,'솔라')
insert_data(6,'문별')
print(katok)

def delete_data(position):
    if position < 0 or position >len(katok):
        print("입력한 범위를 벗어났습니다.")
        return
    klen = len(katok)
    katok[position] = None

    for i in range(position+1,klen):
        katok[i-1] = katok[i]
        katok[i] = None

    del katok[klen-1]

delete_data(4)
print(katok)

