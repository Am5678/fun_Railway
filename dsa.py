#trainStops
class trainStop():
    #vertice
    def __init___(self):
        self.stopId= 0
        self.numberOf_Platforms= 0
        self.neighbors= []#stopid 
        self.distance_to_neighbors=[]
        self.level = 0

    def addStop(self,  stopId, no_Pf, neighbors, distances):
        self.stopId= stopId
        self.numberOf_Platforms= no_Pf
        if not isinstance(neighbors , list) or not isinstance(distances, list):
            raise ValueError("Type of data for neighbors and distances must be lists.")  

        if len(neighbors) != len(distances):  
            raise ValueError("Datas neighbors and distances are inconsistent in length.")  
        self.neighbors = neighbors
        self.distances= distances

    def change_level(self,val):
        self.level=val

class route_edge():
    #edge
    def __init__(self, place1, place2):
        self.vertice=[place1, place2]
        self.distance= 0

    def addDistance(self, dist):
        self.distance=dist

class routeMap():
    def __init__(self):
        self.headStop=[]#priority_queue of starting stops= level 10
        self.stops=[]

    def addNewStop(self ):
        newStop= trainStop()



class train():
    def __init__(self, train_no):
        self.train_no= train_no

class schedule():
    def __init__(self):
        self.schedule_date= None