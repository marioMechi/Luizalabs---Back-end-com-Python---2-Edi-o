
import sqlalchemy as sa
from database import metadata


post = sa.Table(
                        "post", 
                        metadata,
                        sa.Column("id", sa.Integer, primary_key=True),
                        sa.Column("title", sa.String(255), nullable=False),
                        sa.Column("content", sa.Text, nullable=False),
                        sa.Column("published_at", sa.DateTime, nullable=True),
                        sa.Column("published", sa.Boolean, default=False),
                        )