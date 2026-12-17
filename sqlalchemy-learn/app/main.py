from sqlalchemy import create_engine, ForeignKey, select
from sqlalchemy.orm import Session, DeclarativeBase, Mapped, mapped_column, relationship

engine = create_engine('sqlite+pysqlite:///:memory:', echo=True)
session = Session(engine, expire_on_commit=True, autoflush=True)

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = 'user'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    age: Mapped[int]

    addresses: Mapped[list["Address"]] = relationship(back_populates="user", uselist=True)

    def __repr__(self):
        return f'User:{self.id=}:{self.name}'


class Address(Base):
    __tablename__ = 'addresses'

    email: Mapped[str] = mapped_column(primary_key=True)
    user: Mapped["User"] = relationship(back_populates="addresses", uselist=False)
    user_fk: Mapped[int] = mapped_column(ForeignKey("user.id"))

    def __repr__(self):
        return f'{self.email}:{self.user_fk}'


Base.metadata.create_all(engine)


user = User(id=1, name='Test', age=30)
address = Address(email='test@test.com')
address2 = Address(email='test2@test.com')
user.addresses.append(address)
user.addresses.append(address2)
# address.user = user

session.add(user)
session.commit()

user = session.scalars(select(User))
addresses = session.scalars(select(Address)).all()

print(users)
print(addresses)

# Чтение данных (вот тут разница ощутимее)
#
# Сейчас (с relationship) — просто атрибут объекта:
# print(user.address.email)
# SQLAlchemy сама генерит и выполняет SQL типа:
# SELECT * FROM addresses WHERE addresses.user_fk = :user_id
# в момент, когда ты обращаешься к user.address (это называется lazy load).
#
# Руками (без relationship) — тебе нужно самому писать и выполнять JOIN/WHERE
# каждый раз, когда нужны связанные данные:
# result = session.execute(
#   select(User, Address)
#   .join(Address, Address.user_fk == User.id)
#   .where(User.id == 1)
# ).first()
#
# found_user, found_address = result
# print(found_address.email)
# или, если нужен только адрес конкретного юзера:
# address = session.execute(
#   select(Address).where(Address.user_fk == user.id)
# ).scalar_one()
# print(address.email)
#
# Вот и вся разница: без relationship тебе на каждое обращение "дай мне адрес
# этого юзера" нужно вручную писать select(...).join(...)/.where(...). С
# relationship ты один раз описал связь в классе, и дальше просто пишешь
# user.address как обычное поле объекта — SQLAlchemy сама молча генерит нужный
# SQL под капотом. Это и есть весь смысл — не писать один и тот же join по 20 раз
# в разных местах кода.
