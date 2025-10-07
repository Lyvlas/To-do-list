from pymongo import MongoClient

# Conexão MongoDB
client = MongoClient("mongodb://localhost:27017/")  # ajuste se usar Atlas
db = client["local"]
collection = db["tarefas"]
