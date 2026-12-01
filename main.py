from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(
    title="API Biblioteca Publica - ADSO",
    description="API RESTful completa con operaciones CRUD para auditoria de servicios web",
    version="2.0.0"
)

class Mascota(BaseModel):
    id: int
    nombre_mascota: str
    especie: str
    peso_kg: float
    vacunacion_al_dia: bool = True

class MascotaUpdate(BaseModel):
    nombre_mascota: str
    especie: str
    peso_kg: float
    vacunacion_al_dia: bool

db_mascotas: List[Mascota] = [
    Mascota(id=1, nombre_mascota="Draco", especie="Felina", peso_kg=8, disponible=True),
    Mascota(id=2, nombre_mascota="Mara", especie="Felina", peso_kg=5, disponible=False)
]


@app.get("/api/v1/mascotas", response_model=List[Mascota], status_code=status.HTTP_200_OK)
def obtener_todas_las_mascotas():
    return db_mascotas

@app.get("/api/v1/mascotas/{mascota_id}", response_model=Mascota, status_code=status.HTTP_200_OK)
def obtener_mascota_por_id(mascota_id: int):
    for mascota in db_mascotas:
        if mascota.id == mascota_id:
            return mascota
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"La mascota con ID {mascota_id} no existe en el sistema de la veterinaria."
    )

@app.post("/api/v1/mascotas", response_model= Mascota, status_code= status.HTTP_201_CREATED)
def crear_nueva_mascota(mascota: Mascota):
    for l in db_mascotas:
        if l.id == mascota.id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Error de registro: Ya existe una mascota con el ID {mascota.id}."
            )
    db_mascotas.append(mascota)
    return mascota


@app.put("/api/v1/mascotas/{mascota_id}", response_model=Mascota, status_code=status.HTTP_200_OK)
def actualizar_mascota(mascota_id: int, datos_actualizados: MascotaUpdate):
    for index, mascota in enumerate(db_mascotas):
        if mascota.id == mascota_id:
            mascota_modificada = Mascota(
                id=mascota_id,
                nombre_mascota=datos_actualizados.nombre_mascota,
                especie=datos_actualizados.especie,
                peso_kg=datos_actualizados.peso_kg,
                vacunacion_al_dia=datos_actualizados.vacunacion_al_dia
            )

            db_mascotas[index] = mascota_modificada
            return mascota_modificada

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"No es posible actualziar. La mascota con ID {mascota_id} no fue encontrada."
    )

@app.delete("/api/v1/mascotas/{mascota_id}", status_code=status.HTTP_200_OK)
def eliminar_mascota(mascota_id: int):
    for index, mascota in enumerate(db_mascotas):
        if mascota.id == mascota_id:
            db_mascotas.pop(index)
            return {"mensaje": f"La mascota con ID {mascota_id} fue eliminada exitosamente."}

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"No es posible eliminar. La mascota con ID {mascota_id} no existe"
    )    
