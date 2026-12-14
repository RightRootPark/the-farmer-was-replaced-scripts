clear()

# 초기 세팅: 0열 풀(기본), 1열 부쉬, 2열 경작 후 당근 심기
move(East)
for i in range(get_world_size()):
    plant(Entities.Bush)
    move(North)

move(East)
for i in range(get_world_size()):
    till()
    plant(Entities.Carrot)
    move(North)

move(East)

# 메인 루프: 수확 및 재파종 (till() 중복 호출 제거)
while True:
    # 0열: 풀
    for i in range(get_world_size()):
        if can_harvest():
            harvest()
        move(North)
    move(East)

    # 1열: 부쉬
    for i in range(get_world_size()):
        if can_harvest():
            harvest()
            plant(Entities.Bush)
        move(North)
    move(East)

    # 2열: 당근 (이미 경작된 상태 유지)
    for i in range(get_world_size()):
        if can_harvest():
            harvest()
            plant(Entities.Carrot)
        move(North)
    move(East)
