clear()

# 초기 세팅 (6x6)
# 0~2열: 나무(Tree) + 풀(Grass) 체커보드 (나무끼리 상하좌우 인접 방지)
# 0열: 나무, 풀 반복
for i in range(3):
    plant(Entities.Tree)
    move(North)
    move(North)
move(East)

# 1열: 풀, 나무 반복
for i in range(3):
    move(North)
    plant(Entities.Tree)
    move(North)
move(East)

# 2열: 나무, 풀 반복
for i in range(3):
    plant(Entities.Tree)
    move(North)
    move(North)
move(East)

# 3~5열: 경작 후 당근 심기
for x in range(3):
    for y in range(get_world_size()):
        till()
        plant(Entities.Carrot)
        move(North)
    move(East)

# 메인 루프
while True:
    # 0열: 나무, 풀
    for i in range(3):
        if can_harvest():
            harvest()
            plant(Entities.Tree)
        move(North)
        if can_harvest():
            harvest()
        move(North)
    move(East)

    # 1열: 풀, 나무
    for i in range(3):
        if can_harvest():
            harvest()
        move(North)
        if can_harvest():
            harvest()
            plant(Entities.Tree)
        move(North)
    move(East)

    # 2열: 나무, 풀
    for i in range(3):
        if can_harvest():
            harvest()
            plant(Entities.Tree)
        move(North)
        if can_harvest():
            harvest()
        move(North)
    move(East)

    # 3~5열: 당근 (이미 경작된 상태 유지)
    for x in range(3):
        for y in range(get_world_size()):
            if can_harvest():
                harvest()
                plant(Entities.Carrot)
            move(North)
        move(East)
