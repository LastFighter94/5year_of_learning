from sqlalchemy import create_engine, Integer, String, Column, MetaData, Table, ForeignKey, insert, select, and_, or_, \
    desc, bindparam, update, delete
from sqlalchemy.dialects import sqlite, postgresql, mysql, oracle

engine = create_engine('sqlite+pysqlite:///:memory:', echo=True)

metadata = MetaData()

user_table = Table(
    "users",
    metadata,
    Column("id", Integer, primary_key=True, unique=True, autoincrement=True),
    Column("first_name", String(30)),
    Column("second_name", String)
)

address_table = Table(
    "addresses",
    metadata,
    Column("id", Integer, primary_key=True, unique=True, autoincrement=True),
    Column("email_address", String(30)),
    Column("user_id", ForeignKey("users.id")),
)

metadata.create_all(engine)

stmt = insert(user_table).values(first_name='Test', second_name='Test Test')
stmt_wo_values = insert(user_table)
# sqlite_stmt = stmt.compile(engine, sqlite.dialect())
# postgres_stmt = stmt.compile(engine, postgresql.dialect())

sqlite_stmt = stmt_wo_values.compile(engine, sqlite.dialect())
postgres_stmt = stmt_wo_values.compile(engine, postgresql.dialect())

# print(stmt.compile(engine, mysql.dialect()))
# print(stmt.compile(engine, oracle.dialect()))

# print(sqlite_stmt.params)
# print(postgres_stmt.params)

with engine.begin() as connection:
    # result = connection.execute(
    connection.execute(
        # stmt_wo_values,
        insert(user_table),
        [
            {
                "first_name": "Test 1",
                "second_name": "Test 1",
            },
            {
                "first_name": "Test 2",
                "second_name": "Test 2",
            },
            {
                "first_name": "Test 3",
                "second_name": "Test 3",
            }
        ]
    )

    connection.execute(
        # stmt_wo_values,
        insert(address_table),
        [
            {"user_id": 1, "email_address": "test1@test.ru"},
            {"user_id": 2, "email_address": "test2@test.ru"},
            {"user_id": 3, "email_address": "test3@test.ru"},
        ]
    )

    # result = connection.execute(sqlite_stmt)
    # print(result.inserted_primary_key)

with engine.begin() as conn:
    # SELECT * FROM table WHERE ...
    result = conn.execute(
        # select(user_table).where(user_table.c.first_name == 'Test 1')
        # select(user_table).where(
        select(user_table.c.id).where(
            # user_table.c.first_name.startswith('Test'),
            # user_table.c.second_name.contains("3")

            # and_(user_table.c.first_name.startswith('Test'),

            # or_(user_table.c.first_name.startswith('Test'),
            # user_table.c.second_name.contains("3"))

            user_table.c.id.in_([1,2])
        )
    )
    # print(result.all())
    print(result.mappings().all())

# with engine.begin() as conn:
#     # SELECT * FROM table WHERE ...
#     result = conn.execute(
#         select(
#             user_table.c.id,
#             (user_table.c.first_name + ' __ ' + user_table.c.second_name).label("fullname"),
#         ).where(
#             user_table.c.id.in_([1,2])
#         )
#     )
    # print(result.all())
    # print(result.mappings().all())

    # for res in result:
    #     # namedtuple, tuple, .mappings()
    #     print(res)
    #     print(res.id)
    #     print(res.fullname)

with engine.begin() as conn:
    result = conn.execute(
        select(address_table.c.email_address.label("email")).where(
            address_table.c.user_id > 2
        # ).join_from(user_table, address_table),
        # ).join_from(user_table, address_table, user_table.c.id == address_table.c.user_id) # тоже самое что сверху
        # ).join(address_table, isouter=True) # тоже самое
        ).join_from(user_table, address_table, isouter=True)
        .order_by(
            desc(user_table.c.id)
            # user_table.c.id.desc
            # user_table.c.id
        )
        # group_by
        # having
    )

    print(result.mappings().all())

with engine.begin() as conn:
    # UPDATE table SET name=1, fullname=2 WHERE ...
    stmt = update(user_table).where(user_table.c.first_name == bindparam("oldname")).values(first_name=bindparam("newname"))

    conn.execute(
        stmt,
        [
            {"oldname": "Test 1", "newname": "New Test1"},
            {"oldname": "Test 2", "newname": "New Test2"},
            {"oldname": "Test 3", "newname": "New Test3"}
        ]
    )
    print(conn.execute(select(user_table)).all())

with engine.begin() as conn:
    # delete_stmt = (
    #     delete(user_table)
    #     .where(user_table.c.id == address_table.c.user_id)
    #     .where(address_table.c.email_address == "test1@test.ru")
    # )
    # print('%%%%%%%%%')
    # print(delete_stmt.compile(dialect=postgresql.dialect()))
    # print('%%%%%%%%%')
    # print(delete_stmt.compile(dialect=mysql.dialect()))
    # # conn.execute(
    # #     # delete(user_table).where(user_table.c.id == 1)
    # #     delete_stmt
    # # )
    # print(conn.execute(select(user_table)).all())

    delete_stmt = (
        delete(user_table)
        # .where(user_table.c.id == 1)
        .where(user_table.c.id.in_([1,2,3]))
        .returning(user_table.c.id)
    )
    # result = conn.execute(delete_stmt)
    # result = conn.execute(delete_stmt).all()
    result = conn.execute(delete_stmt).scalars().all()
    # print("Deleted - ", result.rowcount)
    print(result)

    