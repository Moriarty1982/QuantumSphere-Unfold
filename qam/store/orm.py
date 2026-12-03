"""SQLAlchemy mappings over the versioned, migration-owned QAM store schema."""

from contextlib import contextmanager
import hashlib
from pathlib import Path
from types import SimpleNamespace

from sqlalchemy import MetaData, URL, create_engine, event
from sqlalchemy.ext.automap import automap_base
from sqlalchemy.orm import Session

from qam.tools.store_db import initialize


def open_engine(path):
    """Open SQLite with FK checks and explicit transaction control on every connection."""
    engine = create_engine(
        URL.create('sqlite+pysqlite', database=str(Path(path).resolve())),
        connect_args={'timeout': 30},
    )

    @event.listens_for(engine, 'connect')
    def configure_connection(connection, record):
        connection.isolation_level = None
        cursor = connection.cursor()
        try:
            cursor.execute('PRAGMA foreign_keys=ON')
        finally:
            cursor.close()

    @event.listens_for(engine, 'begin')
    def begin_transaction(connection):
        connection.exec_driver_sql('BEGIN IMMEDIATE')

    return engine


_MODELS = {}


def _schema_key(engine):
    """Fingerprint of the qstore_ schema as SQLite stores it (tables, indexes, triggers)."""
    with engine.connect() as connection:
        rows = connection.exec_driver_sql(
            "SELECT type, name, coalesce(sql, '') FROM sqlite_master WHERE name LIKE 'qstore_%' ORDER BY type, name").fetchall()
    return hashlib.sha256(repr(rows).encode('utf-8')).hexdigest()


def _mapped_classes(engine):
    """Reflect and map the schema once per distinct schema; later sessions reuse the mapping.

    Reflection costs far more than the work of a typical session. The mapping depends only on the
    schema text, so stores with the same migrations share one set of classes.
    """
    key = _schema_key(engine)
    if key not in _MODELS:
        metadata = MetaData()
        metadata.reflect(engine, only=lambda name, metadata: name.startswith('qstore_'))
        models = automap_base(metadata=metadata)
        models.prepare(generate_relationship=lambda *args, **kwargs: None)
        classes = dict(models.classes.items())
        # Automap omits pure association tables; expose their rows explicitly too.
        for name, table in metadata.tables.items():
            if name not in classes:
                model = type(name, (), {})
                models.registry.map_imperatively(model, table)
                classes[name] = model
        _MODELS[key] = classes
    return _MODELS[key]


@contextmanager
def store_session(path=Path('build/qam.sqlite3')):
    """Yield a transactional (Session, mapped classes) pair; commit only on success.

    Reflection keeps SQL migrations authoritative, including their checks and
    triggers. Typed link registration is a separate domain operation. Automatic
    relationship naming is disabled because links have two version endpoints.
    The mapping is reflected once per distinct schema and then reused.
    """
    initialize(path)
    engine = open_engine(path)
    try:
        classes = _mapped_classes(engine)
        with Session(engine) as session, session.begin():
            yield session, SimpleNamespace(**classes)
    finally:
        engine.dispose()
