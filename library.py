from __init__ import CURSOR, CONN
class Book():
    all = {} #all book objects
    def __init__(self, title,author,publish_year,total_copies,genre,pages):
        self.title = title     
        self.author = author    
        self.publish_year =  publish_year    
        self.total_copies = total_copies     
        self.genre = genre   
        self.pages =  pages   
  

    def __repr__(self):
        """Returns a string that can recreate the object."""
        return (f"Book(title={self.title!r}, author={self.author!r}, "
                f"publish_year={self.publish_year}, total_copies={self.total_copies}, "
                f"genre={self.genre!r}, pages={self.pages})")
    
    @classmethod
    def create_table(cls):
        sql = """
                CREATE TABLE  IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                author TEXT,
                pages INTEGER,
                publish_year INTEGER, 
                genre TEXT,
                total_copies INTEGER);
              """
        CURSOR.execute(sql)
        CONN.commit()
    @classmethod
    def drop_table(cls):
        sql = """DROP TABLE IF EXISTS books"""
        CURSOR.execute(sql)
        CONN.commit()

    @classmethod
    def create(cls,title,author,pages,publish_year,genre,total_copies):
        book = cls(title,author,pages,publish_year,genre,total_copies)
        book.save()
        return book
    
    @classmethod
    def instance_from_db(cls, row):
        row = cls.all.get(0)
        if row:
            row.title = row[1],
            row.author = row[2],
            row.pages=row[3],
            row.publish_year=row[4],
            row.genre=row[5],
            row.total_copies=row[6]
        else:
            row = cls(row[1], row[2], row[3], row[4], row[5], row[6])
            row.id = row[0]
            cls.all[row.id] = row
        return row


    def save(self):
        sql ="""INSERT INTO books (title, author,pages,publish_year,genre,total_copies)
             VALUES(?, ?,?,?,?,?)
            """
        CURSOR.execute(sql, (
                  self.title, 
                  self.author ,
                  self.pages ,
                  self.publish_year , 
                  self.genre  , 
                  self.total_copies ))
        CONN.commit()

        self.id = CURSOR.lastrowid
        type(self).all[self.id] = self

    class Member():
        def __init__(self, name,email):
            self.name = name
            self.email = email

        def __repr__(self):
            return f"Member's name {self.name} Email: {self.email}"