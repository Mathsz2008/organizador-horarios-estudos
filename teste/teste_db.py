from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import Session

from models import Atividade


def test_cria_e_consulta_atividade(session: Session):
    nova_atividade = Atividade(
        titulo='Trabalho de programação web',
        disciplina='Programação Web',
        data_entrega=date(2026, 12, 20),
        descricao='Configurar SQLAlchemy',
    )

    session.add(nova_atividade)
    session.commit()

    atividade_salva = session.scalar(
        select(Atividade).where(Atividade.titulo == nova_atividade.titulo)
    )

    assert atividade_salva is not None
    assert atividade_salva.titulo == 'Trabalho de programação web'
    assert atividade_salva.disciplina == 'Programação Web'
    assert atividade_salva.data_entrega == date(2026, 12, 20)
    assert atividade_salva.concluida is False