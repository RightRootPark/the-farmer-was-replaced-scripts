def water_tile(threshold, min_reserve):
    if get_water() < threshold and num_items(Items.Water) > min_reserve:
        use_item(Items.Water)


def fertilize_tile():
    if not can_harvest() and num_items(Items.Fertilizer) > 0:
        use_item(Items.Fertilizer)


def ensure_soil():
    if get_ground_type() != Grounds.Soil:
        till()


def can_afford(thing):
    cost = get_cost(thing)
    for item in cost:
        if num_items(item) < cost[item]:
            return False
    return True


def can_afford_cost(cost, reserve):
    has_cost = False
    for item in cost:
        has_cost = True
        if num_items(item) < cost[item] + reserve:
            return False
    return has_cost


def try_auto_unlock(yield_unlocks, reserve):
    for u in yield_unlocks:
        cost = get_cost(u)
        if can_afford_cost(cost, reserve):
            if unlock(u):
                print("Unlocked yield upgrade:", u)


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


def farm_pumpkin():
    ensure_soil()
    if get_entity_type() != Entities.Pumpkin:
        if can_afford(Entities.Pumpkin):
            plant(Entities.Pumpkin)
        water_tile(0.75, 0)
        return False
    if not can_harvest():
        water_tile(0.75, 0)
        return False
    return True


def finish_pumpkins(pending_pumpkins, return_x, return_y):
    if len(pending_pumpkins) <= 8:
        rounds = 0
        while len(pending_pumpkins) > 0 and rounds < 10:
            next_pending = []
            for pos in pending_pumpkins:
                move_to(pos[0], pos[1])
                if not farm_pumpkin():
                    next_pending.append(pos)
            pending_pumpkins = next_pending
            rounds = rounds + 1

        if len(pending_pumpkins) == 0:
            harvest()
            if can_afford(Entities.Pumpkin):
                plant(Entities.Pumpkin)

        move_to(return_x, return_y)


def farm_cactus():
    ensure_soil()
    if get_entity_type() != Entities.Cactus:
        if get_entity_type() != None and can_harvest():
            harvest()
        if get_entity_type() == None and can_afford(Entities.Cactus):
            plant(Entities.Cactus)
    return get_entity_type() == Entities.Cactus


def sort_row_east(x0, x1, y):
    move_to(x0, y)
    pos = x0
    while pos < x1:
        cur = measure()
        nxt = measure(East)
        if cur != None and nxt != None and cur > nxt:
            swap(East)
            if pos > x0:
                move(West)
                pos = pos - 1
            else:
                move(East)
                pos = pos + 1
        else:
            move(East)
            pos = pos + 1


def sort_col_north(x, y0, y1):
    move_to(x, y0)
    pos = y0
    while pos < y1:
        cur = measure()
        nxt = measure(North)
        if cur != None and nxt != None and cur > nxt:
            swap(North)
            if pos > y0:
                move(South)
                pos = pos - 1
            else:
                move(North)
                pos = pos + 1
        else:
            move(North)
            pos = pos + 1


def sort_and_harvest_cactus(x0, x1, y0, y1, return_x, return_y):
    for y in range(y0, y1 + 1):
        sort_row_east(x0, x1, y)
    for x in range(x0, x1 + 1):
        sort_col_north(x, y0, y1)

    for step_x in range(x1 - x0 + 1):
        for step_y in range(y1 - y0 + 1):
            while get_entity_type() == Entities.Cactus and not can_harvest():
                pass
            if step_y < y1 - y0:
                if step_x % 2 == 0:
                    move(South)
                else:
                    move(North)
        if step_x < x1 - x0:
            move(West)

    if get_entity_type() == Entities.Cactus and can_harvest():
        harvest()

    move_to(return_x, return_y)


def plant_sunflower():
    if can_afford(Entities.Sunflower):
        plant(Entities.Sunflower)


def farm_sunflower(x, y, sunflower_petals):
    idx = x * 6 + (y - 6)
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
            water_tile(0.75, 5)
    else:
        sunflower_petals[idx] = 0


def default_poly_crop(x, y):
    if y < 8:
        return Entities.Carrot
    if (x + y) % 2 == 0:
        return Entities.Tree
    return Entities.Grass


def farm_polyculture(x, y, companion_plan):
    ensure_soil()
    if can_harvest():
        harvest()

    if get_entity_type() == None:
        if (x, y) in companion_plan:
            target = companion_plan.pop((x, y))
        else:
            target = default_poly_crop(x, y)

        if can_afford(target):
            plant(target)
        elif can_afford(Entities.Grass):
            plant(Entities.Grass)

        if get_entity_type() != None:
            comp = get_companion()
            if comp != None:
                comp_type, (cx, cy) = comp
                if cx >= 2 and cx <= 11 and cy >= 6 and cy <= 11:
                    companion_plan[(cx, cy)] = comp_type

    if not can_harvest():
        water_tile(0.75, 5)
        if get_entity_type() == Entities.Tree:
            fertilize_tile()


clear()
size = get_world_size()
sunflower_petals = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
companion_plan = {}

YIELD_UNLOCKS = [
    Unlocks.Grass,
    Unlocks.Trees,
    Unlocks.Carrots,
    Unlocks.Pumpkins,
    Unlocks.Cactus,
    Unlocks.Sunflowers,
    Unlocks.Polyculture,
    Unlocks.Watering,
    Unlocks.Fertilizer,
    Unlocks.Speed,
]

while True:
    cycle_start = get_time()
    pending_pumpkins = []
    cactus_count = 0

    for col in range(size):
        for step in range(size):
            x = get_pos_x()
            y = get_pos_y()
            if x < 6 and y < 6:
                if not farm_pumpkin():
                    pending_pumpkins.append([x, y])
                if x == 5 and y == 0:
                    finish_pumpkins(pending_pumpkins, 5, 0)
            elif x >= 6 and y < 6:
                if farm_cactus():
                    cactus_count = cactus_count + 1
                if x == 11 and y == 0 and cactus_count == 36:
                    sort_and_harvest_cactus(6, 11, 0, 5, 11, 0)
            elif x < 2 and y >= 6:
                farm_sunflower(x, y, sunflower_petals)
            else:
                farm_polyculture(x, y, companion_plan)

            if step < size - 1:
                if col % 2 == 0:
                    move(North)
                else:
                    move(South)
        move(East)

    try_auto_unlock(YIELD_UNLOCKS, 300)
    print("Cycle(s):", get_time() - cycle_start)
