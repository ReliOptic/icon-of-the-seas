from kit import *
clear()
for n in 'pachira_aquatica_01 calathea_orbifolia_01 anthurium_botany_01 fern_02 periwinkle_plant shrub_01 shrub_02 shrub_03 shrub_04 potted_plant_01 potted_plant_02 potted_plant_04 grass_medium_01 searsia_lucida searsia_burchellii pine_sapling_small island_tree_01 island_tree_02 outdoor_table_chair_set_01 modular_street_seating'.split():
    try: a,b,c=dims(n); print(n,(b-a).round(2),a,len(c),sum(len(m.polygons) for _,m,_ in lib(n)),c[:9])
    except Exception as e: print(n,e)
