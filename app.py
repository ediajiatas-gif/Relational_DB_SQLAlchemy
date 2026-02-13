from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Boolean, Table
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker, relationship, Mapped, mapped_column
from typing import List, Optional

engine = create_engine('sqlite:///shop.db')
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

# User Table

class User(Base):
    __tablename__ = 'users'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    email: Mapped[str] = mapped_column(String(100), nullable=False)
    
    orders: Mapped[List["Order"]] = relationship("Order", back_populates="user")

    
# Product Table

class Product(Base):
    __tablename__ = 'products'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    price: Mapped[int] = mapped_column(Integer, nullable=False)
    
    orders: Mapped[List["Order"]] = relationship("Order", back_populates="product")

    
class Order(Base):
    __tablename__ = 'orders'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    product_id: Mapped[int] = mapped_column(ForeignKey('products.id'))
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)

    user = relationship("User", back_populates="orders")
    product = relationship("Product", back_populates="orders")


Base.metadata.create_all(engine)

# # Adding New User
# new_user = User(name= "Charlie", email="charlie@email.com")
# session.add(new_user)
# session.commit()

# # Creating Products
# new_product = Product(name="Water", price=1)
# session.add(new_product)
# session.commit()

# edi = session.get(User, 1)
# charlie = session.get(User, 2)

# hot_dog = session.get(Product, 1)
# pizza = session.get(Product, 2)
# water = session.get(Product, 3)

# # Created four orders with different quantities

# order1 = Order(user=edi, product=pizza, quantity=3)
# order2 = Order(user=edi, product=water, quantity=2)
# order3 = Order(user=charlie, product=hot_dog, quantity=5)
# order4 = Order(user=charlie, product=pizza, quantity=1)

# if edi and charlie and hot_dog and pizza and water:
#     session.add_all([order1, order2, order3, order4])
#     session.commit()
                                    
# Querying all Users (.query - queries db for all rows in table)
all_users = session.query(User).all()

for user in all_users:
    print(f"ID: {user.id}, Name: {user.name}, Email: {user.email}")

# Querying all Products
all_products = session.query(Product).all()

for product in all_products:
    print(f"ID: {product.id}, Name: {product.name}, Price ${product.price}")

# Retrieve all orders, showing the user’s name, product name, and quantity.
all_orders = session.query(Order).all()

for order in all_orders:
    print(f"{order.user.name}'s order: {order.product.name}, Quantity: {order.quantity}")
    
# Update Product Name
       # session.get -- fetches one row by its primary key (Model, id) 
soda = session.get(Product, 1)
soda.name = "Soda"
session.commit()


'''Delete User (Didn't run this line to avoid errors)'''
# # Delete User
# delete_charlie = session.get(User, 1)
# session.delete(delete_charlie)
# session.commit()

