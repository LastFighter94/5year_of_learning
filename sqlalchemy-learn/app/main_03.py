from sqlalchemy import create_engine, Integer, String, ForeignKey, BigInteger, select
from sqlalchemy.orm import mapped_column, registry, mapper, declarative_base, as_declarative, declared_attr, Mapped, \
    Session

engine = create_engine('sqlite+pysqlite:///:memory:', echo=True)
# Base = declarative_base()

# mapper_registry = registry()
# print(mapper_registry.metadata)
# Base = mapper_registry.generate_base() - потом сделали функцию declarative_base
# которая называется declarative base

@as_declarative()
class AbstractModel:
    id: Mapped[int] = mapped_column(autoincrement=True, primary_key=True)

    @classmethod
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

class UserModel(AbstractModel):
    __tablename__ = 'user'
    user_id: Mapped[int] = mapped_column(BigInteger)
    name: Mapped[str] = mapped_column()
    fullname: Mapped[str] = mapped_column()

class AddressNodel(AbstractModel):
    __tablename__ = 'addresses'
    email = mapped_column(String, nullable=False)
    user_id = mapped_column(ForeignKey('user.id'), nullable=False)

# print(UserModel.__table__.__dict__);
# print(AddressNodel.__table__);

# user = UserModel(user_id=1, name='test', fullname='test test')

with Session(engine) as session:
    with session.begin():
        AbstractModel.metadata.create_all(engine)
        user = UserModel(user_id=2, name='test', fullname='test test')
        session.add(user)
    with session.begin():
        res = session.execute(select(UserModel).where(UserModel.user_id == 2))
        user = res.scalar()