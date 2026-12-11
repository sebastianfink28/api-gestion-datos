import os

from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import URL, String, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

url = os.getenv("DATABASE_URL") or URL.create(
    "mysql+pymysql",
    username="root",
    password=os.getenv("MYSQL_PASSWORD"),
    host="localhost",
    port=3306,
    database="gestion_datos",
)
engine = create_engine(url)


class Base(DeclarativeBase):
    pass


class Cliente(Base):
    __tablename__ = "clientes"
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(100))


Base.metadata.create_all(engine)
app = FastAPI(title="Gestión de datos")


def get_db():
    with Session(engine) as db:
        yield db


class Nuevo(BaseModel):
    nombre: str = Field(min_length=2, max_length=100)
    email: str = Field(max_length=100, pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


class Salida(Nuevo):
    model_config = ConfigDict(from_attributes=True)
    id: int


@app.post("/clientes", response_model=Salida, status_code=201)
def alta(datos: Nuevo, db: Session = Depends(get_db)):
    cliente = Cliente(**datos.model_dump())
    db.add(cliente)
    db.commit()
    db.refresh(cliente)
    return cliente


@app.get("/clientes", response_model=list[Salida])
def consulta(db: Session = Depends(get_db)):
    return db.scalars(select(Cliente).order_by(Cliente.id)).all()


@app.delete("/clientes/{id}", status_code=204)
def baja(id: int, db: Session = Depends(get_db)):
    cliente = db.get(Cliente, id)
    if not cliente:
        raise HTTPException(404, "Cliente no encontrado")
    db.delete(cliente)
    db.commit()
