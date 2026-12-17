from sqlalchemy import create_engine, text

engine = create_engine('sqlite+pysqlite:///:memory:', echo=True)

with engine.connect() as connection:
    result = connection.execute(text("select 'hello world'"))
    # print(result.all())
    # print(result.scalar())
    # print(result.scalars())
    # print(result.scalars().all())
    # print(result.scalars_one_or_none())
    # print(result.scalar_one())
    print(result.scalar_one_or_none())