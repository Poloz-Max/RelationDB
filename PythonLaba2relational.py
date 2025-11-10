class Entity:
    def __init__(self, name):
        self.name = name
        self.relations = {}  # {relation_type: set of Entity}

    def add_relation(self, relation_type, target):
        if relation_type not in self.relations:
            self.relations[relation_type] = set()
        self.relations[relation_type].add(target)

    def __repr__(self):
        return self.name

# --- Створюємо класи (практичні об’єкти) ---
# Рівень 1: Живі організми
animal = Entity("Animal")
plant = Entity("Plant")
fungi = Entity("Fungi")

# Рівень 2: Типи тварин
mammal = Entity("Mammal")
bird = Entity("Bird")
fish = Entity("Fish")
reptile = Entity("Reptile")
animal.add_relation("is_a", mammal)
animal.add_relation("is_a", bird)
animal.add_relation("is_a", fish)
animal.add_relation("is_a", reptile)

# Рівень 3: Конкретні родини/види
dog = Entity("Dog")
cat = Entity("Cat")
elephant = Entity("Elephant")
sparrow = Entity("Sparrow")
eagle = Entity("Eagle")
salmon = Entity("Salmon")
shark = Entity("Shark")
snake = Entity("Snake")
turtle = Entity("Turtle")

mammal.add_relation("is_a", dog)
mammal.add_relation("is_a", cat)
mammal.add_relation("is_a", elephant)
bird.add_relation("is_a", sparrow)
bird.add_relation("is_a", eagle)
fish.add_relation("is_a", salmon)
fish.add_relation("is_a", shark)
reptile.add_relation("is_a", snake)
reptile.add_relation("is_a", turtle)

# Рівень 4: Реалізації конкретних об’єктів
fido = Entity("Fido")
whiskers = Entity("Whiskers")
dumbo = Entity("Dumbo")
jack = Entity("Jack")  # Сокіл
peter = Entity("Peter")  # Ластівка
fido.add_relation("is_a", dog)
whiskers.add_relation("is_a", cat)
dumbo.add_relation("is_a", elephant)
jack.add_relation("is_a", eagle)
peter.add_relation("is_a", sparrow)

# --- Частини тіла (part_of) ---
tail = Entity("Tail")
fur = Entity("Fur")
wing = Entity("Wing")
fin = Entity("Fin")
trunk = Entity("Trunk")
scales = Entity("Scales")

dog.add_relation("part_of", tail)
dog.add_relation("part_of", fur)
cat.add_relation("part_of", tail)
cat.add_relation("part_of", fur)
elephant.add_relation("part_of", trunk)
sparrow.add_relation("part_of", wing)
eagle.add_relation("part_of", wing)
salmon.add_relation("part_of", fin)
shark.add_relation("part_of", fin)
snake.add_relation("part_of", scales)
turtle.add_relation("part_of", scales)

# --- Додаткові відношення ---
forest = Entity("Forest")
river = Entity("River")
ocean = Entity("Ocean")
savanna = Entity("Savanna")

dog.add_relation("lives_in", forest)
cat.add_relation("lives_in", forest)
elephant.add_relation("lives_in", savanna)
sparrow.add_relation("lives_in", forest)
eagle.add_relation("lives_in", forest)
salmon.add_relation("lives_in", river)
shark.add_relation("lives_in", ocean)
snake.add_relation("lives_in", forest)
turtle.add_relation("lives_in", ocean)

# --- Алгоритм перевірки зв'язків ---
def is_related(entity1, entity2, visited=None):
    if visited is None:
        visited = set()
    if entity1 == entity2:
        return True
    visited.add(entity1)
    for rel_targets in entity1.relations.values():
        for target in rel_targets:
            if target not in visited and is_related(target, entity2, visited):
                return True
    return False

# --- Пошук сутностей по імені ---
entities = [animal, plant, fungi, mammal, bird, fish, reptile,
            dog, cat, elephant, sparrow, eagle, salmon, shark, snake, turtle,
            fido, whiskers, dumbo, jack, peter,
            tail, fur, wing, fin, trunk, scales,
            forest, river, ocean, savanna]

name_to_entity = {e.name: e for e in entities}

# --- Приклади запитів ---
queries = [
    ("Dog", "Fur"),
    ("Fido", "Fur"),
    ("Cat", "Fin"),
    ("Eagle", "Wing"),
    ("Shark", "Tail"),
    ("Dumbo", "Trunk"),
    ("Snake", "Scales"),
    ("Peter", "Forest"),
]

for a, b in queries:
    e1 = name_to_entity.get(a)
    e2 = name_to_entity.get(b)
    if e1 and e2:
        print(f"Чи '{a}' пов'язана з '{b}'? -> {'Так' if is_related(e1, e2) else 'Ні'}")
    else:
        print(f"Сутність '{a}' або '{b}' не знайдено.")

