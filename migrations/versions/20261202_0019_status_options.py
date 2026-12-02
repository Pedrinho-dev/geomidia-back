"""Expand the available process statuses."""
from alembic import op
import sqlalchemy as sa

revision = "20261202_0019"
down_revision = "20261026_0018"
branch_labels = None
depends_on = None

OLD = ["novos processos", "aprovado", "irregular", "análise", "exigência", "vencido", "cartografia", "jurídico", "vistoria"]
NEW = OLD + ['sem processo', 'permissão de instalação', 'indeferido/vistoria', 'arquivado/indeferido', 'certidão conformidade', 'análise suspensa', 'implantado', 'em andamento', 'sanado', 'não sanado']

def constraint(values):
    return "status IN (" + ", ".join("'" + value + "'" for value in values) + ")"

def upgrade():
    op.drop_constraint("ck_media_assets_status", "media_assets", schema="public", type_="check")
    op.alter_column("media_assets", "status", existing_type=sa.String(16), type_=sa.String(40), schema="public")
    op.create_check_constraint("ck_media_assets_status", "media_assets", constraint(NEW), schema="public")

def downgrade():
    # Refuse to discard or reinterpret statuses added by this migration.
    op.drop_constraint("ck_media_assets_status", "media_assets", schema="public", type_="check")
    op.create_check_constraint("ck_media_assets_status", "media_assets", constraint(OLD), schema="public")
    op.alter_column("media_assets", "status", existing_type=sa.String(40), type_=sa.String(16), schema="public")
