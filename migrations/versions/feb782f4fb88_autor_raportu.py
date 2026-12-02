"""autor raportu

Revision ID: feb782f4fb88
Revises: dd4d31666be5
Create Date: 2026-12-02 17:41:41.747564

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'feb782f4fb88'
down_revision = 'dd4d31666be5'
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table('raport', schema=None) as batch_op:
        batch_op.add_column(sa.Column('autor_id', sa.Integer(), nullable=True))
        batch_op.create_foreign_key(
            'fk_raport_autor_id_uzytkownik', 'uzytkownik', ['autor_id'], ['id']
        )


def downgrade():
    with op.batch_alter_table('raport', schema=None) as batch_op:
        batch_op.drop_constraint('fk_raport_autor_id_uzytkownik', type_='foreignkey')
        batch_op.drop_column('autor_id')
    # ### end Alembic commands ###
