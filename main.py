from database import session,engine
import  database_models

# This code will populate table in database 
database_models.Base.metadata.create_all(bind=engine)

# db = session()
# db.query()

def init_db():
    db = session()
    count = db.query(database_models.Product).count
    
    if count == 0:
        db.add(database_models.Product(**{'id':1,'name':'HP Laptop','description':'Modern HP Laptop','price':1999.22,'quantity':20}))

        db.commit()

init_db()