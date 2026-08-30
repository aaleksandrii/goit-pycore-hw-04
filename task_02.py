def get_cats_info(path: str):
    cats = []

    try:
        with open(path, encoding='utf-8') as cats_info:
            for line in cats_info:
                id, name, age = line.strip().split(',')
                cats.append({"id": id, "name": name, "age": age})
    
        return cats
    except (FileNotFoundError, ValueError) as e:
        print(e)
        return []
