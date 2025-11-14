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


# --- Рівень 1 ---
animal = Entity("Animal")
plant = Entity("Plant")
fungi = Entity("Fungi")

# --- Рівень 2 ---
mammal = Entity("Mammal")
bird = Entity("Bird")
fish = Entity("Fish")
reptile = Entity("Reptile")

animal.add_relation("is_a", mammal)
animal.add_relation("is_a", bird)
animal.add_relation("is_a", fish)
animal.add_relation("is_a", reptile)

# --- Рівень 3 (види) ---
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

# --- Рівень 4 (2+ екземпляри на кожен вид) ---
fido = Entity("Fido")
buddy = Entity("Buddy")
fido.add_relation("is_a", dog)
buddy.add_relation("is_a", dog)

whiskers = Entity("Whiskers")
luna = Entity("Luna")
whiskers.add_relation("is_a", cat)
luna.add_relation("is_a", cat)

dumbo = Entity("Dumbo")
manny = Entity("Manny")
dumbo.add_relation("is_a", elephant)
manny.add_relation("is_a", elephant)

peter = Entity("Peter")
swift = Entity("Swift")
peter.add_relation("is_a", sparrow)
swift.add_relation("is_a", sparrow)

jack = Entity("Jack")
sky = Entity("Sky")
jack.add_relation("is_a", eagle)
sky.add_relation("is_a", eagle)

sam = Entity("Sam")
riverboy = Entity("RiverBoy")
sam.add_relation("is_a", salmon)
riverboy.add_relation("is_a", salmon)

whitefin = Entity("Whitefin")
hunter = Entity("Hunter")
whitefin.add_relation("is_a", shark)
hunter.add_relation("is_a", shark)

sly = Entity("Sly")
coil = Entity("Coil")
sly.add_relation("is_a", snake)
coil.add_relation("is_a", snake)

leo = Entity("Leo")
sheller = Entity("Sheller")
leo.add_relation("is_a", turtle)
sheller.add_relation("is_a", turtle)

# --- Частини тіла ---
body = Entity("Body")
skin = Entity("Skin")
fur = Entity("Fur")
tail = Entity("Tail")

wing = Entity("Wing")
feathers = Entity("Feathers")

fin = Entity("Fin")
scales = Entity("Scales")
trunk = Entity("Trunk")

mammal.add_relation("part_of", body)
bird.add_relation("part_of", body)

body.add_relation("part_of", skin)
skin.add_relation("part_of", fur)

dog.add_relation("part_of", tail)
tail.add_relation("part_of", fur)

cat.add_relation("part_of", tail)
elephant.add_relation("part_of", trunk)

sparrow.add_relation("part_of", wing)
eagle.add_relation("part_of", wing)
wing.add_relation("part_of", feathers)

salmon.add_relation("part_of", fin)
shark.add_relation("part_of", fin)

snake.add_relation("part_of", scales)
turtle.add_relation("part_of", scales)

forest = Entity("Forest")
river = Entity("River")
ocean = Entity("Ocean")
savanna = Entity("Savanna")

dog.add_relation("lives_in", forest)
cat.add_relation("lives_in", forest)
sparrow.add_relation("lives_in", forest)
eagle.add_relation("lives_in", forest)
snake.add_relation("lives_in", forest)

elephant.add_relation("lives_in", savanna)

salmon.add_relation("lives_in", river)
shark.add_relation("lives_in", ocean)
turtle.add_relation("lives_in", ocean)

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



entities = {e.name: e for e in [
    animal, plant, fungi, mammal, bird, fish, reptile,
    dog, cat, elephant, sparrow, eagle, salmon, shark, snake, turtle,
    fido, buddy, whiskers, luna, dumbo, manny, peter, swift,
    jack, sky, sam, riverboy, whitefin, hunter, sly, coil, leo, sheller,
    body, skin, fur, tail, wing, feathers, fin, scales, trunk,
    forest, river, ocean, savanna
]}

tests = [
    ("Dog", "Fur"),       # через Tail → Fur
    ("Fido", "Fur"),      # через Dog → Tail → Fur
    ("Cat", "Fur"),       # через Tail → Fur
    ("Elephant", "Trunk"),
    ("Peter", "Feathers"),
    ("Sam", "Fin"),
    ("Snake", "Scales"),
    ("Buddy", "Forest"),
]

for a, b in tests:
    e1 = entities[a]
    e2 = entities[b]
    print(f"Чи '{a}' пов'язана з '{b}'? -> {'Так' if is_related(e1, e2) else 'Ні'}")
