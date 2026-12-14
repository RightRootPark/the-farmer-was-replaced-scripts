def water_tile(threshold):
    if get_water() < threshold and num_items(Items.Water) > 0:
        use_item(Items.Water)


def ensure_soil():
    if get_ground_type() != Grounds.Soil:
        till()


def farm_grass_or_tree(x, y):
    if (x + y) % 2 == 0:
        if can_harvest():
            harvest()
        if get_entity_type() != Entities.Tree:
            plant(Entities.Tree)
        water_tile(0.75)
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
    water_tile(0.5)


def farm_pumpkin():
    ensure_soil()
    if get_entity_type() != Entities.Pumpkin:
        if num_items(Items.Carrot) > 0:
            plant(Entities.Pumpkin)
        water_tile(0.75)
        return False
    if not can_harvest():
        water_tile(0.75)
        return False
    return True


clear()
size = get_world_size()

while True:
    pumpkin_ready = True
    for i in range(size):
        for j in range(size):
            x = get_pos_x()
            y = get_pos_y()
            if x < 2:
                farm_grass_or_tree(x, y)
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
