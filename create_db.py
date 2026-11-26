
from pymongo import MongoClient

# Conexion con MongoDB
cliente = MongoClient("mongodb://localhost:27017/")

# Crear base de datos
db = cliente["cine_db"]

# Colecciones
peliculas = db["peliculas"]
reservaciones = db["reservaciones"]
resenas = db["resenas"]

# Limpiar peliculas anteriores
peliculas.delete_many({})

# Peliculas de ejemplo
lista_peliculas = [

    {
        "nombre": "Intensamente 2",
        "calificacion": "A",
        "genero": "Animacion",
        "duracion": "1 hora 36 minutos",
        "horarios": ["12:00", "15:00", "18:00", "20:00"],
        "imagen": "intensamente.jpg"
    },

    {
        "nombre": "Spider-Man: No Way Home",
        "calificacion": "B",
        "genero": "Accion",
        "duracion": "2 horas 28 minutos",
        "horarios": ["13:00", "16:00", "19:00", "21:00"],
        "imagen": "spiderman.jpg"
    },

    {
        "nombre": "Coco",
        "calificacion": "A",
        "genero": "Animacion",
        "duracion": "1 hora 45 minutos",
        "horarios": ["11:00", "14:00", "17:00", "20:00"],
        "imagen": "coco.jpg"
    },

    {
        "nombre": "Venom",
        "calificacion": "B",
        "genero": "Accion",
        "duracion": "1 hora 52 minutos",
        "horarios": ["12:30", "15:30", "18:30", "21:30"],
        "imagen": "venom.jpg"
    },

    {
        "nombre": "Coraline",
        "calificacion": "B",
        "genero": "Fantasia",
        "duracion": "1 hora 40 minutos",
        "horarios": ["11:30", "14:30", "17:30", "20:30"],
        "imagen": "coraline.jpg"
    },

    {
        "nombre": "10 Things I Hate About You",
        "calificacion": "B",
        "genero": "Romance",
        "duracion": "1 hora 37 minutos",
        "horarios": ["12:00", "15:00", "18:00", "21:00"],
        "imagen": "10things.jpg"
    }

]

# Insertar peliculas
peliculas.insert_many(lista_peliculas)

print("Base de datos creada correctamente")
print("Peliculas agregadas:", peliculas.count_documents({}))

cliente.close()
