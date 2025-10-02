class Config():
    DEBUG=True
    SQLALCHEMY_DATABASE_URI="postgresql://postgres:27052004@localhost:5432/mydeen"


class Development(Config):
    pass
class Testing(Config):
    pass 
class Production(Config):
    DEBUG=False


