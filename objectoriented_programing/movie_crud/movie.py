class Movie:

    def __init__(self):

        self.filim=[]

    def add_movie(self,**kwargs): # ** kwargs take data as dictionary{id:1,titel:kgf,genre:action,runtime:160}

        self.filim.append(kwargs)

        print("movie has been added")

    def list_movie(self):

        print(self.filim)

    def retrieve_movie(self,id=None):
        
        data =[m for m in self.filim if m["id"] == id ][0]
        
        print(data)
    
    def update_movie(self,id=None,**kwargs):
        
        movie=[m for m in self.filim if m["id"]==id][0]

        movie.update(kwargs)

        print("movie has been updated............")
    def delet_movie(self,id=None):

        movie =[m for m in self.filim if m["id"]==id][0]
        self.filim.remove(movie)
        print("movie has benn deleted............")

    


movie_instance = Movie()
movie_instance.add_movie(id=1,tittle="kgf",genre="action",language="telungu",run_time=160)
movie_instance.add_movie(id=2,tittle="kgf2",genre="action",language="telungu",run_time=160)
movie_instance.add_movie(id=3,tittle="drisyam",genre="drama",language="malayalam",run_time=120)

# movie_instance.list_movie()
# movie_instance.retrieve_movie(id=3)
movie_instance.update_movie(id=3,genre="thriller",run_time="140")
# movie_instance.update_movie(id=2,gener="KGF",runtime="170")



movie_instance.delet_movie(id=2)
movie_instance.list_movie()





