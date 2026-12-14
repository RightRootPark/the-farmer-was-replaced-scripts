def water_tile(threshold, min_reserve):
    if get_water() < threshold and num_items(Items.Water) > min_reserve:
        use_item(Items.Water)


def fertilize_tile():
    if not can_harvest() and num_items(Items.Fertilizer) > 0:
        use_item(Items.Fertilizer)


def ensure_soil():
    if get_ground_type() != Grounds.Soil:
        till()


def move_to(tx, ty):
    size = get_world_size()
    dx = (tx - get_pos_x() + size) % size
    if dx <= size // 2:
        for i in range(dx):
            move(East)
    else:
        for i in range(size - dx):
            move(West)

    dy = (ty - get_pos_y() + size) % size
    if dy <= size // 2:
        for i in range(dy):
            move(North)
    else:
        for i in range(size - dy):
            move(South)


def count_active(values):
    total = 0
    for v in values:
        if v > 0:
            total = total + 1
    return total


def farm_grass_or_tree(x, y):
    if (x + y) % 2 == 0:
        if can_harvest():
            harvest()
        if get_entity_type() != Entities.Tree:
            plant(Entities.Tree)
        if not can_harvest():
            water_tile(0.75, 0)
            fertilize_tile()
    else:
        if can_harvest():
            harvest()


def farm_carrot():
    ensure_soil()
    if can_harvest():
        harvest()
    if get_entity_type() != Entities.Carrot:
        if num_items(Items.Hay) > 0 and num_items(Items.Wood) > 0:
            plant(Entities.Carrot)
    if not can_harvest():
        water_tile(0.75, 5)


def farm_pumpkin():
    ensure_soil()
    if get_entity_type() != Entities.Pumpkin:
        if num_items(Items.Carrot) > 0:
            plant(Entities.Pumpkin)
        water_tile(0.75, 0)
        return False
    if not can_harvest():
        water_tile(0.75, 0)
        return False
    return True


def plant_sunflower():
    if num_items(Items.Carrot) > 0:
        plant(Entities.Sunflower)


def farm_sunflower(x, y, sunflower_petals):
    idx = (x - 1) * 6 + y
    ensure_soil()
    if get_entity_type() != Entities.Sunflower:
        plant_sunflower()
    if get_entity_type() == Entities.Sunflower:
        petals = measure()
        sunflower_petals[idx] = petals
        if can_harvest() and count_active(sunflower_petals) >= 10 and petals >= max(sunflower_petals):
            harvest()
            plant_sunflower()
            if get_entity_type() == Entities.Sunflower:
                sunflower_petals[idx] = measure()
            else:
                sunflower_petals[idx] = 0
        if not can_harvest():
            water_tile(0.75, 3)
    else:
        sunflower_petals[idx] = 0


def finish_pumpkins(pending_pumpkins):
    if len(pending_pumpkins) <= 3:
        rounds = 0
        while len(pending_pumpkins) > 0 and rounds < 8:
            next_pending = []
            for pos in pending_pumpkins:
                move_to(pos[0], pos[1])
                if not farm_pumpkin():
                    next_pending.append(pos)
            pending_pumpkins = next_pending
            rounds = rounds + 1

        if len(pending_pumpkins) == 0:
            harvest()
            if num_items(Items.Carrot) > 0:
                plant(Entities.Pumpkin)

        move_to(5, 2)


clear()
size = get_world_size()
sunflower_petals = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

while True:
    pending_pumpkins = []

    for i in range(size):
        for j in range(size):
            x = get_pos_x()
            y = get_pos_y()
            if x == 0:
                farm_grass_or_tree(x, y)
            elif x == 1 or x == 2:
                farm_sunflower(x, y, sunflower_petals)
            elif x >= 3 and x < 6 and y < 3:
                if not farm_pumpkin():
                    pending_pumpkins.append([x, y])
                if x == 5 and y == 2:
                    finish_pumpkins(pending_pumpkins)
            else:
                farm_carrot()
            move(North)
        move(East)
