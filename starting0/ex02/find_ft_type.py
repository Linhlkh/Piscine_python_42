def all_thing_is_obj(object : any) -> int:
    my_list = [list, tuple, set, dict]
    obj_type = type(object)
    if (obj_type in my_list):
        print(f"{obj_type.__name__.capitalize()} : {obj_type}")
    elif (obj_type is str):
        print(f"{object} is in the kitchen : {obj_type}")
    else:
        print("Type not found")
    return 42
