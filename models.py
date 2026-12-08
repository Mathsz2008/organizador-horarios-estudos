from datetime import date, datetime

from sqlalchemy import Date, String, func
from sqlalchemy.orm import Mapped, mapped_column, registry

table_registry = registry()


@table_registry.mapped_as_dataclass()
class Atividade:
    __tablename__ = 'atividades'

    id: Mapped[int] = mapped_column(init=False, primary_key=True)
    titulo: Mapped[str] = mapped_column(String(150))
    disciplina: Mapped[str] = mapped_column(String(120))
    data_entrega: Mapped[date] = mapped_column(Date)
    descricao: Mapped[str | None] = mapped_column(String(500), default=None)
    concluida: Mapped[bool] = mapped_column(default=False)
    created_at: Mapped[datetime] = mapped_column(
        init=False,
        server_default=func.now(),
    )