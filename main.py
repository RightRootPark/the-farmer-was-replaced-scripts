def water_tile(threshold, min_reserve):
    if get_water() < threshold and num_items(Items.Water) > min_reserve:
        use_item(Items.Water)


def fertilize_tile():
    if not can_harvest() and num_items(Items.Fertilizer) > 0:
        use_item(Items.Fertilizer)


def ensure_soil():
    if get_ground_type() != Grounds.Soil:
        till()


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
        water_tile(0.5, 5)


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


clear()
size = get_world_size()
target_petals = 15
prev_sunflower_count = 0

while True:
    pumpkin_ready = True
    sunflower_count = 0
    next_max_petals = 0

    for i in range(size):
        for j in range(size):
            x = get_pos_x()
            y = get_pos_y()
            if x == 0:
                farm_grass_or_tree(x, y)
            elif x == 1 or x == 2:
                ensure_soil()
                if get_entity_type() != Entities.Sunflower:
                    plant_sunflower()
                if get_entity_type() == Entities.Sunflower:
                    petals = measure()
                    if can_harvest() and prev_sunflower_count >= 10 and petals >= target_petals:
                        harvest()
                        plant_sunflower()
                        if get_entity_type() == Entities.Sunflower:
                            petals = measure()
                            if petals > target_petals:
                                target_petals = petals
                            sunflower_count = sunflower_count + 1
                            if petals > next_max_petals:
                                next_max_petals = petals
                        else:
                            prev_sunflower_count = prev_sunflower_count - 1
                    else:
                        sunflower_count = sunflower_count + 1
                        if petals > next_max_petals:
                            next_max_petals = petals
                    if not can_harvest():
                        water_tile(0.5, 3)
            elif x >= 3 and x < 6 and y < 3:
                if not farm_pumpkin():
                    pumpkin_ready = False
                if x == 5 and y == 2 and pumpkin_ready:
                    harvest()
                    if num_items(Items.Carrot) > 0:
                        plant(Entities.Pumpkin)
            else:
                farm_carrot()
            move(North)
        move(East)

    target_petals = next_max_petals
    prev_sunflower_count = sunflower_count
