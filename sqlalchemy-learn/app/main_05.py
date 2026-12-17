

from sqlalchemy import create_engine, Integer, String, Column, MetaData, Table, ForeignKey, insert, select, and_, or_, \
    desc, bindparam, update, delete
from sqlalchemy.dialects import sqlite, postgresql, mysql, oracle
from sqlalchemy.inspection import inspect
from sqlalchemy.orm import Session, DeclarativeBase, Mapped, mapped_column

# Transient(временный)
# Pending(ожидающий)
# Persistent(персистентный)
# Deleted(удаленный)
# Detached(отсоединенный)

engine = create_engine('sqlite+pysqlite:///:memory:', echo=True)

# session = Session(engine, expire_on_commit=True)
session = Session(engine, expire_on_commit=True, autoflush=True)

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = 'user'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    age: Mapped[str]

class Human(Base):
    __tablename__ = 'human'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    age: Mapped[str]

Base.metadata.create_all(engine)
#
# user = User(id=1, name='John', age=30)
# insp = inspect(user)
# print('Is transient', insp.transient) # true
# session.add(user)
# print('###### ###### ######')
# print('Is transient', insp.transient) # flase
# print('Is pending', insp.pending) # true
#
# session.flush() # перемещение данных из unit of work в сессии в транзакцию в базе данных
# print('###### ###### ######')
# print('Is transient', insp.transient) # false
# print('Is pending', insp.pending) # false
# print('Is persistent', insp.persistent) # true
#
# session.delete(user)
# print('Is deleted', insp.deleted) # false
# session.flush()
# print('Is deleted', insp.deleted) # true

# session.rollback() # таким образом удаление не произойдет
# session.commit() # таким образом мы наоборот удалим эту запись

### ### ### ### ### ### ### ### ### ### ### ### ### ### ###
### ### ### ### ### ### ### ### ### ### ### ### ### ### ###

user = User(id=1, name='John', age=30)
user2 = User(id=2, name='John', age=30)
session.add(user)
session.add(user2)

# одинаковый пользователь не добавляется в сесиию (типа два раза session.add(user) - не прокатит)
# но если мы добавим user, потом user2 то тогда да, прокатит - будет два объекта в сессии

print(session.new)

human = Human(id=1, name='John', age=30)
session.add(human)

# session.flush()
# ранний flush нежелателен, flush нужно делать только тогда
# когда у вас есть уже определенный набор изменений, который вы можете закоммитить

human.age = 25
print(111)
print(human in session.dirty) # не будет ничего в грязной сессии пока session.flush() не сделаем

# это набор объектов, у которых сейчас в
# памяти есть несинхронизированные с базой изменения атрибутов. Но важный нюанс:
# туда попадают только объекты, которые уже находятся в состоянии persistent (то
# есть хотя бы раз были вставлены в базу через flush/insert).

# PS!

# commit() внутри себя тоже делает flush (так что вставка в базу случится),
# но помимо этого он:
# 1. Фиксирует транзакцию (COMMIT) — после этого откатить
# (session.rollback()) уже ничего нельзя, транзакция закрыта.
# 2. Из-за expire_on_commit=True (строка 18) — инвалидирует
# все атрибуты объектов в сессии. То есть сразу после commit()
# любое обращение к human.name/human.age заставит
# SQLAlchemy заново сходить в базу за свежими
# данными (доп. SELECT).

session.flush()

# session.get - использует Identity Map - можно находить данные в сессии по ключу - так как это
# словарик по сути

session_user = session.get(User, 1)
print(user == session_user)

# expire — "не доверяю своим данным, обновлю при случае" (объект остаётся под сессией).
# expunge — "этот объект больше не мой, разбирайся сам"

