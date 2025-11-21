from fastmcp import FastMCP
from pydantic import BaseModel
from typing import Literal
import uvicorn

app = FastMCP("Mi catálogo de Herramientas")

class UserProfile(BaseModel):
    """Representa un perfil de usuario estructurado"""
    user_id:str
    username:str
    email:str
    is_active:bool

@app.tool
def buscar_noticias(query:str, limit:int=5):
    """Busca noticias sobre un tema específico
    Args:
        query: Término de búsqueda
        limit: Número de noticias a retornar (máximo 10)
    
    """
    print(f"Buscando {limit} noticias sobre '{query}'...")
    return [f"Noticia {i+1} sobre {query}" for i in range(limit)]
@app.tool
def obtener_perfil_usuario(user_id:str) -> UserProfile:
    """Obtiene información detallada de un usuario basado en su ID"""
    return UserProfile(
        user_id=user_id,
        username=f"user_{user_id}",
        email=f"{user_id}@example.com",
        is_active=True)

@app.tool
def dividir(a:float, b:float) -> float:
    """Divide dos números. Falla si el divisor es cero"""
    print(f"Dividiendo {a} por {b}...")
    if b == 0:
        raise ValueError("El divisor no puede ser cero")
    return a / b

if __name__ == "__main__":
    app.run()